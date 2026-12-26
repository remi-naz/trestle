#!/usr/bin/env python3
"""Optional Claude Code hooks for Trestle.

These hooks are extra enforcement for Claude Code users only. The skills'
own instructions stay the rule everywhere; other agents ignore this folder.

Usage (from claude-code.json):
    trestle_hooks.py <guard-tests|check-implementer|guard-specs|guard-git|session-start|route-edits>
Hook input arrives as JSON on stdin. Python 3 standard library only.

Every hook fails open: if something can't be read or parsed, it allows the
action and stays silent, so a broken hook never blocks a developer.
"""

import json
import os
import re
import subprocess
import sys

IMPLEMENTER = "trestle:implementer"
TEST_WRITER = "trestle:test-writer"
RUN_NOTE_SUFFIX = ".trestle-run.md"
TECH_SPEC_SUFFIX = ".tech.md"

# Common test file and folder names across stacks. Used only to stop the
# implementer agent, which must never edit a test, when no progress note lists
# the feature's test files.
TEST_PATTERNS = [
    re.compile(p)
    for p in (
        r"(^|/)(test|tests|__tests__|androidTest|testFixtures|spec|e2e)/",
        r"(^|/)src/[A-Za-z]*[Tt]est[A-Za-z]*/",  # Gradle source sets: test, androidTest, androidHostTest...
        r"(^|/)test_[^/]+\.py$",
        r"_test\.[A-Za-z0-9]+$",
        r"\.(test|spec)\.[A-Za-z0-9]+$",
        r"[a-z0-9](Test|Tests|Spec|IT)\.[A-Za-z0-9]+$",
    )
]


# ---------------------------------------------------------------- helpers


def read_input():
    try:
        return json.load(sys.stdin)
    except Exception:
        return None


def find_root(start):
    """Walk up from start to the folder holding .trestle.yml."""
    path = os.path.abspath(start)
    if not os.path.isdir(path):
        path = os.path.dirname(path)
    while True:
        if os.path.isfile(os.path.join(path, ".trestle.yml")):
            return path
        parent = os.path.dirname(path)
        if parent == path:
            return None
        path = parent


def read_text(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except Exception:
        return None


def spec_dir(root):
    text = read_text(os.path.join(root, ".trestle.yml")) or ""
    m = re.search(r"^spec_dir:[ \t]*(['\"]?)([^'\"#\n]*?)\1[ \t]*(#.*)?$", text, re.M)
    value = m.group(2).strip() if m else ""
    return os.path.normpath(os.path.join(root, value)) if value else None


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---", text or "", re.S)
    fields = {}
    if m:
        for line in m.group(1).splitlines():
            km = re.match(r"([A-Za-z_]+):[ \t]*(.*?)[ \t]*(#.*)?$", line)
            if km:
                fields[km.group(1)] = km.group(2).strip("'\"")
    return fields


def git(root, *args):
    try:
        return subprocess.run(
            ["git", "-C", root, *args],
            capture_output=True, text=True, timeout=20,
        )
    except Exception:
        return None


def run_notes(root):
    """Progress notes under the spec folder: (path, frontmatter, snapshots)."""
    folder = spec_dir(root)
    if not folder or not os.path.isdir(folder):
        return []
    notes = []
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for name in filenames:
            if name.endswith(RUN_NOTE_SUFFIX):
                path = os.path.join(dirpath, name)
                text = read_text(path) or ""
                notes.append((path, frontmatter(text), snapshots(text)))
    return notes


def snapshots(text):
    """Rows of the "Test files after stage 3" table: {relative path: blob}."""
    rows = {}
    m = re.search(r"^##[^\n]*[Tt]est files[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return rows
    for line in m.group(1).splitlines():
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and re.fullmatch(r"[0-9a-f]{7,64}", cells[1].rstrip(".")):
            rows[cells[0]] = cells[1].rstrip(".")
    return rows


def rel(root, path):
    return os.path.relpath(os.path.abspath(path), root).replace(os.sep, "/")


def looks_like_test(relpath):
    return any(p.search(relpath) for p in TEST_PATTERNS)


def is_spec_file(root, path):
    folder = spec_dir(root)
    if not folder or not path.endswith(".md"):
        return False
    if path.endswith(".testplan.md") or path.endswith(RUN_NOTE_SUFFIX):
        return False
    return os.path.abspath(path).startswith(folder + os.sep)


def pre_tool_decision(decision, reason):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decision,
            "permissionDecisionReason": reason,
        }
    }))


def target_file(data):
    tool_input = data.get("tool_input") or {}
    return tool_input.get("file_path") or tool_input.get("notebook_path")


# ------------------------------------------------- 1. protect test files


def guard_tests(data):
    """PreToolUse on Edit/Write/MultiEdit/NotebookEdit.

    - The implementer agent may never edit a test file: one listed in a
      progress note, or one that looks like a test by its path.
    - During a run's implementation stage, any other agent is denied and the
      main session asks the developer before a recorded test file changes.
    - The test writer agent is always allowed.
    """
    path = target_file(data)
    if not path:
        return
    root = find_root(path)
    if not root:
        return
    agent = data.get("agent_type") or ""
    if agent == TEST_WRITER:
        return
    relpath = rel(root, path)

    recorded_any, recorded_now = False, None
    for note, fields, snaps in run_notes(root):
        if relpath in snaps:
            recorded_any = True
            if fields.get("stage") == "implementation":
                recorded_now = note

    if agent == IMPLEMENTER:
        if recorded_any or looks_like_test(relpath):
            pre_tool_decision(
                "deny",
                f"Trestle: {relpath} is a test file. The implementer never edits a "
                "test. Make the tests pass by changing the production code only. If "
                "this test looks wrong, stop and report it (test ID, spec IDs, why) "
                "in your summary instead.",
            )
        return

    if recorded_now:
        note_rel = rel(root, recorded_now)
        if agent:
            pre_tool_decision(
                "deny",
                f"Trestle: {relpath} is one of the feature's test files recorded in "
                f"{note_rel}, and the run is in its implementation stage. Tests "
                "don't change during implementation.",
            )
        else:
            pre_tool_decision(
                "ask",
                f"Trestle: {relpath} is a recorded test file and {note_rel} is in the "
                "implementation stage. Only change it if the developer decided the "
                "test is wrong; then record the test files again.",
            )


# --------------------------------------- 2. check the implementer's work


def roots_for(data):
    roots = []
    for start in (data.get("cwd"), os.environ.get("CLAUDE_PROJECT_DIR")):
        root = find_root(start) if start else None
        if root and root not in roots:
            roots.append(root)
    # With workspace: worktree the run lives in a trestle/<spec-name> worktree.
    for root in list(roots):
        out = git(root, "worktree", "list", "--porcelain")
        if not out or out.returncode != 0:
            continue
        path = None
        for line in out.stdout.splitlines():
            if line.startswith("worktree "):
                path = line[len("worktree "):]
            elif line.startswith("branch refs/heads/trestle/") and path:
                wt = find_root(path)
                if wt and wt not in roots:
                    roots.append(wt)
    return roots


def check_implementer(data):
    """SubagentStop for trestle:implementer.

    Compares the feature's test files with the snapshots in the progress note.
    If any changed or disappeared, sends the implementer back once to restore
    them and fix the code instead. A second stop is let through, and
    build-feature's own "No test changed" step takes over.
    """
    if data.get("agent_type") not in (None, "", IMPLEMENTER):
        return
    if data.get("stop_hook_active"):
        return
    problems = []
    for root in roots_for(data):
        for note, fields, snaps in run_notes(root):
            if fields.get("stage") != "implementation" or not snaps:
                continue
            for relpath, blob in snaps.items():
                full = os.path.join(root, relpath)
                if not os.path.exists(full):
                    problems.append((root, relpath, blob, "deleted"))
                    continue
                out = git(root, "hash-object", full)
                if out and out.returncode == 0 and not out.stdout.strip().startswith(blob):
                    problems.append((root, relpath, blob, "changed"))
    if not problems:
        return
    lines = [
        "Trestle: test files changed during implementation. The implementer "
        "never edits a test. Restore each one from its snapshot, then make the "
        "tests pass by changing only the production code:",
    ]
    for root, relpath, blob, what in problems:
        lines.append(f"- {relpath} ({what}): git -C {root} cat-file blob {blob} > {relpath}")
    lines.append(
        "If a test looks wrong, restore it anyway and report it in your summary. "
        "This counts against your 3 rounds."
    )
    print(json.dumps({"decision": "block", "reason": "\n".join(lines)}))


# ------------------------------- 3. guard specs, plans and progress notes


def apply_edit(data, old):
    tool = data.get("tool_name")
    ti = data.get("tool_input") or {}
    if tool == "Write":
        return ti.get("content")
    edits = ti.get("edits") if tool == "MultiEdit" else [ti]
    text = old
    for e in edits or []:
        o, n = e.get("old_string"), e.get("new_string")
        if o is None or n is None or o not in text:
            return None
        text = text.replace(o, n) if e.get("replace_all") else text.replace(o, n, 1)
    return text


def body_before_changelog(text):
    """Everything above "## Changelog", ignoring the frontmatter's updated: date."""
    m = re.search(r"^## Changelog\b", text, re.M)
    head = text[: m.start()] if m else text
    return re.sub(r"^updated:.*\n", "", head, flags=re.M)


def in_spec_dir(root, path):
    folder = spec_dir(root)
    return bool(folder) and os.path.abspath(path).startswith(folder + os.sep)


def guard_specs(data):
    """PreToolUse on Edit/Write/MultiEdit for Trestle's own documents.

    - Agents never edit a spec, never edit a progress note, and never set a
      spec or test plan to approved: only the developer approves, in their
      own session.
    - An approved or implemented spec, or an approved tech spec or test
      plan, may change only if the change sets a new status, or touches
      nothing but its Changelog section.
    - A tech spec (*.tech.md) counts as a spec for agents.
    """
    path = target_file(data)
    if not path:
        return
    root = find_root(path)
    if not root or not in_spec_dir(root, path):
        return
    relpath = rel(root, path)
    agent = data.get("agent_type") or ""
    is_note = path.endswith(RUN_NOTE_SUFFIX)
    is_plan = path.endswith(".testplan.md")
    is_spec = is_spec_file(root, path)
    is_tech = path.endswith(TECH_SPEC_SUFFIX)
    if not (is_note or is_plan or is_spec):
        return

    if agent and is_note:
        pre_tool_decision(
            "deny",
            f"Trestle: {relpath} is a build-feature progress note. Only "
            "build-feature, in the developer's session, writes it. Report what "
            "you did in your summary instead.",
        )
        return
    if agent and is_spec:
        pre_tool_decision(
            "deny",
            f"Trestle: {relpath} is a {'tech spec' if is_tech else 'spec'}. Agents "
            "never change one; it changes only through the "
            f"{'tech-spec-writing' if is_tech else 'spec-writing'} skill with the "
            "developer. Report the problem with it in your summary instead.",
        )
        return

    old = read_text(path) if os.path.isfile(path) else ""
    new = apply_edit(data, old) if old is not None else None
    if new is None:
        return
    old_status = frontmatter(old).get("status")
    new_status = frontmatter(new).get("status")

    if agent and new_status == "approved" and old_status != "approved":
        pre_tool_decision(
            "deny",
            f"Trestle: only the developer approves a test plan. Leave {relpath} "
            "as draft and say in your summary that it is ready for approval.",
        )
        return

    guarded = ("approved",) if is_plan else ("approved", "implemented")
    if old_status not in guarded or new_status != old_status:
        return
    if body_before_changelog(new) == body_before_changelog(old):
        return
    if is_plan:
        reason = (
            f"Trestle: {relpath} is an approved test plan. Set its status back "
            "to draft first (the test-design skill does this when its spec "
            "changed), list the test IDs added, changed and removed in its "
            "Changelog, and have the developer approve it again."
        )
    elif is_tech:
        reason = (
            f"Trestle: {relpath} is an approved tech spec. It only changes "
            "through the tech-spec-writing skill: set its status back to draft "
            "first, then make the change and list the added, changed and removed "
            "IDs in its Changelog, and have the developer approve it again."
        )
    else:
        reason = (
            f"Trestle: {relpath} is {old_status}. An {old_status} spec only "
            "changes through the spec-writing skill: set its status back to "
            "draft first, then make the change and list the added, changed and "
            "removed IDs in its Changelog, and have the developer approve it again."
        )
    pre_tool_decision("deny", reason)


# ------------------------------------------------------- 5. git guard

AGENT_GIT_BLOCKED = {
    "commit", "push", "checkout", "switch", "reset", "stash", "worktree",
    "rebase", "merge", "branch", "tag", "cherry-pick", "revert", "am", "pull",
}


def git_calls(command):
    """Yield (subcommand, args, -C folder) for each git call in a shell command."""
    import shlex
    for part in re.split(r"&&|\|\||;|\||\n", command):
        try:
            words = shlex.split(part)
        except ValueError:
            words = part.split()
        while words and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", words[0]):
            words = words[1:]  # FOO=bar git ...
        if not words or os.path.basename(words[0]) != "git":
            continue
        i, folder = 1, None
        while i < len(words) and words[i].startswith("-"):
            if words[i] in ("-C", "-c", "--git-dir", "--work-tree") and i + 1 < len(words):
                if words[i] == "-C":
                    folder = words[i + 1]
                i += 2
            else:
                i += 1
        if i < len(words):
            yield words[i], words[i + 1:], folder


def protected_branches(root):
    names = {"main", "master"}
    out = git(root, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    if out and out.returncode == 0 and "/" in out.stdout:
        names.add(out.stdout.strip().split("/", 1)[1])
    return names


def push_target_problem(root, args):
    """Why this push may reach a protected branch, or None."""
    protected = protected_branches(root)
    if any(a in ("--all", "--mirror") for a in args):
        return "it pushes every branch"
    positional = [a for a in args if not a.startswith("-")]
    refspecs = positional[1:]  # first positional is the remote
    if not refspecs:
        out = git(root, "rev-parse", "--abbrev-ref", "HEAD")
        current = out.stdout.strip() if out and out.returncode == 0 else ""
        if current in protected:
            return f"the current branch is {current}"
        return None
    for spec in refspecs:
        dest = spec.lstrip("+").split(":")[-1]
        dest = re.sub(r"^refs/heads/", "", dest)
        if dest in protected or (dest == "HEAD" and ":" not in spec):
            out = git(root, "rev-parse", "--abbrev-ref", "HEAD")
            current = out.stdout.strip() if out and out.returncode == 0 else ""
            name = current if dest == "HEAD" else dest
            if name in protected:
                return f"it targets {name}"
    return None


def guard_git(data):
    """PreToolUse on Bash, in a Trestle project.

    - Nothing pushes to the main branch (main, master or the remote's default).
    - Trestle's agents never commit, push or move branches: only build-feature,
      in the developer's session, commits and pushes the feature branch.
    """
    command = (data.get("tool_input") or {}).get("command") or ""
    if "git" not in command:
        return
    cwd = data.get("cwd") or os.getcwd()
    agent = data.get("agent_type") or ""
    for sub, args, folder in git_calls(command):
        where = os.path.join(cwd, folder) if folder else cwd
        root = find_root(where)
        if not root:
            continue
        if agent.startswith("trestle:") and sub in AGENT_GIT_BLOCKED:
            pre_tool_decision(
                "deny",
                f"Trestle: agents never run git {sub}. Leave every change "
                "uncommitted on the current branch; build-feature commits and "
                "pushes in the developer's session.",
            )
            return
        if sub == "push":
            problem = push_target_problem(where, args)
            if problem:
                pre_tool_decision(
                    "deny",
                    f"Trestle: never push to the main branch ({problem}). Push "
                    "the feature branch instead, for example "
                    "git push -u origin trestle/<spec-name>.",
                )
                return


# ------------------------------------------- 6. route edits to the right skill

# Which skill owns which of Trestle's files, for edits made in the developer's
# own session. Checked in this order; the first match wins.
ROUTE_MARK = "Trestle routes edits"


def standards_files(root):
    """Paths listed under standards: in .trestle.yml, made absolute."""
    text = read_text(os.path.join(root, ".trestle.yml")) or ""
    m = re.search(r"^standards:[ \t]*(#.*)?\n((?:[ \t-].*\n?|\n)*)", text, re.M)
    if not m:
        return []
    files = []
    for fm in re.finditer(r"^[ \t-]*file:[ \t]*(['\"]?)([^'\"#\n]+?)\1[ \t]*(#.*)?$", m.group(2), re.M):
        files.append(os.path.normpath(os.path.join(root, fm.group(2).strip())))
    return files


def owning_skill(root, path):
    """(skill, what the file is) for one of Trestle's files, else None."""
    path = os.path.normpath(os.path.abspath(path))
    if path == os.path.join(root, ".trestle.yml"):
        return "setup", "Trestle's settings file"
    if path in standards_files(root):
        return "standards", "one of the project's standards docs"
    if in_spec_dir(root, path) and path.endswith(".md"):
        if path.endswith(RUN_NOTE_SUFFIX):
            return "build-feature", "a build-feature progress note"
        if path.endswith(".testplan.md"):
            return "test-design", "a test plan"
        if path.endswith(TECH_SPEC_SUFFIX):
            return "tech-spec-writing", "a tech spec"
        return "spec-writing", "a spec"
    return None


def transcript_text(data):
    path = data.get("transcript_path")
    return read_text(path) if path else None


def route_edits(data):
    """PreToolUse on Edit/Write/MultiEdit in the developer's own session.

    Skill descriptions are matched by wording, so Claude sometimes makes a
    small change to a standards doc, .trestle.yml or a spec by hand instead
    of through its skill, which keeps IDs, versions and Changelogs straight.
    When no Trestle skill has been used in the session yet, the first such
    edit is sent back with the name of the skill to use. Only once per file:
    if Claude tries again (because the developer asked for a plain edit), the
    edit goes through. Agents are left alone; they have their skills preloaded.
    """
    if data.get("agent_type"):
        return
    path = target_file(data)
    if not path:
        return
    root = find_root(path)
    if not root:
        return
    owner = owning_skill(root, path)
    if not owner:
        return
    transcript = transcript_text(data)
    if transcript is None:
        return
    if re.search(r'"skill"\s*:\s*"trestle:', transcript) or "<command-name>/trestle:" in transcript:
        return
    relpath = rel(root, path)
    if f"{ROUTE_MARK}: {relpath} " in transcript:
        return
    skill, what = owner
    pre_tool_decision(
        "deny",
        f"{ROUTE_MARK}: {relpath} is {what}, which Trestle changes through its "
        f"{skill} skill, even for a one-line change, so that IDs, versions and "
        f"Changelogs stay right. Use the Skill tool with trestle:{skill}, then "
        "make the change by following it. If the developer explicitly asked for "
        "a plain edit without Trestle, try the same edit again and it will go "
        "through.",
    )


# ------------------------------------------------ 4. resume on session start


def session_start(data):
    """SessionStart: tell Claude about any half-finished Trestle run.

    Prints plain text, which Claude Code adds to the session's context. Says
    nothing when no run is in progress, so it never adds noise.
    """
    lines = []
    for root in roots_for(data):
        for note, fields, snaps in run_notes(root):
            stage = fields.get("stage") or "unknown"
            if stage == "done":
                continue
            where = fields.get("branch") or ""
            if fields.get("worktree"):
                where += f" in worktree {fields['worktree']}"
            lines.append(
                f"- {fields.get('spec') or rel(root, note)}: stage {stage}"
                + (f", on {where.strip()}" if where.strip() else "")
                + f" (progress note: {os.path.join(root, rel(root, note))})"
            )
    if not lines:
        return
    print(
        "Trestle: a feature run is unfinished in this project. If the developer "
        "wants to continue, use the build-feature skill with the spec path; it "
        "reads the progress note and the files to pick up where it stopped. "
        "Don't continue unasked.\n" + "\n".join(lines)
    )


def main():
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    handler = {
        "guard-tests": guard_tests,
        "check-implementer": check_implementer,
        "guard-specs": guard_specs,
        "session-start": session_start,
        "guard-git": guard_git,
        "route-edits": route_edits,
    }.get(command)
    data = read_input()
    if not handler or not isinstance(data, dict):
        return
    try:
        handler(data)
    except Exception:
        pass  # fail open


if __name__ == "__main__":
    main()
    sys.exit(0)
