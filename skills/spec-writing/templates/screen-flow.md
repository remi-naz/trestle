<!--
Type: screen / navigation flow. Which screens exist and how the user moves
between them. Detailed behavior inside a screen belongs in a feature-flow spec;
reference it from here.

Questions to cover:
- Which screens are in this flow? What is each one for, in one sentence?
- What is the entry point (launch, tab, notification, deep link, another flow)? Which screen is the start destination?
- For every move between screens: what triggers it, what data is passed, and is it allowed only under a condition (signed in, data saved)?
- What does Back (system back, up arrow, swipe) do on each screen? What is on the back stack after each move? Is anything cleared (after sign-in, after finishing a flow)?
- Which deep links or external entry points exist, with what URL pattern and parameters? What happens if the parameters are invalid or the user is not allowed to see the target?
- What happens on rotation, process death and restore: which screen and which input come back?
- Are there dialogs, bottom sheets or nested graphs? How are results returned to the previous screen?
- Are there multiple back stacks (bottom tabs)? What does re-selecting the current tab do?
- Adaptive layouts: does the flow change on tablets, foldables or large screens (two panes, list-detail)?
-->

## Screens
| ID | Screen | Purpose | Spec for its behavior |
|---|---|---|---|
| UI-<AREA>-001 | | | <area>/<name>.md |

## Navigation map
```mermaid
flowchart LR
  Start[Start screen] --> Next[Next screen]
```

## Entry points
| ID | Entry | Target screen | Condition | If the condition fails |
|---|---|---|---|---|
| REQ-<AREA>-001 | App launch | | | |

## Transitions
| ID | From | Trigger | Condition | To | Data passed | Back stack after |
|---|---|---|---|---|---|---|
| STATE-<AREA>-001 | | | | | | |

## Back behavior
| ID | Screen | Back action result |
|---|---|---|
| STATE-<AREA>-0NN | | |

## Deep links
| ID | Pattern | Parameters and validation | Target | Invalid or unauthorized |
|---|---|---|---|---|
| REQ-<AREA>-0NN | | | | |

## Results between screens
- **REQ-<AREA>-0NN** <Which screen returns what result to which, and what happens if none is returned.>

## Restore and interruption
- **STATE-<AREA>-0NN** <What comes back after rotation, process death or returning from background.>

## Adaptive layouts
- **UI-<AREA>-0NN** <How the flow changes on large screens, or "not applicable, because ...".>
