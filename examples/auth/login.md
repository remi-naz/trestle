---
title: Sign in with email
type: feature-flow
area: auth
area_code: AUTH
status: approved
version: 1.0
owner: Ridill
related: []
created: 2026-12-19
updated: 2026-12-19
approved: 2026-12-19
---

# Sign in with email

## Purpose

People who already have an account sign in with their email address and password so they can reach their own data. Sign-in must tell them clearly what went wrong, without revealing whether an email address has an account.

## Scope

- The sign-in screen: email field, password field and the Sign in button.
- Checking the fields before sending them.
- Sending the sign-in request and handling every answer.
- Keeping the session after a successful sign-in.

## Out of scope

- Creating an account and resetting a password (separate specs).
- Signing in with Google, Apple or another provider.
- Signing out.

## Glossary

| Term | Meaning |
|---|---|
| Session token | The token the server returns on success, used for every later request. |
| Sign-in request | One `POST /v1/sessions` call with the email and password. |

## Requirements

- **REQ-AUTH-001** When the sign-in request succeeds, the app saves the session token in secure storage and opens the Home screen.
- **REQ-AUTH-002** The email address is trimmed of spaces at both ends before it is checked and sent.
- **REQ-AUTH-003** While a sign-in request is in progress, a second tap on Sign in sends nothing.

## Preconditions

- **REQ-AUTH-004** The sign-in screen is shown only when no session token is saved; with a saved token the app opens the Home screen directly.

## Flow

1. The person enters their email address and password.
2. They tap Sign in. The fields are checked (VAL-AUTH-001 to VAL-AUTH-003).
3. If the fields are valid, the app sends the sign-in request and shows a progress indicator.
4. On success, the app saves the token and opens Home.

```mermaid
flowchart TD
  A[Sign-in screen] --> B{Fields valid?}
  B -- no --> A
  B -- yes --> C[Sending]
  C -- 200 --> D[Home]
  C -- 401 --> E[Wrong email or password]
  C -- no network / timeout --> F[Network error]
  E --> A
  F --> A
```

## States

| ID | State | Shown to the user | Allowed actions |
|---|---|---|---|
| STATE-AUTH-001 | Idle | Empty or filled fields, Sign in enabled | Edit fields, tap Sign in |
| STATE-AUTH-002 | Sending | Fields disabled, progress indicator on the button | None |
| STATE-AUTH-003 | Failed | Fields keep their values, error message under the form | Edit fields, tap Sign in |

## Transitions

| ID | From | Event | Condition | To | Side effects |
|---|---|---|---|---|---|
| STATE-AUTH-004 | Idle or Failed | Tap Sign in | Fields valid | Sending | Sign-in request sent |
| STATE-AUTH-005 | Sending | Answer 200 | | (leaves screen) | REQ-AUTH-001 |
| STATE-AUTH-006 | Sending | Answer 401, no network or timeout | | Failed | Password field cleared |

## Validations

| ID | Field | Rule | When checked | Message on failure |
|---|---|---|---|---|
| VAL-AUTH-001 | Email | Required | On tap of Sign in | "Enter your email address" |
| VAL-AUTH-002 | Email | Has one `@` with text before and a dot in the text after it | On tap of Sign in | "Enter a valid email address" |
| VAL-AUTH-003 | Password | At least 8 characters | On tap of Sign in | "Password must be at least 8 characters" |

## Error cases

| ID | Cause | What the user sees | What the system does | Recovery |
|---|---|---|---|---|
| ERR-AUTH-001 | Server answers 401 | "Email or password is incorrect" | Nothing saved | Edit and try again |
| ERR-AUTH-002 | No network, or no answer within 15 seconds | "Can't reach the server. Check your connection and try again." | Nothing saved | Tap Sign in again |

## UI

- Design: none; text description only.
- **UI-AUTH-001** A field that fails a check shows its message directly under it; other fields show none.

## Data

- **REQ-AUTH-005** The password is never saved on the device or written to logs.

## Non-functional

### Performance
Not applicable, because the only wait is the network request, covered by ERR-AUTH-002.

### Accessibility
- **UI-AUTH-002** Every field and the button have a label that a screen reader reads.

### Security and privacy
- **SEC-AUTH-001** The same message (ERR-AUTH-001) is shown whether the email has no account or the password is wrong.

### Translations and locales
Not applicable, because the app is English-only for now.

### Analytics and logging
Not applicable, because sign-in sends no analytics events.

### Offline and sync
Covered by ERR-AUTH-002; nothing is queued for later.

## Open questions

None.

## Accepted risks

None.

## Changelog

| Version | Date | Change | IDs added / changed / removed |
|---|---|---|---|
| 0.1 | 2026-12-19 | First draft | All added |
| 1.0 | 2026-12-19 | Approved | |
