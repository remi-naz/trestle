# Decisions

Every product decision for Trestle, with the question, the answer, the date and any reasoning given.
Re-read this file at the start of each phase. When a decision changes, update the entry and note the change.

## Phase 0: scope, identity and environment

### D-001 Plugin name
- **Question:** What should the plugin be called?
- **Answer:** Trestle. Plugin and marketplace id `trestle`, display name "Trestle". Replaces the `devflow` placeholder from the plan.
- **Date:** 2026-12-19

### D-002 Hosting
- **Question:** Which GitHub account hosts it? Public or private?
- **Answer:** The user's own GitHub account (`remi-naz`), public repository. Repo name `trestle` (confirmed): install with `/plugin marketplace add remi-naz/trestle`.
- **Date:** 2026-12-19
- **Changed 2026-12-19:** Trestle is now listed in a separate marketplace repo, `remi-naz/plugin-basket` (marketplace name `plugin-basket`), so future plugins can share it. Install with `/plugin marketplace add remi-naz/plugin-basket`, then `/plugin install trestle@plugin-basket`. Trestle's own `marketplace.json` was removed.

### D-003 Audience
- **Question:** Who will use it?
- **Answer:** Built for the user personally. Public so anyone can use it, and a few friends might. Personal, not work related.
- **Date:** 2026-12-19
- **Implication:** Defaults can be opinionated toward the user's workflow, but docs must be good enough for a stranger to install and use it.

### D-004 Stacks and project types
- **Question:** Which languages, frameworks, test runners and project types?
- **Answer:** Mostly Android, sometimes backend. The plugin must stay fully stack-agnostic and usable for any project the user starts.
- **Date:** 2026-12-19
- **Implication:** No stack-specific logic in skills. Test commands, folders and frameworks are read from the project (CLAUDE.md) or asked once. Compiled languages like Kotlin must be handled generically (e.g. stubs so red-phase tests compile).

### D-005 Interactive vs. delegated split
- **Question:** Use the plan's split (section 3.1), or make the Spec and TDD experts subagents too?
- **Answer:** Approved as proposed. Spec writing is a main-session skill; test design is a skill plus an agent; test writer and implementer are agents; the orchestrator is a main-session skill; the spec verifier is an optional agent.
- **Date:** 2026-12-19

### D-006 Models per role
- **Question:** Model preferences per role? Cost limits?
- **Answer:** By default, `sonnet` for the narrow agents (test writer, implementer) and `opus` for the designers (test designer, and spec verifier unless decided otherwise). No cost limits stated.
- **Date:** 2026-12-19

### D-007 Test bed and prior art
- **Question:** Is there a project to test on? Any prior art or templates?
- **Answer:** The user has test-bed projects (Android projects BareMinimum and Oar). No spec templates or prior art to base this on.
- **Date:** 2026-12-19

### D-008 License
- **Question:** Which license?
- **Answer:** MIT. The user had no preference and asked Claude to pick; MIT is the simplest permissive license and fits a public personal project.
- **Date:** 2026-12-19

### D-009 Commit identity
- **Question:** Which identity should commits use?
- **Answer:** The same as the user's personal projects (BareMinimum, Oar): `Ridill <69680701+remi-naz@users.noreply.github.com>`, set in this repo's local git config. Never the global work email. Author name in the manifests is also "Ridill".
- **Date:** 2026-12-19

## Phase 1: spec writer

Answers given 2026-12-19. D-018 to D-027 were Claude's suggestions; the user approved all of them on 2026-12-19.

### D-010 How a spec session starts
- **Question:** Should the spec writer lead with questions, or should the developer give context first?
- **Answer:** Context first. The developer describes the feature flow or spec they are building, then Claude digs in with questions.
- **Date:** 2026-12-19

### D-011 Interview depth
- **Question:** Exhaustive by default, fast-then-iterate, or a quick and a thorough mode?
- **Answer:** Offer a quick mode and a thorough mode. Thorough is the default, because specs should be as detailed as possible.
- **Date:** 2026-12-19

### D-012 Spec types in v1
- **Question:** Which spec types need templates in v1?
- **Answer:** Feature flow, screen/navigation flow, API endpoint, data model and design system, plus the shared core. Others (theme, state machine, etc.) can be added later. The user accepted Claude's suggested set.
- **Date:** 2026-12-19

### D-013 ID scheme
- **Question:** Is `PREFIX-AREA-NNN` good, and with which prefixes?
- **Answer:** Yes, with REQ, VAL, ERR, STATE, UI, PERF and SEC. The skill also asks the developer whether the project needs other prefixes; the user has used ones like `DEV-XX` for development standards.
- **Date:** 2026-12-19

### D-014 Spec location
- **Question:** Where should specs live?
- **Answer:** Default `docs/specs/<area>/<name>.md`, with the test plan next to it as `<name>.testplan.md`. The save directory must be changeable per project.
- **Date:** 2026-12-19

### D-015 Template structure
- **Question:** Does the user have a preferred spec structure, or should Claude propose one per type?
- **Answer:** No prior art (D-007), so Claude proposes one per type for review: a shared core (Purpose, Scope, Out of scope, Glossary, Requirements, Non-functional, Open questions, Accepted risks, Changelog) plus type sections.
- **Date:** 2026-12-19

### D-016 Extra ID prefixes are saved per project
- **Question:** Where do project-specific prefixes like `DEV` live?
- **Answer:** Claude offers to save them in the project's CLAUDE.md as `Trestle ID prefixes: DEV=development standard, ...`.
- **Changed 2026-12-19:** saved under `id_prefixes` in `.trestle.yml` instead (see D-018).
- **Date:** 2026-12-19 (follows from D-013 and D-018)

### D-017 IDs are never reused
- **Question:** What happens to an ID when its rule is removed?
- **Answer:** It is struck through and marked `Removed in vX.Y`, never renumbered or reused, so tests and code that cite it stay valid.
- **Date:** 2026-12-19 (follows from D-013)

### D-018 Where the spec directory setting lives
- **Question:** How is the save directory configured per project?
- **Answer:** One line in the project's CLAUDE.md: `Trestle spec directory: docs/specs`. On first use Claude asks and offers to add it. The developer changes it by editing the line or telling Claude. Phase 6 (`setup`) may revisit this.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19
- **Changed 2026-12-19:** Replaced by a single tool-neutral settings file, `.trestle.yml` at the project root (`spec_dir`, `id_prefixes`). The user did not want Trestle searching CLAUDE.md, AGENTS.md, GEMINI.md and so on. If the file is missing, Trestle asks the developer and creates it. Phase 6 (`setup`) can add more fields to it (test command, test folder).

### D-019 Spec lifecycle
- **Question:** Which statuses, and how is approval recorded?
- **Answer:** draft, approved, implemented, deprecated. Only the developer approves, in their own words in the session; Claude writes the status, version and date into the spec's frontmatter and changelog.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-020 Open questions and approval
- **Question:** Do unresolved open questions block approval?
- **Answer:** Yes, unless the developer explicitly accepts one as a risk; it then moves to an Accepted risks section with the reason and date.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-021 Changing an approved spec
- **Question:** How do changes to an approved spec work?
- **Answer:** The version is bumped (minor for added or clarified rules, major for changed or removed behavior), a changelog line lists every ID added, changed or removed, and the spec goes back to draft until re-approved. Later phases use that list to update tests.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-022 Cross-references
- **Question:** Should specs reference each other, and how?
- **Answer:** Yes. A `related` list in the frontmatter, and inline references by ID and file, like `UI-DS-004 (design-system/buttons.md)`.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-023 UI in specs
- **Question:** How should specs handle UI?
- **Answer:** Always a written description per state. Figma links or screenshots when available, saved in `<name>.assets/` next to the spec. Text sketches when layout matters and there is no design.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-024 Non-functional requirements
- **Question:** Always include performance, accessibility, security, translations, analytics?
- **Answer:** Thorough mode asks about each (plus offline and sync); quick mode only where clearly relevant. Areas that don't apply get one "not applicable, because ..." line so nothing is skipped silently.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-025 Reading the codebase
- **Question:** Should the spec writer read existing code?
- **Answer:** Yes, to reuse names, find conflicts and related specs. The spec still describes behavior, not implementation.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-026 Scope push-back
- **Question:** Should it suggest splitting big specs? What is too big?
- **Answer:** Yes, when a spec covers more than one user goal or passes about 40 rules. The developer decides.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-027 Spec format
- **Question:** Markdown only? Frontmatter? Tables or diagrams?
- **Answer:** Markdown with YAML frontmatter (title, type, area, area_code, status, version, owner, related, created, updated, approved), tables for states, transitions, validations and errors, and Mermaid for flows, state machines and entity diagrams. One file per spec, with an optional `.assets` folder.
- **Date:** 2026-12-19, confirmed by the user 2026-12-19

### D-028 Work with any coding agent
- **Question:** Should Trestle work only in Claude Code, or with other agents too?
- **Answer:** It should work with Codex, Gemini CLI and any other agent, not just Claude Code. Claude Code stays the first target.
- **Date:** 2026-12-19
- **Implication:** Skills follow the open Agent Skills format (agentskills.io) and use only its common frontmatter (`name`, `description`), no Claude-only fields like `argument-hint` and no `$ARGUMENTS`. Project settings live in one tool-neutral file, `.trestle.yml` (D-018). Knowledge lives in skills so the whole workflow can run inline in any agent; agent files (test writer, implementer) are thin per-tool wrappers. Packaging for each tool (Claude Code plugin, Codex plugin, Gemini CLI extension) is added in Phase 6, all listed from `remi-naz/plugin-basket`.

## Platform facts checked (2026-12-19, code.claude.com/docs)
- Only `name` is required in `plugin.json`. `version` pins users until bumped.
- Plugin names may not start with `claude-`, `anthropic-` or `cc-plugin-`. `trestle` is clear.
- Marketplace entry name must match the `plugin.json` name; a plugin at the repo root uses `"source": "./"`.
- Plugin agents support `name`, `description`, `model`, `effort`, `tools`, `disallowedTools`, `skills`, `isolation: worktree` and more; they ignore `hooks`, `mcpServers`, `permissionMode` and `initialPrompt`.
- `claude plugin validate .` checks the plugin; `--strict` turns warnings into errors.
- Skills (checked 2026-12-19): SKILL.md frontmatter supports `name`, `description` (description plus `when_to_use` is cut at 1,536 characters in the listing), `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `model`, `effort`, `context: fork` and more. Supporting files are linked with relative Markdown links. `$ARGUMENTS` holds the typed arguments. Keep SKILL.md under 500 lines. Plugin skills are invoked as `/trestle:<skill>`.
- Other agents (checked 2026-12-19, search results, not yet tested): Codex reads Agent Skills and has plugins with `.codex-plugin/plugin.json` and marketplaces at `.agents/plugins/marketplace.json` (OpenAI says it can also read `.claude-plugin/marketplace.json`). Gemini CLI reads Agent Skills from `.gemini/skills/`, `.agents/skills/` or extensions installed with `gemini extensions install <github-url>`. Cursor and Copilot also read SKILL.md.
