<!--
Type: design system. Tokens, components and their contracts, and theming.
One spec can cover the token set, or one component family; split large
systems into a token spec plus component specs that reference it.

Questions to cover:
- Where is the source of truth (Figma library, existing code, both)? Which one wins on conflict?
- Token groups: color, typography, spacing, size, shape (corner radius), elevation, motion, opacity. Naming scheme (e.g. color.surface.primary)?
- Tokens have layers? Raw values (blue-500) vs semantic roles (color.action.primary)? Which ones may components use directly?
- Theming: which themes (light, dark, high contrast, brand variants, dynamic color)? How does a token resolve per theme, and in which order do overrides apply?
- For each component: purpose, anatomy (parts), variants, sizes, states (default, pressed, focused, disabled, loading, error), inputs it takes, events it emits, and content rules (max lines, truncation, icon placement).
- Accessibility per component: minimum touch target, contrast pairs that must pass, screen reader label and role, focus behavior, text scaling up to which size.
- Layout rules: grid, breakpoints, density, right-to-left mirroring.
- What must never be done (hard-coded colors, custom spacing values)? How is misuse caught?
- How are tokens and components versioned and deprecated?
-->

## Source of truth
- **REQ-<AREA>-001** <Where tokens and components are defined, and which source wins on conflict.>
- Design library: <Figma link>

## Tokens
<!-- One table per token group. Semantic tokens reference raw tokens. -->
### Color
| ID | Token | Light | Dark | Use for |
|---|---|---|---|---|
| UI-<AREA>-001 | color.<role> | | | |

### Typography
| ID | Token | Font | Size | Line height | Weight | Use for |
|---|---|---|---|---|---|---|
| UI-<AREA>-0NN | | | | | | |

### Spacing, size and shape
| ID | Token | Value | Use for |
|---|---|---|---|
| UI-<AREA>-0NN | | | |

### Elevation and motion
| ID | Token | Value | Use for |
|---|---|---|---|
| UI-<AREA>-0NN | | | |

## Theming
- **REQ-<AREA>-0NN** <Which themes exist, how they are chosen, and the token resolution and override order.>

## Components
### <Component name>
<!-- One section per component. -->
- Purpose: <one sentence>
- Anatomy: <parts>
- Design: <Figma link>

| ID | Variant / size / state | Visual rule | Behavior |
|---|---|---|---|
| UI-<AREA>-0NN | | | |

- Inputs: <name, type, required, default>
- Events: <name, when emitted>
- **UI-<AREA>-0NN** <Content rule: max lines, truncation, icon placement.>
- **REQ-<AREA>-0NN** <Accessibility rule: touch target, role, label, focus, text scaling.>

## Layout
- **UI-<AREA>-0NN** <Grid, breakpoints, density, right-to-left mirroring.>

## Usage rules
- **REQ-<AREA>-0NN** <What must never be done, and how misuse is caught.>

## Versioning and deprecation
- **REQ-<AREA>-0NN** <How tokens and components change, and how deprecated ones are phased out.>
