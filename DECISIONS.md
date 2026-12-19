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

## Platform facts checked (2026-12-19, code.claude.com/docs)
- Only `name` is required in `plugin.json`. `version` pins users until bumped.
- Plugin names may not start with `claude-`, `anthropic-` or `cc-plugin-`. `trestle` is clear.
- Marketplace entry name must match the `plugin.json` name; a plugin at the repo root uses `"source": "./"`.
- Plugin agents support `name`, `description`, `model`, `effort`, `tools`, `disallowedTools`, `skills`, `isolation: worktree` and more; they ignore `hooks`, `mcpServers`, `permissionMode` and `initialPrompt`.
- `claude plugin validate .` checks the plugin; `--strict` turns warnings into errors.
