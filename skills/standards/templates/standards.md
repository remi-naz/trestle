# <Project> <title>

<One or two sentences: what this doc covers, and where the other standards docs are.>

## How to read the rules

- Each rule starts on its own line with a bold ID, for example **<PREFIX>-12**. An ID is the doc's prefix, a hyphen and a number padded to at least two digits (`<PREFIX>-05`, `<PREFIX>-100`).
- "Must" and "never" are hard rules, and so is a rule written as a plain instruction or fact. "Prefer" means follow it unless there is a clear reason, and state the reason in the change.
- <sequential> A new rule takes the next free number (the highest `<PREFIX>-` ID plus one), even if it sits in an earlier section.
- <blocks> IDs are grouped in blocks by section, as in the table below, so a new rule goes in its section with the next free number of that block.
- IDs are never renumbered or reused. A rule that no longer applies is marked *(retired)* and kept; a rule moved to another doc is marked *(moved)* with its new ID.
- Rules cite each other by ID where they overlap. <Other prefixes and the docs they live in.>
- An exception to a rule needs the developer's approval and is recorded with the rule ID.

<blocks only:>
| Block | Section |
|---|---|
| `<PREFIX>-0x` | <Section> |
| `<PREFIX>-1x` | <Section> |

## 1. <Section>

<Optional: a few lines on how the project does this today, so the rules make sense.>

**<PREFIX>-01** <Must / Never / Prefer ...: one checkable requirement. A short why, or a link to the decision record, if it isn't obvious.>

**<PREFIX>-02** <...>

## 2. <Section>

**<PREFIX>-03** <...>
