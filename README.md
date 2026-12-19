# Trestle

Spec-driven, test-first development for [Claude Code](https://code.claude.com).

Trestle helps you build software in a fixed order: write a detailed spec where every rule has a stable ID (like `REQ-AUTH-003`), design the tests from that spec, write tests that fail for the right reason, then implement until they pass without touching the tests. It works with any language or stack. The skills use the open [Agent Skills](https://agentskills.io) format, so they are meant to work in other coding agents too (Codex, Gemini CLI, Cursor and more); Claude Code is supported first.

> **Status:** early development. The spec writer is ready to try; the rest is not built yet.

## Install

```
/plugin marketplace add remi-naz/plugin-basket
/plugin install trestle@plugin-basket
```

## Writing a spec

```
/trestle:spec-writing
/trestle:spec-writing quick
/trestle:spec-writing docs/specs/auth/login.md
```

Start by describing what you want to spec. Claude then interviews you, writing the spec as it goes. Thorough mode is the default; add `quick` for a lighter first pass. Specs are saved to `docs/specs/<area>/<name>.md` by default. On first use Trestle asks where to save them and creates a small `.trestle.yml` settings file at your project root, which you can edit any time:

```yaml
spec_dir: docs/specs
id_prefixes:
  DEV: development standard
```

Templates: feature flow, screen/navigation flow, API endpoint, data model, design system. Every rule gets an ID like `REQ-AUTH-003` (prefixes REQ, VAL, ERR, STATE, UI, PERF, SEC, plus any your project adds).

## Planned components

| Component | Kind | What it does |
|---|---|---|
| `spec-writing` | Skill | Works with you to write a spec with stable IDs and testable language |
| `test-design` | Skill + agent | Turns a spec into a test plan mapped to spec IDs |
| `test-writer` | Agent | Writes the tests and proves they fail for the right reason |
| `implementer` | Agent | Implements the feature until the tests pass, never editing tests |
| `build-feature` | Skill | Runs the whole chain in your session |
| `spec-verifier` | Agent (optional) | Checks every spec ID is covered by a test |

## License

MIT. See [LICENSE](LICENSE).
