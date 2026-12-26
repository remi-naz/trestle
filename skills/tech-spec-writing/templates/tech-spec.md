---
title: <Spec title> on <Platform>
type: tech-spec
platform: <platform, e.g. android>
spec: <area>/<name>.md
spec_version: <version of the spec this was written for>
area: <kebab-case area, e.g. auth>
area_code: <ID area code, e.g. AUTH>
status: draft            # draft | approved | outdated
version: 0.1             # 1.0 on first approval
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
approved:                # date of the last approval, empty while draft
---

<!--
Technical spec template. Save next to the spec as <name>.<platform>.tech.md.
Structure only: behavior stays in the spec and is referred to by ID.
Keep the sections that apply, rename them to the project's own words, and
delete the rest (Storage always stays). Remove all template comments.
-->

# <Spec title> on <Platform>

## Overview
<!-- Three to six lines: the main parts, how data flows between them, and which existing feature's pattern this follows. A small Mermaid diagram if it helps. -->

## Files
<!-- Every new file and every existing file that changes. -->
| Path | New or changed | Holds |
|---|---|---|
| | | TECH-<AREA>-001 |

## State holders
<!-- ViewModel, presenter, store, controller: whatever holds state and takes actions. One sub-heading each. -->
### TECH-<AREA>-001 `<Name>`
<What it is responsible for, in one sentence. What it is constructed with.>

**State** `<StateType>`

| Field | Type | Initial value | Spec IDs |
|---|---|---|---|
| | | | |

**Actions** (no return value; the effect shows in state, an event or a dependency)

<!-- "Called when" names the trigger only ("Sign in is tapped"). What the action does is behavior: the spec IDs say it. -->
| Signature | Called when | Spec IDs |
|---|---|---|
| | | |

**One-off events**

| Event | Carries | Spec IDs |
|---|---|---|
| | | |

## Screens
<!-- Every screen, dialog or sheet this feature adds or changes, one sub-heading each. Delete if there are none on this platform. -->
### TECH-<AREA>-0NN `<ScreenName>`
<Its signature, and which state holder it draws.>

**Components**

<!-- One row per component that shows or takes something the spec asks for; no plain layout.
Source: Platform (which toolkit) | Shared, as is | Shared, changed (TECH ID) | Shared, new (TECH ID) | Custom (TECH ID) | Library (which), or the project's own word, explained under the table. -->
| Component | Source | Used for | Spec IDs |
|---|---|---|---|
| | | | |

<!-- One line per custom component in the table: -->
- **TECH-<AREA>-0NN** `<CustomComponent>`: <signature, and what it wraps, if anything>

## Shared components
<!-- Components of the project's shared set that this feature adds or changes. Ones used as is appear only in the Components tables. "None added or changed." if so. -->
- **TECH-<AREA>-0NN** `<Name>` (<new or changed>): <signature or changed parameters>. Other screens that use it: <what changes for them, or "none">.

## Interfaces and services
<!-- Repositories, data sources, clients, services, handlers. Signatures in the project's language, with how failure is returned. -->
### TECH-<AREA>-0NN `<Name>`
```
<signatures only>
```
<Who implements it, who calls it, and what tests replace with a fake.>

## Types
<!-- Data types, enums and error types shared between the parts above. -->
- **TECH-<AREA>-0NN** `<Name>`: <fields or values, with types>

## Storage
<!-- How data is kept on this platform. Field rules live in the spec. If nothing is stored: "Nothing stored on this platform." -->
### TECH-<AREA>-0NN Table `<name>`
| Column | Type | Null | Key, index or constraint | Holds (spec ID) |
|---|---|---|---|---|
| | | | | |

### TECH-<AREA>-0NN `<DAO or query interface>`
```
<signatures only>
```

### Migrations
| ID | From → to version | Change | Existing rows (spec ID) |
|---|---|---|---|
| TECH-<AREA>-0NN | | | |

### Preferences, files and cache
| ID | Where | Key | Type | Kept until |
|---|---|---|---|---|
| TECH-<AREA>-0NN | | | | |

## Navigation
- **TECH-<AREA>-0NN** <Route or destination, its arguments and types, who navigates to it.>

## Wiring
- **TECH-<AREA>-0NN** <What is provided where, with which scope or lifetime. Include clocks, dispatchers and random sources tests must control.>

## New dependencies
<!-- Library, version and why, or "None." Approving this file approves these. -->

## Changes to existing code
<!-- What changes outside this feature and why, or "None." -->

## Where each rule lives
<!-- Every spec ID, in spec order. "Handled by <platform or existing code>" where this platform does nothing. -->
| Spec ID | Carried out by |
|---|---|
| REQ-<AREA>-001 | TECH-<AREA>-001 |

## Exceptions to standards
<!-- Hard rules the developer agreed to break here, or "None." -->
| Rule | Where | Why | Approved |
|---|---|---|---|

## Open questions
<!-- Including gaps found in the spec. It cannot be approved while this list has items. -->
- [ ] <Question>, raised <YYYY-MM-DD>. Suggested answer: <...>

## Changelog
| Version | Date | Spec version | Change | IDs added / changed / removed |
|---|---|---|---|---|
| 0.1 | <YYYY-MM-DD> | <x.y> | First draft | |
