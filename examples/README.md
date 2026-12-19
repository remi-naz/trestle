# Examples

A small, finished example of the two documents Trestle writes, for reference. No Trestle skill reads this folder.

- [`auth/login.md`](auth/login.md): an approved feature-flow spec, "Sign in with email". Every rule has a stable ID like `VAL-AUTH-002`.
- [`auth/login.testplan.md`](auth/login.testplan.md): its approved test plan. Every test has an ID like `T-AUTH-003`, the spec IDs it covers, a level and Given/When/Then, and the coverage table maps all 19 spec IDs to tests or to a check by hand.

In a real project these live in your spec folder (`docs/specs` by default), as `docs/specs/auth/login.md` and `docs/specs/auth/login.testplan.md`.
