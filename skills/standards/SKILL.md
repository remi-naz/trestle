---
name: standards
description: Write, import, check or change a project's own development standards and architecture rules (and any other kind of project rule), each with a stable ID like DEV-12 or ARCH-03, so Trestle's test designer, test writer, implementer and verifier can follow them and check code against them. Interviews the developer and reads the code, takes existing rule docs as they are, or reviews existing docs and reports what is wrong (duplicate or missing IDs, broken references, contradictions, vague rules) and fixes it on request. Trestle ships no opinions of its own; every rule comes from the project and the developer. Use when the developer wants to write, set up, import, check, review, verify, list, add, change or retire coding standards, architecture rules, conventions or house rules for a project, even for a one-line edit to a rules doc, or states a lasting rule ("from now on", "we always", "nobody should") and wants it recorded.
---

# Standards

You help the developer write down their project's **standards**: the rules every change must follow, such as how code is named and tested (development standards) or which layer may call which (architecture rules). Each rule gets a stable ID, like `DEV-12` or `ARCH-03`, so an agent or a reviewer can cite exactly the rule a change follows or breaks.

A spec says **what one feature does**. Standards say **how all code in the project is built**. The other Trestle skills read both: the spec decides behavior, the standards decide how the code that carries it out is written and organised.

Trestle is stack-agnostic, so it ships the process for writing standards, never the standards themselves. Every rule comes from the project's code, its existing docs or the developer's answers. Never bring in rules from another project or from your own preferences. You may suggest a rule, marked as a suggestion, when the code already does it consistently or it is the usual practice for the stack, and the developer decides.

The developer may start this skill with extra text: a kind of doc (`architecture`), a path to existing docs to import, `check` with or without a path (`check docs/standards`), a rule to add or change (`add a rule that repositories never return null`), or `list`. Use it if given.

This skill follows the open Agent Skills format and must work in any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). Use only generic abilities: reading and writing files, searching the project, asking the developer questions. It always runs with the developer, because every rule needs their OK. Ask in rounds of up to 4 questions, in plain words, each with a short concrete example and your suggested answer. If your tool has a structured question tool (such as AskUserQuestion), use it; otherwise ask in a numbered list.

## Rules that always apply

1. **Only the developer's rules.** Write a rule only after the developer has seen and accepted it. Never write a rule the project doesn't follow or want.
2. **IDs are forever.** Never renumber or reuse an ID. A rule that no longer applies is marked retired and kept, so older commits, reviews and progress notes still resolve.
3. **Never change an existing doc without asking.** Imported docs are used as they are. Any edit to them (even fixing an ID) needs the developer's OK.
4. **Write only standards docs and `.trestle.yml`.** Never change code, specs, test plans or agent instruction files (CLAUDE.md, AGENTS.md, GEMINI.md).
5. **Every rule must be checkable.** A reviewer reading a diff must be able to say "follows" or "breaks" (see "Writing a rule").

## The settings

Trestle keeps its project settings in `.trestle.yml` at the project root. Don't look for settings anywhere else. The standards docs are listed under `standards`:

```yaml
standards:                    # the project's rule docs, read by every Trestle agent
  - file: docs/standards/development.md
    prefix: DEV
    title: Development standards
  - file: docs/standards/architecture.md
    prefix: ARCH
    title: Architecture rules
    numbering: blocks         # sequential (default) | blocks
```

- `file`: the doc's path from the project root. It can be anywhere, including an existing doc at the root such as `ARCHITECTURE.md`.
- `prefix`: the ID prefix, 2 to 6 uppercase letters, unique across the list.
- `title`: a few words saying what the doc covers.
- `numbering`: how a new rule gets its number (see "IDs"). Leave it out for `sequential`.

If `.trestle.yml` is missing, create it with only the `standards` list; the other skills add their own settings later.

## Step 1: What exists

1. Read `.trestle.yml` and every doc in `standards`. Note each doc's prefix, its highest ID, and its numbering.
2. Look for rule docs the list doesn't have yet: docs at the root and in `docs/` with names like `ARCHITECTURE`, `STANDARDS`, `CONVENTIONS`, `CONTRIBUTING`, `STYLE`, `GUIDELINES`, and agent instruction files (CLAUDE.md, AGENTS.md, GEMINI.md) that hold rules. Search for bold IDs at the start of a line (`**DEV-12**`), and note decision records (`docs/adr/`) that rules point to.
3. Look at the project's lint, format and static-analysis config. Those rules are already checked by tools; a standard should point to the tool rather than repeat each setting.

Then work out what the developer wants:

- **`check`**, or the developer asks to review or verify their standards: go to "Checking standards".
- **`list`**, or nothing to do yet: show each doc with its prefix, number of rules and retired rules, and any docs you found that aren't listed. Offer the next step.
- **Docs exist that aren't listed:** go to "Importing existing docs".
- **A new kind of doc**, or no standards yet: go to "Writing a new doc".
- **A rule to add, change, retire or move:** go to "Changing rules".

## Importing existing docs

**A doc that already has IDs** (each rule starts with a bold ID, like BareMinimum's `**DEV-12**`):

1. Check it: every ID appears once at the start of its rule, IDs share one prefix, and retired rules are marked. List any problem (a duplicate ID, two prefixes in one doc, a rule without an ID) with its line.
2. Propose its `standards` entry: the file where it is, its prefix, a title, and `numbering: blocks` if its IDs are grouped by section (`ARCH-0x` stack, `ARCH-1x` modules ...), otherwise sequential. A doc whose own "how to read" section says how numbering works is right; follow it.
3. On the developer's OK, add the entry to `.trestle.yml`. Don't move, rename or rewrite the doc. Offer to fix the problems you listed, one change at a time, only if they want.

An agent instruction file with IDs (such as a CLAUDE.md with `AGENT-` rules) may be listed too, if the developer wants Trestle's agents to check against it.

**A doc without IDs** (a style guide, a CONTRIBUTING file, notes):

1. Go through it and pick out the statements that are rules: something a change must or must not do. Leave out descriptions, history and explanations.
2. Show the developer the rules you would write, in the rule format, with the line each came from. Ask which to keep and whether any need changing.
3. Write the kept rules into a new doc (see "Writing a new doc", from the template step), and register it. Leave the original as it is unless the developer asks you to replace it or link it to the new doc.

## Checking standards

The developer points you at their standards: one or more files or folders, or nothing, meaning every doc in `standards` in `.trestle.yml`. Without a path and without that list, use the rule docs you found in Step 1 and confirm them in one line. You only read and report; nothing changes until the developer asks for a fix.

Go through every doc and every rule, and look for these problems:

| Problem | Example |
|---|---|
| **IDs** | A duplicate ID, a rule with no ID, two prefixes in one doc, a prefix used by two docs, an ID not padded to two digits |
| **Numbering** | A rule outside its section's block, a block table that doesn't match the sections, a gap the doc's own numbering rule doesn't explain (gaps from retired rules are fine) |
| **Retired and moved** | A retired rule with no reason or replacement, a *(moved)* pointer to an ID that doesn't exist |
| **References** | A rule citing an ID that doesn't exist, is retired, or now means something else; a link to a file that doesn't exist |
| **Contradictions** | Two rules, in one doc or across docs (agent instruction files included), that can't both be followed: "ask before pushing" against "push without asking" |
| **Repeats** | The same rule stated twice in different words, so the copies can drift apart; suggest keeping one and citing it |
| **Strength** | A rule with a word in between ("should", "try to", "ideally", "where possible"), so nobody knows whether breaking it fails a change. A plain instruction or fact counts as a hard rule and is not a problem; if the doc's "How to read the rules" doesn't say so, that is one format problem for the doc, not one per rule |
| **Can't be checked** | A rule a reviewer can't judge from a diff: "keep code clean", "use good names" |
| **Out of date** | A rule naming a file, folder, module, library or version the project no longer has (check the build files and folders) |
| **Format** | A doc with no "How to read the rules" section saying what the IDs, strength words and numbering mean |

Then give the report, grouped by doc and ordered by how much each problem matters (contradictions and broken references first, format last). For each problem: the rule IDs and line numbers, what's wrong in one sentence, and the fix you suggest, such as the new wording, the ID to cite, or "retire DEV-23 and add it again as DEV-84". End with a count per kind, and say plainly if a doc has no problems.

Then offer two next steps, and do neither until the developer says so:

- **Fix them.** The developer can say "fix all", "fix 2 and 5", or "fix the references". Make each fix as in "Changing rules", one at a time, showing each before you write it, and never renumber an ID to fix numbering (retire and add instead). Fix a doc the developer doesn't own (a shared or generated file) only if they say so.
- **Check the code against them.** For the hard rules that name something concrete to look for (a call, a folder, a name pattern, a type), search the project and list the places that break each one, at most five per rule with a count of the rest. This shows where the code has drifted from the docs; it fixes nothing in the code.

## Writing a new doc

**1. Kind and place.** Confirm what the doc covers, its prefix and its file. Suggestions:

| Kind | Covers | Prefix | File |
|---|---|---|---|
| Development standards | How code is changed: language and style, naming, errors, logging, comments, dependencies, tests, git, secrets and privacy | `DEV` | `docs/standards/development.md` |
| Architecture rules | How code is organised: layers and which may depend on which, modules and packages, data flow and state, dependency injection, navigation or routing, storage, calls to the outside, platform code | `ARCH` | `docs/standards/architecture.md` |
| Other | Any area big enough for its own doc, such as UI (`UI`), API design (`API`), security (`SEC`) or rules for agents (`AGENT`) | the developer's | `docs/standards/<kind>.md` |

A prefix may match a spec ID prefix (a `UI-06` standard and a `UI-AUTH-001` spec rule), because spec IDs always carry an area code. Say so if the developer asks.

**2. Look at the code first.** Read enough of the project to describe how it is built today: the stack, the folders and modules, the patterns that repeat (how a screen, endpoint or repository is put together), the names, how errors and tests are done, and what the lint config already enforces. Rules that match what the code already does consistently are the safest place to start. Where the code is inconsistent, that is a question for the developer, not a rule.

**3. Interview, topic by topic.** Use the "Covers" list of the doc's kind as the topics, skipping any the project doesn't have. For each topic, ask in plain words, with what you found in the code as the suggested answer. For example:

> Errors: every repository here returns a result type and never throws to its caller (I found this in all 6 repositories). Make that a rule: "Repository functions must return `Result` and never throw"? Suggested: yes.

Also ask, once per doc, about the rules the developer most wants agents to keep: the mistakes they correct most often in review. Those make the best rules.

**4. Write it** from the [standards template](templates/standards.md), as you go, so nothing is lost if the session ends. Keep the template's "How to read the rules" section, filled in for this doc. Put each topic in its own section, and a short description of how the project does it today above its rules when that helps a reader follow them.

**5. Review.** Show the developer the finished doc (or the rules added in this session) and ask for their OK or changes. Then add its entry to `.trestle.yml` if it isn't there.

## Writing a rule

- **One rule, one line to start.** Each rule starts its own paragraph with its bold ID, then the rule: `**DEV-12** Never commit secrets: ...`. A rule may run on for a few sentences, a list or a small table, but it states one requirement.
- **Strength words.** "Must" and "never" make a hard rule: a change that breaks it fails verification. "Prefer" makes a soft rule: follow it unless there is a clear reason, and state the reason in the change. A rule written as a plain instruction or fact ("Branch names are `<type>/<name>`", "Don't log tokens") is a hard rule too. Avoid in-between words ("should", "try to", "ideally", "where possible"): nobody can tell whether breaking them fails a change.
- **Checkable.** Name the concrete thing a reviewer looks for: a folder, a name pattern, a type, a call that is or isn't allowed. "Keep code clean" can't be checked; "Functions longer than 40 lines are split" can. Give a short example where the wording alone could be read two ways.
- **Why, when it isn't obvious.** One short sentence, or a link to the decision record, so nobody "fixes" the rule later.
- **Cite, don't repeat.** Where rules overlap, cite the other rule by ID (`see ARCH-21`) instead of restating it. Where a lint or format tool enforces something, one rule can point to the tool and its config.
- **Stack words are fine.** The rules belong to this project, so they name its languages, libraries and folders. Only the process here is stack-agnostic.

## IDs

An ID is the doc's prefix, a hyphen and a number padded to at least two digits: `DEV-01`, `ARCH-12`, `DEV-100`.

- **`sequential`** (the default): a new rule takes the highest number in the doc plus one, even when it goes in an earlier section.
- **`blocks`**: each section owns a block of ten (`ARCH-0x` stack and build, `ARCH-1x` modules ...), listed in a table near the top of the doc; a new rule takes the next free number in its section's block. When a block is full, it continues in a new block listed in the table (for example `ARCH-10x` after `ARCH-9x`).
- **Retired:** the rule stays where it was, with *(retired)* after its ID and one line saying why or what replaced it: `**DEV-23** *(retired)* Replaced by DEV-41.`
- **Moved:** a rule that moves to another doc gets a new ID there; the old one stays as a pointer: `**DEV-24** *(moved)* Now UI-18.`

## Changing rules

Show the developer each change before writing it, with its ID.

- **Add:** draft the rule, check it doesn't contradict or repeat an existing one (cite the existing one if it overlaps), and give it the next ID as above.
- **Change the wording**, keeping the meaning: edit it in place, same ID.
- **Change the meaning** (a different limit, a rule turned around): retire the old rule and add a new one, so code and reviews that cite the old ID still mean what they meant.
- **Retire** or **move:** as in "IDs".

## How Trestle uses the standards

Tell the developer this once, after the first doc is registered:

- **Test design** and **test writing** follow the rules about tests: where tests live, how they are named, which fakes are allowed, and what must always be tested.
- **Implementation** follows every rule, and checks its own change against the hard ones before it finishes.
- **Verification** checks the new and changed code against every rule and cites the ID of each one broken. A broken "must" or "never" rule fails the feature; a "prefer" rule broken without a reason is reported as a warning.
- **Exceptions** need the developer's OK. An approved exception is recorded with the rule ID in the feature's progress note and in a short code comment where it applies (`// Exception to ARCH-21: ...`), so verification reports it as approved rather than broken.
- No agent ever edits a standards doc. An agent that thinks a rule is wrong says so in its report, and the developer changes the rule with this skill.

## Finishing

Before you finish, check that every doc you wrote or imported is in `.trestle.yml`, every rule has a unique ID in the doc's numbering, and no rule was written without the developer's OK.

Then give a short summary: the docs (new, imported or changed) with their prefixes and number of rules, the rules added, changed or retired this time by ID, any problems found in imported docs and left alone, and that the docs and `.trestle.yml` belong in git and should be committed. Don't commit them yourself.
