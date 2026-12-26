#!/usr/bin/env python3
"""Do Trestle's skills trigger when they should?

Runs each prompt in cases.json through the real `claude -p` CLI, in a fresh
throwaway project, and records which Trestle skill Claude calls first. Stops
each run at its first skill call or successful file edit, so it measures the
choice of skill, not what the skill then does. Needs `claude` and python3.

    python3 evals/run.py                      # every case once, against this checkout
    python3 evals/run.py --runs 3             # three runs per case
    python3 evals/run.py --ids std1,td4,neg1  # only these cases
    python3 evals/run.py --plugin /path/to/other/trestle   # compare a variant

Each case: id, expect (a skill name, or "none"), fx (project stage, see
fixtures.py), prompt. Results go to evals/results/ (git-ignored).
"""
import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from collections import OrderedDict, defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fixtures  # noqa: E402


def clean_env():
    keep = {"CLAUDE_CODE_CERT_STORE"}  # needed where a corporate certificate store is used
    return {k: v for k, v in os.environ.items()
            if k in keep or not (k == "CLAUDECODE" or k == "CLAUDE_EFFORT"
                                 or k.startswith("CLAUDE_CODE_") or k.startswith("CLAUDE_AGENT"))}


def run_case(case, rep, args, base, out_dir):
    work = tempfile.mkdtemp(prefix="notes-", dir=base + "/work")
    project = os.path.join(work, "notes")
    shutil.copytree(os.path.join(base, case["fx"]), project)
    out = os.path.join(out_dir, f"{case['id']}.{rep}.jsonl")
    cmd = ["claude", "-p", case["prompt"], "--output-format", "stream-json", "--verbose",
           "--strict-mcp-config", "--permission-mode", "acceptEdits",
           "--plugin-dir", args.plugin,
           # Use only the plugin under test, not an installed copy of Trestle.
           "--settings", json.dumps({"enabledPlugins": {"trestle@plugin-basket": False}}),
           "--disallowedTools", "Bash(git push *)"]
    proc = subprocess.Popen(cmd, cwd=project, env=clean_env(), stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
                            start_new_session=True)
    r = dict(id=case["id"], rep=rep, expect=case["expect"], prompt=case["prompt"],
             got=None, stop="end", routed=0, error=False)

    def kill():
        try:
            os.killpg(proc.pid, signal.SIGTERM)
        except (ProcessLookupError, PermissionError):  # already gone (macOS reports the second)
            pass

    def on_timeout():
        r["stop"] = "timeout"
        kill()

    timer = threading.Timer(args.timeout, on_timeout)
    timer.start()
    pending = {}
    with open(out, "w") as log:
        for line in proc.stdout:
            log.write(line)
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") == "result" and e.get("is_error"):
                r["error"] = True
            if e.get("parent_tool_use_id"):
                continue
            done = False
            message = e.get("message")  # plain text in some system events
            content = (message.get("content") if isinstance(message, dict) else None) or []
            if e.get("type") == "user":
                for b in content:
                    if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("tool_use_id") in pending:
                        name = pending.pop(b["tool_use_id"])
                        if "Trestle routes edits" in json.dumps(b.get("content")):
                            r["routed"] += 1  # the route-edits hook sent the edit back
                        elif not b.get("is_error"):
                            r["stop"] = "edited " + name
                            done = True
            elif e.get("type") == "assistant":
                for b in content:
                    if b.get("type") != "tool_use":
                        continue
                    if b["name"] == "Skill":
                        r["got"], r["stop"], done = b["input"].get("skill"), "skill", True
                        break
                    sub = str(b["input"].get("subagent_type"))
                    if b["name"] in ("Agent", "Task") and "trestle" in sub:
                        r["got"], r["stop"], done = "agent " + sub, "agent", True
                        break
                    if b["name"] in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
                        pending[b["id"]] = os.path.basename(b["input"].get("file_path", ""))
            if done:
                kill()
                break
    proc.wait()
    timer.cancel()
    shutil.rmtree(work, ignore_errors=True)
    # Claude Code keeps a transcript folder per project path; drop the throwaway one.
    slug = re.sub(r"[^A-Za-z0-9]", "-", os.path.realpath(project))
    shutil.rmtree(os.path.expanduser("~/.claude/projects/" + slug), ignore_errors=True)
    got = (r["got"] or "none").replace("trestle:", "")
    r["ok"] = got == r["expect"]
    print(f"{'ok  ' if r['ok'] else 'MISS'} {r['id']:8}#{rep} want={r['expect']:18} got={got:18} [{r['stop']}]"
          + (f" routed={r['routed']}" if r["routed"] else ""), flush=True)
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=int, default=1, help="runs per case (default 1)")
    ap.add_argument("--ids", help="comma-separated case ids (default: all)")
    ap.add_argument("--plugin", default=os.path.join(HERE, ".."), help="plugin folder to test (default: this checkout)")
    ap.add_argument("--jobs", type=int, default=6, help="runs at the same time (default 6)")
    ap.add_argument("--timeout", type=int, default=200, help="seconds per run (default 200)")
    args = ap.parse_args()
    args.plugin = os.path.abspath(args.plugin)
    if not shutil.which("claude"):
        sys.exit("claude CLI not found")
    cases = json.load(open(os.path.join(HERE, "cases.json")))
    if args.ids:
        wanted = set(args.ids.split(","))
        cases = [c for c in cases if c["id"] in wanted]
    base = tempfile.mkdtemp(prefix="trestle-evals-")
    os.makedirs(base + "/work")
    fixtures.build(base)
    out_dir = os.path.join(HERE, "results", time.strftime("%Y%m%d-%H%M%S"))
    os.makedirs(out_dir)
    jobs = [(c, rep) for rep in range(1, args.runs + 1) for c in cases]
    try:
        with ThreadPoolExecutor(args.jobs) as ex:
            results = list(ex.map(lambda j: run_case(j[0], j[1], args, base, out_dir), jobs))
    finally:
        shutil.rmtree(base, ignore_errors=True)
    with open(os.path.join(out_dir, "results.json"), "w") as f:
        json.dump(results, f, indent=1)
    by = OrderedDict()
    for r in results:
        by.setdefault(r["expect"], []).append(r)
    print("\nRight picks by expected skill:")
    for skill, rs in by.items():
        print(f"  {skill:20} {sum(r['ok'] for r in rs)}/{len(rs)}")
    wrong = [r for r in results if r["got"] and not r["ok"]]
    false = [r for r in results if r["expect"] == "none" and r["got"]]
    errors = [r for r in results if r["error"] or r["stop"] == "timeout"]
    print(f"Total {sum(r['ok'] for r in results)}/{len(results)}; wrong skill {len(wrong)}; "
          f"skill on a no-skill prompt {len(false)}; errored or timed out {len(errors)}")
    print("Results:", out_dir)
    sys.exit(1 if wrong or false else 0)


if __name__ == "__main__":
    main()
