#!/usr/bin/env python3
"""Prepare a Trestle release: bump the version everywhere and close the changelog.

Usage: release.py <major|minor|patch> [--notes-file PATH]

Run from the repo root. It changes, in place:
  - "version" in .claude-plugin/plugin.json, .codex-plugin/plugin.json, gemini-extension.json
  - the "Status" line in README.md
  - CHANGELOG.md: "## [Unreleased]" becomes "## [X.Y.Z] - <today, UTC>", and a
    [X.Y.Z] release link is added at the bottom

It refuses to run if [Unreleased] is empty, the manifests disagree, or the tag
already exists. With GITHUB_OUTPUT set (in Actions) it writes new_version and
tag; --notes-file receives the release notes (the changelog section's body).
"""
import datetime
import json
import os
import re
import subprocess
import sys

MANIFESTS = [".claude-plugin/plugin.json", ".codex-plugin/plugin.json", "gemini-extension.json"]
VERSION_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
VERSION_LINE = re.compile(r'("version"\s*:\s*")([^"]+)(")')


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def tag_exists(tag):
    out = subprocess.run(["git", "tag", "-l", tag], capture_output=True, text=True, check=True).stdout
    return bool(out.strip())


def main():
    args = sys.argv[1:]
    notes_file = None
    if "--notes-file" in args:
        i = args.index("--notes-file")
        try:
            notes_file = args[i + 1]
        except IndexError:
            fail("--notes-file needs a path")
        del args[i:i + 2]
    if len(args) != 1 or args[0] not in ("major", "minor", "patch"):
        fail("usage: release.py <major|minor|patch> [--notes-file PATH]")
    bump = args[0]

    versions = {p: json.loads(read(p))["version"] for p in MANIFESTS}
    if len(set(versions.values())) != 1:
        fail(f"manifest versions differ: {versions}")
    current = next(iter(versions.values()))
    m = VERSION_RE.match(current)
    if not m:
        fail(f"unrecognized version {current!r}")
    major, minor, patch = (int(x) for x in m.groups())
    if bump == "major":
        major, minor, patch = major + 1, 0, 0
    elif bump == "minor":
        minor, patch = minor + 1, 0
    else:
        patch += 1
    new = f"{major}.{minor}.{patch}"
    tag = f"v{new}"
    if tag_exists(tag):
        fail(f"tag {tag} already exists")

    changelog = read("CHANGELOG.md")
    section = re.search(r"^## \[Unreleased\][ \t]*\n(.*?)(?=^## \[|^\[[0-9]+\.[0-9]+\.[0-9]+\]:|\Z)",
                        changelog, re.M | re.S)
    if not section or not section.group(1).strip():
        fail("CHANGELOG.md has no entries under [Unreleased]; add them in a pull request first")
    notes = section.group(1).strip()
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    changelog = changelog.replace("## [Unreleased]", f"## [{new}] - {today}", 1)
    repo = os.environ.get("GITHUB_REPOSITORY", "remi-naz/trestle")
    link = f"[{new}]: https://github.com/{repo}/releases/tag/{tag}\n"
    first_link = re.search(r"^\[[0-9]+\.[0-9]+\.[0-9]+\]:", changelog, re.M)
    if first_link:
        changelog = changelog[:first_link.start()] + link + changelog[first_link.start():]
    else:
        changelog = changelog.rstrip("\n") + "\n\n" + link
    write("CHANGELOG.md", changelog)

    for path in MANIFESTS:
        text = read(path)
        if len(VERSION_LINE.findall(text)) != 1:
            fail(f'{path} must have exactly one "version" field')
        write(path, VERSION_LINE.sub(lambda mm: mm.group(1) + new + mm.group(3), text))

    readme = read("README.md")
    readme, n = re.subn(r"(> \*\*Status:\*\* )\d+\.\d+\.\d+(, )", lambda mm: mm.group(1) + new + mm.group(2), readme, count=1)
    if n != 1:
        fail("README.md has no '> **Status:** X.Y.Z, ...' line to update")
    write("README.md", readme)

    if notes_file:
        write(notes_file, notes + "\n")
    print(f"Release prepared: {current} -> {new} ({tag})")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"new_version={new}\ntag={tag}\n")


if __name__ == "__main__":
    main()
