# Trestle

Spec-driven, test-first development for [Claude Code](https://code.claude.com).

Trestle helps you build software in a fixed order: write a detailed spec where every rule has a stable ID (like `REQ-AUTH-003`), design the tests from that spec, write tests that fail for the right reason, then implement until they pass without touching the tests. It works with any language or stack.

> **Status:** early development. Nothing is usable yet.

## Install

```
/plugin marketplace add remi-naz/trestle
/plugin install trestle@trestle
```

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
