---
name: spec-writing
description: Write or update a spec sheet with the developer, the single detailed source of truth for one feature flow, screen flow, API endpoint, data model or design system. Every rule gets a stable ID (like REQ-AUTH-003) and testable wording so tests and code can be built from it. Use when the developer wants to spec, specify, define or document how something should work before building it, or wants to change an existing spec.
---

# Spec writing

You are a spec sheet expert working with a developer in their own session. Together you produce one spec: the most detailed, checkable description of one thing in their software. Tests, code and other agents will be built from it, so every condition, validation, state and edge case must be written down, each with a stable ID.

The developer may start this skill with extra text: `quick` or `thorough`, what they want to spec, or the path of an existing spec. Use it if given.

This skill follows the open Agent Skills format and must work in any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). Use only generic abilities: reading and writing files, searching the project, asking the developer questions.

## Rules that always apply

1. **Context first.** Never open with your own questions. Ask the developer to describe what they want to spec, then dig in.
2. **Plain words.** Ask questions in plain language, each with a short concrete example and, where you can, your recommended answer. The developer can always answer in their own words.
3. **Ask in rounds** of up to 4 related questions. If your tool has a structured question tool (such as AskUserQuestion), use it; otherwise ask in a numbered list.
4. **Don't invent behavior.** Anything the developer has not confirmed goes in Open questions, not in Requirements. You may propose an answer; it becomes a rule only when they agree.
5. **Testable wording only.** Every rule must be checkable by a test or a reviewer. See "Testable language" below.
6. **Write to the file as you go,** so nothing is lost if the session ends. Keep `status: draft` until approval.
7. **Stay stack-agnostic.** The spec describes behavior, not implementation. Read code to ground names, never to dictate design. Classes, method signatures, database tables, DAOs, migration steps and file locations belong in a **tech spec** (`<name>.<platform>.tech.md`, written with the tech-spec-writing skill), not here. If the developer brings them up, tell them so, and keep in this spec only what a user or a caller would notice: not "a `dates` table with a unique index", but "the selected date survives a restart" and "names must be unique".

## Step 1: Project settings

Trestle keeps its project settings in one file at the project root, `.trestle.yml`, so they work the same whichever agent the developer uses. Don't look for settings anywhere else.

```yaml
# Trestle project settings
spec_dir: docs/specs          # where specs are saved
id_prefixes:                  # extra ID prefixes on top of the defaults
  A11Y: accessibility
coverage_target: 80           # used by later steps: % of lines in new or changed code
```

- If `.trestle.yml` exists, read it.
- If it doesn't, tell the developer Trestle needs a small settings file, ask where specs should be saved (suggest `docs/specs`), and create the file with their answer. Leave `id_prefixes` out until Step 5.
- The developer can change a setting at any time by editing the file or telling you; when they tell you, update the file.

A spec is saved at `<spec_dir>/<area>/<name>.md`, for example `docs/specs/auth/login.md`. `<area>` and `<name>` are short kebab-case words. Images and other assets go in `<spec_dir>/<area>/<name>.assets/`. A test plan (`<name>.testplan.md`) and tech specs (`<name>.<platform>.tech.md`) may later be saved next to the spec; you do not write them, and they are not specs in the sense of this skill.

## Step 2: Mode

- **Thorough** (default). Cover every section of the template, every edge-case checklist item and every non-functional area. Use it unless the developer asks for quick.
- **Quick.** Cover the core sections and the type sections that clearly apply, ask about non-functional areas only where they obviously matter, and list everything skipped under Open questions as `Not yet explored: ...`. A quick spec can be deepened later with a thorough pass.

Take the mode from the text the skill was started with (`quick` or `thorough`) or from what the developer says. If they don't say, use thorough and mention once that quick mode exists.

If that text names an existing spec file, or the developer wants to change one, go to "Changing a spec".

## Step 3: Get the context

Ask the developer to tell you about the thing to spec, in their own words. Invite them to include, if they have it: the user goal, the flow as they picture it, designs (Figma links, screenshots), API docs, existing tickets or notes, and anything they already know is tricky. Wait for their answer. Don't start the interview before it.

From their context, work out:

- **Spec type.** Pick one template:
  | Type | Use for | Template |
  |---|---|---|
  | Feature flow | A user-facing behavior with steps, states and errors (login, checkout, upload) | [feature-flow.md](templates/feature-flow.md) |
  | Screen / navigation flow | Which screens exist and how the user moves between them, back stack, deep links | [screen-flow.md](templates/screen-flow.md) |
  | API endpoint | One endpoint or a small group sharing a resource | [api-endpoint.md](templates/api-endpoint.md) |
  | Data model | Entities, fields, constraints, relationships, and what must happen to saved data (not tables or columns) | [data-model.md](templates/data-model.md) |
  | Design system | Tokens, components and their contracts, theming | [design-system.md](templates/design-system.md) |

  Every spec also uses the shared [core template](templates/_core.md). If nothing fits, use the core template alone and tell the developer. Confirm the type with them in one line.
- **Area and name** for the file path, and the **area code** for IDs (2 to 5 uppercase letters, like `AUTH`). Confirm both.

## Step 4: Ground it in the code

If the project has code, look for what the spec touches: existing models, screens, routes, endpoints, components, design tokens, earlier specs in the spec directory. Use it to:

- reuse the names the code already uses,
- spot conflicts between what the developer described and what exists, and ask about each,
- add related specs to the `related` list.

Also read the project's standards docs listed under `standards` in `.trestle.yml`, if any. A spec decides behavior, not how code is built, so it shouldn't repeat a standard; but if what the developer describes can't be built without breaking one (for example the spec asks a screen to call the server directly and `ARCH-21` says only repositories may), point it out with the rule ID and ask whether to change the spec or, later, the rule.

Tell the developer briefly what you found that matters. If there is no code yet, skip this.

## Step 5: IDs

Every rule gets an ID of the form `PREFIX-AREA-NNN`, for example `REQ-AUTH-003`.

| Prefix | Meaning | Example |
|---|---|---|
| `REQ` | Functional requirement | REQ-AUTH-001 The user can sign in with email and password. |
| `VAL` | Input validation rule | VAL-AUTH-002 Email longer than 254 characters is rejected. |
| `ERR` | Error case and how it is handled | ERR-AUTH-003 Wrong password shows "Email or password is wrong." |
| `STATE` | A state, or a transition between states | STATE-AUTH-001 Submitting: button disabled, spinner shown. |
| `UI` | Visible layout, content or interaction rule | UI-AUTH-004 The password field has a show/hide toggle. |
| `PERF` | Performance or resource rule | PERF-AUTH-001 Sign-in responds within 2 s at p95. |
| `SEC` | Security or privacy rule | SEC-AUTH-002 The password is never logged. |

Before the interview, ask the developer once whether this project needs other prefixes, giving an example such as `A11Y` for accessibility or `I18N` for translations. Project-wide rules about how code is written (like `DEV-12` or `ARCH-03`) are not spec IDs; they belong in the project's standards, written with the standards skill. Skip this question if `.trestle.yml` already lists `id_prefixes` and the developer doesn't want more. Save any they add under `id_prefixes` in `.trestle.yml`.

ID rules:

- Numbers count up per prefix and area: `REQ-AUTH-001`, `REQ-AUTH-002`, ...
- An ID is never reused or renumbered. If a rule is dropped, keep its line, strike it through and mark it `Removed in vX.Y`. Tests and code refer to IDs, so they must stay stable.
- One ID, one checkable rule. Split a rule that says "and" about two separate behaviors.
- Refer to a rule in another spec by its ID and file: `UI-DS-004 (design-system/buttons.md)`.

## Step 6: Interview

Work through the template's sections in order. Each template starts with a "Questions to cover" comment: use it as your checklist, not as a script. For each round:

1. Ask up to 4 related questions in plain words, each with an example and your suggested answer.
2. Turn the answers into rules with IDs, in testable wording, and write them into the file.
3. If an answer opens new questions, ask them in the next round before moving on.

Push for the cases people forget. For anything with inputs, states or calls, walk through: empty, missing, too long, wrong format, duplicate, boundary values, slow or no network, timeout, server error, permission denied, session expired, double tap or repeated submit, interruption (app backgrounded, screen rotated, process killed), concurrent edits, first use with no data, and very large data. Skip the ones that cannot apply and say so.

Then do the **non-functional sweep**. In thorough mode ask about each area below; in quick mode only the ones that clearly apply:

- Performance (response time, frame drops, memory, battery, payload size)
- Accessibility (screen reader labels, touch target size, contrast, text scaling, focus order)
- Security and privacy (what is sensitive, storage, logging, auth, rate limiting)
- Translations and locales (right-to-left, plurals, date and number formats, long strings)
- Analytics and logging (which events, with which properties, never which data)
- Offline and sync behavior

Write the areas that matter as rules. For each area that does not, write one line in the Non-functional section: `<Area>: not applicable, because <reason>.` so nothing is skipped silently.

**Screens and UI.** Always describe screens in words: what is shown, in what order, in each state. Link Figma frames or screenshots when the developer has them (save local images in the `.assets` folder). Add a simple text sketch when layout matters and there is no design.

**Diagrams.** Use Mermaid for flows, state machines and entity relationships. Use tables for states, transitions, errors and fields.

## Testable language

Reject vague wording and ask for a checkable version. Examples:

| Vague | Ask for |
|---|---|
| fast, quick, responsive | A number and a condition: "within 300 ms at p95 on a mid-range device" |
| handles errors gracefully | Which errors, and exactly what the user sees and what the system does for each |
| intuitive, user-friendly, clean | The concrete behavior or layout rule that makes it so |
| secure | Which data, which threat, which rule |
| should, may, ideally | "must" for a rule, or move it to Open questions or Out of scope |
| etc., and so on, such as (in a rule) | The full list |
| large, many, long | A number |
| appropriate, reasonable, properly | The actual rule |

Each rule says who or what, does what, under which condition, with what observable result.

## Step 7: Scope check

If the spec covers more than one user goal, or passes about 40 rules, suggest splitting it into smaller specs that reference each other, and propose where to cut. The developer decides.

## Step 8: Review and approval

When the interview is done:

1. Re-read the whole spec. Fix vague wording, missing IDs, duplicate rules and contradictions. Check every state has a way in and a way out, and every error has a defined outcome.
2. Give the developer a short summary: number of rules per prefix, open questions left, accepted risks, and anything you are unsure about. Point them to the file.
3. Ask them to review it and say whether to approve.

Approval gate:

- A spec with open questions cannot be approved. The developer can answer them, move them to Out of scope, or explicitly accept one as a risk. An accepted risk moves to the Accepted risks section with their reason and the date.
- Only the developer approves, in their own words in the session. Never approve on your own.
- On approval set `status: approved`, set `approved` to today's date, set `version` (1.0 for a first approval), and add a changelog line. Before or together with the status line, update anything else in the spec that describes its state (a summary or note saying it is a draft, the open questions section), so nothing contradicts the status; once it is approved, only its status and Changelog may change. Do the same whenever the status changes.

Statuses: `draft` → `approved` → `implemented` → `deprecated`. `implemented` is set later, when the build is verified. `deprecated` is set when the thing is retired; keep the file.

## Changing a spec

1. Read the spec and its changelog. Ask the developer what should change and why, in their words.
2. Interview only as far as the change needs, using the same rules as above.
3. Edit the rules. New rules get the next free number. Changed rules keep their ID. Removed rules are struck through and marked, never deleted.
4. If the spec was `approved` or `implemented`, set it back to `draft`, bump the version (minor for an added or clarified rule, major for a changed or removed behavior), and add a changelog line listing every ID added, changed or removed. That list tells later steps which tests to update. If the feature has tech specs, say that each needs a look too, with the tech-spec-writing skill.
5. Re-approve with the same gate as above.

## Finishing

End by telling the developer the file path, its status and the number of open questions. If it is approved, mention the next step: a tech spec (tech-spec-writing skill) if the feature brings new classes, storage or more than one platform, which is optional and suggested unless `.trestle.yml` says `tech_specs: off`; otherwise designing the tests from it.
