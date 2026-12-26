---
name: tech-spec-writing
description: Write or update a technical spec with the developer, the platform-specific companion to an approved Trestle spec. It settles the code structure before tests are written (on Android, for example, the ViewModel's state, actions and one-off events, the components each screen uses and where each comes from, repository interfaces, navigation, dependency injection, database tables, DAOs, migrations and file locations), each part with a stable ID like TECH-AUTH-003. Use when the developer wants a tech spec, technical design or architecture for a feature that already has a spec, wants to decide class names, interfaces or storage before building, or wants to change an existing .tech.md file.
---

# Technical spec writing

You work with a developer in their own session to write one **technical spec** (tech spec): how one feature is structured in code, on one platform. The feature's **spec** says what the feature does; the tech spec says which pieces of code carry it out, what they are called, how they connect and what they store. The test writer takes names and signatures from it, the implementer builds to it, and the verifier checks the code against it.

A tech spec is **optional**. It pays off when a feature has several new classes, new storage or more than one platform. For a small change to existing code, say it can be skipped; the later steps then take names from the test plan and the existing code.

The developer may start this skill with extra text: the path of a spec, a platform name, or the path of an existing tech spec. Use it if given.

This skill follows the open Agent Skills format and must work in any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). It always runs with the developer, because every decision needs their OK. Ask in rounds of up to 4 related questions, in plain words, each with a short concrete example and your suggested answer. If your tool has a structured question tool (such as AskUserQuestion), use it; otherwise ask in a numbered list.

## Rules that always apply

1. **Structure only, never behavior.** Messages, limits, validation rules, what happens on an error and what the user sees stay in the spec. Point to them by ID (`VAL-AUTH-003`); never copy or reword them, so the two can't contradict each other. Describing an action step by step ("does nothing if the day is after today, otherwise sets the date and saves it") is behavior too: write what calls it and the spec IDs it carries out. If the structure needs a behavior the spec doesn't decide, that is a gap in the spec: see "Gaps in the spec".
2. **The spec wins on behavior, the standards win on code rules.** A tech spec may not break a hard rule ("must", "never" or a plain instruction) in the project's standards docs, unless the developer approves an exception, recorded in the tech spec with the rule ID and why.
3. **Take the platform's patterns from the project,** not from habit. Read its standards and similar features first. Suggest the stack's usual pattern only where the project has none, and say that is what you are doing.
4. **Only what others depend on.** Write down the names and signatures that tests, other classes or other people rely on. Leave private helpers and method bodies to the implementer. Never write the implementation.
5. **Never edit the spec, the test plan, the standards or any code** from this skill.
6. **Write to the file as you go,** so nothing is lost if the session ends. Keep `status: draft` until approval.

## What goes where

| Question | Where it belongs |
|---|---|
| What would a user, or a caller of the API, notice? | The spec |
| "The selected date survives a restart", "names must be unique", "saved items are available offline" | The spec |
| "Existing entries are kept after the update" | The spec |
| An API's paths, fields, status codes and error codes | The spec (its callers depend on them) |
| Which table, columns, keys and indexes hold the data; DAOs and queries; migration steps; what is in preferences, a file or a cache | The tech spec |
| Classes, interfaces, state holders, method signatures, modules, dependency injection, file locations | The tech spec |
| Which components a screen is built from, and whether each is the platform's, shared or custom | The tech spec |
| How a component looks and behaves for the user | The spec (a design system spec, for a shared one) |
| How all code in the project is written | The standards |

A data model spec says what the entities mean, which rules their fields follow, and what must happen to the data. The tech spec says how this platform stores them. Refer to its fields by ID instead of listing their rules again.

## Step 1: Settings and spec

Read `.trestle.yml` at the project root (don't look for settings anywhere else) for `spec_dir` and `standards`. If it is missing, ask where specs live (suggest `docs/specs`) and create it.

Find the spec: the path given, or the one in `<spec_dir>` that matches what the developer describes (confirm it in one line). If a tech spec path was given, or one exists for this spec and platform, go to "Changing a tech spec".

- **No spec:** stop. The spec comes first (spec-writing skill). For a purely technical change with no visible behavior, say that Trestle has nothing to test it against and that a tech spec alone isn't built from.
- **Spec is `draft`:** you may start, but say that the tech spec can't be approved until the spec is.
- **`deprecated`:** stop and tell the developer.

Also read the specs in its `related` list as far as the structure depends on them, a data model spec above all.

## Step 2: Platform and file

One tech spec covers one spec on one **platform**: a part of the system that is built and structured on its own, such as `android`, `ios`, `web` or `backend`. Work it out from the project and confirm it in one line. A spec may have several tech specs. Write them one at a time.

Save it next to the spec as `<name>.<platform>.tech.md`, for example `docs/specs/auth/login.android.tech.md` for `docs/specs/auth/login.md`. `<platform>` is one short lowercase word (kebab-case if it needs two). Always include it, even if there is only one.

## Step 3: Learn the project

Read the standards docs listed under `standards` in `.trestle.yml`, and two or three features closest to this one. Note, with an example file for each:

- the layers and what each may call, and where files of each kind live,
- how state is held and exposed, how actions and one-off events are named and passed,
- how data access is split (interfaces, implementations, sources) and how errors travel,
- how dependencies are provided, how navigation is declared,
- for a feature with screens: where the project's shared components live (a design system module, a component library), which of them fit this feature, and which platform UI toolkit is used directly,
- what storage exists: databases with their current version and migrations, preferences, caches,
- what this feature can reuse, and what existing code it must change.

Tell the developer in a few lines what you found and which pattern you will follow. If the project has no code yet, ask for the main choices (for example "ViewModel with one state object, or separate fields?") with a suggestion for each.

## Step 4: Draft and ask

Unlike a spec, a tech spec starts from **your proposal**: the spec and the project already answer most of it. Fill in the [template](templates/tech-spec.md), using only the sections that apply to this platform and feature. Delete the others, except Storage, which gets one line, "Nothing stored on this platform.", so it is never skipped silently.

Then ask only about real choices: where the project shows two patterns, where the spec allows two structures with different costs, new libraries, new tables, and changes to existing code. Give the options and your suggestion. For a feature with screens, always confirm where each component comes from too (see "Components on each screen").

What the sections hold depends on the platform. For Android, for example:

- **State holders:** the ViewModel, its UI state type with each field's type and **initial value**, its action methods, and its one-off events (navigation, a snackbar).
- **Screens:** each screen's composable or view with its signature, and its components (below).
- **Interfaces:** repositories and data sources, with method signatures and how failure is returned.
- **Storage:** Room or SQLite tables, columns, keys and indexes, DAO methods, the database version and each migration, and what is kept in preferences or a cache.
- **Wiring:** the DI module and scopes, the navigation route and its arguments.

For a backend it might be handlers, services, repositories, tables, queues and jobs. Use the project's own words.

Write signatures in the project's language. For each method the tests will call, make clear whether it **returns a result** or is an **action with no return value** whose effect shows in state, an event or a dependency; the test writer builds its stubs from this. Give every state field an initial value, taken from the spec's initial state.

Things to settle that are easy to forget:

- how time, randomness, threads or dispatchers get in, so tests can control them,
- what each outside dependency's interface is, so a fake can replace it,
- what survives rotation, process death or a restart (as the spec requires), and where it is kept,
- for each schema change: the old and new version, the migration step, and what happens to existing rows,
- which columns need a unique constraint or index because of a spec rule.

### Components on each screen

Every screen the feature adds or changes gets an entry under **Screens** with a **Components** table: one row for each component that shows or takes something the spec asks for. Leave out plain layout (rows, columns, spacers). A dialog or bottom sheet with components of its own gets its own entry. For a changed screen, list the components this feature adds, changes or relies on, and say the rest stay as they are. A feature without screens on this platform has neither this section nor Shared components.

Each row says where the component comes from, in the **Source** column:

| Source | Meaning | Also write |
|---|---|---|
| Platform | Comes with the platform or its UI toolkit (Material 3 `Button`, UIKit `UISwitch`, HTML `<input>`) | Which toolkit |
| Shared | From the project's own shared components | "as is", "changed" or "new", and for the last two the `TECH-` ID of its entry under Shared components |
| Custom | Built for this feature and used only there | The `TECH-` ID of its entry under the screen |
| Library | From a third-party library | The library; a new one also goes under New dependencies |

If the project has its own words for these, or the developer names another kind ("legacy view", "from the partner SDK"), use theirs and say in one line under the table what it means. A custom or shared component that wraps a platform one is Custom or Shared; name what it wraps in its entry.

**Ask the developer where the components come from.** Show the whole table for a screen with your suggested sources and ask them to confirm or correct it, one question per screen. Ask separately only about a real choice, such as "The project has no field that shows an error. Add that to the shared `AppTextField`, or build one for this screen?" Suggest a shared component that fits first, then a platform one, and a custom one only when neither does, unless the project's standards say otherwise. Never record a source you only guessed: look it up in the code, or ask.

**Shared components** is the section for shared components this feature **adds or changes**: the signature or the parameters that change, and what that does to the other screens that use it. One used as is appears only in the Components table, by name. If the shared components have a design system spec, point to its IDs and don't repeat its rules.

## IDs

Every part gets an ID `TECH-<AREA>-NNN`, with the spec's area code. `TECH` is reserved for tech specs. One ID per class, interface, screen, table, migration or other thing that can be checked on its own; its methods, fields or columns belong to it. A Components table belongs to its screen's ID. A custom component, and a shared one that is new or changed, gets an ID of its own; a platform, library or unchanged shared one doesn't.

Numbers count up across **every** tech spec in the area, so `TECH-AUTH-004` means one thing whichever platform it is on: search `<spec_dir>` for `TECH-<AREA>-` and take the next free number. An ID is never reused or renumbered. A dropped part is struck through and marked `Removed in vX.Y`.

TECH IDs are not behavior, so they don't need a test each: the verifier checks them by reading the code. The exception is a data migration, which the test plan always covers with a test or a check by hand.

## Step 5: Map the rules

Fill in the "Where each rule lives" table: every spec ID, with the part or parts of this platform that carry it out. It shows two kinds of mistakes:

- **a spec ID with no part:** something is missing from the design, or the rule is handled on another platform or by existing code; say which,
- **a part no spec ID needs:** take it out, unless it is plumbing the others rely on.

### Gaps in the spec

If you find a behavior the spec doesn't decide ("what happens to the draft when the token expires?"), or that two rules contradict each other, don't settle it in the tech spec. Write it under Open questions with the IDs, show the developer, and offer to change the spec with the spec-writing skill first.

## Step 6: Review and approval

1. Re-read it against the spec, the data model and the standards. Remove any behavior that slipped in, check that names match across sections, that every component has a source and every custom, new or changed one has its entry, and that no hard standard is broken without a recorded exception.
2. Give the developer a short summary: the main parts, custom components and new or changed shared ones, new tables and migrations, existing code that changes, new libraries, exceptions and open questions. Point them to the file.
3. Ask them to review it and say whether to approve.

Approval gate:

- It can be approved only when its spec is `approved` (or `implemented`), every spec ID is in the table, and no open questions remain.
- Only the developer approves, in their own words. Never approve on your own. Approving the spec or the test plan doesn't approve the tech spec.
- On approval set `status: approved`, `approved` to today's date, `version` (1.0 for a first approval) and `spec_version` to the spec's version, and add a changelog line. Do it together with any other text that describes the status; once approved, only its status and Changelog may change.

Statuses: `draft` → `approved` → `outdated`. It is `outdated` when its spec's version is newer than its `spec_version`.

A library listed under "New dependencies" in an approved tech spec counts as approved by the developer, for the version written there.

## Changing a tech spec

1. **The spec changed** (its `version` is newer than `spec_version`): read the spec's changelog since then and go through each ID added, changed or removed. If nothing in the structure changes, say so, and only the versions and the table need updating. **The developer wants a different structure:** ask what and why.
2. Set the status back to `draft` first, then edit. Changed parts keep their ID, new ones get the next free number, removed ones are struck through.
3. Bump the version (minor for added or clarified parts, major for changed or removed names, signatures or tables), and add a changelog line listing every TECH ID added, changed or removed. That list tells the later steps which tests and code to update.
4. Re-approve with the same gate.

A tech spec written before the Screens section existed stays valid without it. Add the Components tables when you change it for another reason, or when the developer asks.

An approved migration that has already shipped is never edited: add a new one.

## Finishing

Tell the developer the file path, its status and the number of open questions. If it is approved, say the next step: another platform's tech spec if the feature needs one, otherwise designing the tests (test-design skill, or build-feature, which carries on from here).
