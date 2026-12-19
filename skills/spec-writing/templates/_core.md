---
title: <Human-readable name, e.g. Sign in with email>
type: <feature-flow | screen-flow | api-endpoint | data-model | design-system | other>
area: <kebab-case area, e.g. auth>
area_code: <ID area code, e.g. AUTH>
status: draft            # draft | approved | implemented | deprecated
version: 0.1             # 1.0 on first approval
owner: <who owns this spec>
related:                 # other specs this one depends on or affects
  - <area>/<name>.md
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
approved:                # date of the last approval, empty while draft
---

<!--
Shared core: every spec has these sections. Build a spec by copying this file
and replacing the "Type-specific sections" marker with the sections of the
chosen type template. Remove all template comments from the finished spec.
Every rule line starts with its ID in bold, then the rule.
-->

# <Title>

## Purpose
<!-- Why this exists: the user or business goal, in two to four sentences. -->

## Scope
<!-- What this spec covers, as a bullet list. -->

## Out of scope
<!-- What it deliberately does not cover, and where that lives if specified elsewhere. -->

## Glossary
<!-- Every term that could be read two ways. Use these exact words in the rules. -->
| Term | Meaning |
|---|---|
| | |

## Requirements
<!-- Functional rules (REQ). Group under sub-headings if there are many. -->
- **REQ-<AREA>-001** <Who/what> <does what> <when> <with what observable result>.

<!-- TYPE-SPECIFIC SECTIONS: insert the sections of the chosen type template here. -->

## Non-functional
<!-- One sub-heading per area. Each area either has rules or one "not applicable, because ..." line. -->
### Performance
### Accessibility
### Security and privacy
### Translations and locales
### Analytics and logging
### Offline and sync

## Open questions
<!-- Anything not yet decided. The spec cannot be approved while this list has items. -->
- [ ] <Question>, raised <YYYY-MM-DD>. Suggested answer: <...>

## Accepted risks
<!-- Open questions the developer explicitly accepted, with reason and date. -->
- <Question>. Accepted <YYYY-MM-DD> because <reason>.

## Changelog
| Version | Date | Change | IDs added / changed / removed |
|---|---|---|---|
| 0.1 | <YYYY-MM-DD> | First draft | |
