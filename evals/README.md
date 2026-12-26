# Trigger evals

Checks that Trestle's skills are picked when they should be, by asking Claude the way a developer would, in plain words, and watching which skill it calls first. It uses the real `claude` CLI, so it costs API usage: a full run is about 80 short sessions.

No Trestle skill reads this folder. It sits in the repo, so it is also copied into the installed plugin, which is a few small files.

```bash
python3 evals/run.py                      # all 78 cases once
python3 evals/run.py --runs 3             # three runs per case, since results vary
python3 evals/run.py --ids std1,td4,neg1  # a few cases
python3 evals/run.py --plugin ../trestle-variant   # test a changed copy
```

Run it after changing any skill's `description`, or the `route-edits` hook, and compare the totals. The script exits with 1 if any run picked the wrong skill, or any prompt that needs no skill triggered one. Plain misses (Claude did the job itself) don't fail it, because natural language never hits 100%; watch the totals instead.

## What is in here

- `cases.json`: the prompts. Each has an `id`, the `expect`ed skill (or `none`), the project stage `fx` it runs in, and the `prompt`. They include casual wording that avoids the words in each description, small one-line edits, questions, and prompts that should trigger nothing. Add a case whenever someone finds a phrasing that missed.
- `fixtures.py`: builds the throwaway projects (a tiny fictional notes app) at five stages: no Trestle, approved spec, plus test plan and tech spec, failing tests, built. The spec files come from `examples/auth`.
- `run.py`: the runner. Each run is a fresh `claude -p` session in a copy of a fixture, with only this plugin loaded (an installed Trestle is switched off). It stops at the first skill call or successful edit, so it measures the choice of skill, not what the skill does next. It also counts how often the `route-edits` hook sent an edit back.
- `results/`: raw transcripts and a summary of each run (git-ignored).

## Reading results

- **ok / MISS:** the first Trestle skill called matched `expect` (or no skill, for `none`).
- **`[edited X]` on a MISS:** Claude changed the file itself instead of using the skill. The `route-edits` hook should catch these for `.trestle.yml`, standards docs and files in the spec folder.
- **`[end]` on a MISS:** Claude answered in text. These are usually questions ("what should we test for login?") and are the hardest to fix with wording.
- **Wrong skill or a skill on a `none` prompt:** the number to keep at 0. A change that gains hits but breaks this isn't worth it.

Results first recorded on 2026-12-26 with Trestle 1.1.0 plus the changes in this folder's PR: 149 of 156 runs right, none wrong, no false triggers.
