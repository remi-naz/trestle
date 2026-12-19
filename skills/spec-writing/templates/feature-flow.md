<!--
Type: feature flow. A user-facing behavior with steps, states and errors
(login, checkout, upload, onboarding).

Questions to cover:
- Who starts the flow, from where, and what must already be true (signed in, data loaded, permission granted)?
- What is the happy path, step by step, and what does the user see at each step?
- What are all the states (idle, loading, success, empty, error, partially done)? What moves the flow between them?
- Which inputs exist? For each: required or not, format, length, allowed characters, defaults, when it is validated (on type, on blur, on submit), and the exact message on failure.
- What can go wrong at each step (network, server, permission, timeout, conflict, expired session)? What does the user see and what does the system do (retry, keep input, roll back)?
- What happens on interruption: back pressed, app backgrounded, screen rotated, process killed, second tap on submit?
- What does it read and write (local storage, server, cache), and when is data saved?
- How does the flow end (success screen, navigation, notification), and what changes afterwards?
- What copy is fixed (titles, buttons, messages)? Is it final or a placeholder?
-->

## Preconditions
- **REQ-<AREA>-0NN** <What must be true before the flow can start.>

## Flow
<!-- The happy path as numbered steps, then a Mermaid diagram including the main error branches. -->
1. <Step: what the user does, what the system does, what the user sees.>

```mermaid
flowchart TD
  A[Start] --> B[Step]
```

## States
<!-- Every state the flow can be in, and what the screen shows in each. -->
| ID | State | Shown to the user | Allowed actions |
|---|---|---|---|
| STATE-<AREA>-001 | Idle | | |

## Transitions
| ID | From | Event | Condition | To | Side effects |
|---|---|---|---|---|---|
| STATE-<AREA>-0NN | | | | | |

## Validations
| ID | Field | Rule | When checked | Message on failure |
|---|---|---|---|---|
| VAL-<AREA>-001 | | | | |

## Error cases
| ID | Cause | What the user sees | What the system does | Recovery |
|---|---|---|---|---|
| ERR-<AREA>-001 | | | | |

## UI
<!-- Describe each screen or part of a screen in words, per state. Link designs; add a text sketch if layout matters and there is no design. -->
- Design: <Figma link or <name>.assets/<file>>
- **UI-<AREA>-001** <Visible rule: what is shown, where, in which state.>

## Data
<!-- What the flow reads, writes and caches, and when. -->
- **REQ-<AREA>-0NN** <Data rule.>

## Copy
| Key | Text | Final? |
|---|---|---|
| | | |
