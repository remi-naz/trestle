---
title: <Spec title> test plan
spec: <area>/<name>.md    # empty when there is no spec
spec_version: <version of the spec this plan was built from>
tech_specs:               # tech specs this plan uses, with versions; leave the field out when there are none
  - <area>/<name>.<platform>.tech.md 1.0
area: <kebab-case area, e.g. auth>
area_code: <ID area code, e.g. AUTH>
status: draft             # draft | approved | outdated
version: 0.1              # 1.0 on first approval
coverage_target: 80       # % of lines in new or changed code, from .trestle.yml
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
approved:                 # date of the last approval, empty while draft
---

<!--
Test plan template. Save next to the spec as <name>.testplan.md.
Remove all template comments from the finished plan.
-->

# <Spec title> test plan

## Summary
<!-- Two to four lines: what is tested, how many tests per level, anything the reader must know (draft spec, blocking problems). Rewrite it when the status changes, so it never contradicts the status line above. -->

| Level | must | should | could | Total |
|---|---|---|---|---|
| unit | | | | |
| integration | | | | |
| e2e | | | | |

Spec ID coverage: <covered> of <total> (<n> by hand). Line coverage target: <coverage_target>% of new or changed code.

## Spec problems
<!-- Contradictions, gaps, untestable wording, broken references. Write "None." if there are none. -->
- **Blocking.** <Problem>, IDs <...>. Blocks <T-...>.

## Open questions
<!-- Questions for the developer. The plan cannot be approved while this list has items. -->
- [ ] <Question>, raised <YYYY-MM-DD>. Suggested answer: <...>

## Project test setup
<!-- What you found: test levels and where they live, kinds of fakes in use, naming patterns. Or "No tests yet". -->

## Behaviors
<!-- Only when there is no spec: the behaviors the developer confirmed, with IDs. Delete this section when there is a spec. -->
- **REQ-<AREA>-001** <Confirmed behavior.>

## Tests
<!-- Group by the spec's sections. One entry per test. -->

### <Spec section, e.g. Validations>

#### T-<AREA>-001 <Plain-words title>
- **Covers:** <VAL-AREA-001, ...>
- **Level:** <unit | integration | e2e> · **Priority:** <must | should | could> <· optional>
- **Under test:** <only with a tech spec: the class, method or state it drives and reads> <· **Platform:** only with several>
- **Given** <setup>
- **When** <action>
- **Then** <observable result, exact values and messages from the spec>
- **Fakes:** <what is faked and how it behaves, or "none">
- **Data:** <inputs and boundary values>
- **Notes:** <why this level, anything tricky, "Passes before the feature is built" if it does>

## Checked by hand
| Spec ID | How to check | Why not automated |
|---|---|---|
| | | |

## Coverage
<!-- One row per spec ID, in spec order. Removed IDs are listed as removed. -->
| Spec ID | Tests |
|---|---|
| REQ-<AREA>-001 | T-<AREA>-001, T-<AREA>-004 |
| UI-<AREA>-003 | by hand |

## Accepted risks
- <Question>. Accepted <YYYY-MM-DD> because <reason>.

## Changelog
| Version | Date | Spec version | Change | Tests added / changed / removed |
|---|---|---|---|---|
| 0.1 | <YYYY-MM-DD> | <x.y> | First draft | |
