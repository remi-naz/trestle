---
title: Sign in with email test plan
spec: auth/login.md
spec_version: 1.0
tech_specs:
  - auth/login.android.tech.md 1.0
area: auth
area_code: AUTH
status: approved
version: 1.0
coverage_target: 80
created: 2026-12-19
updated: 2026-12-19
approved: 2026-12-19
---

# Sign in with email test plan

## Summary

Checks, state changes and error handling are unit tests on the sign-in logic with a fake server and fake secure storage. One integration test proves the real screen wires them together, and one end-to-end test covers the happy path.

| Level | must | should | could | Total |
|---|---|---|---|---|
| unit | 10 | 1 | 0 | 11 |
| integration | 1 | 0 | 0 | 1 |
| e2e | 1 | 0 | 0 | 1 |

Spec ID coverage: 19 of 19 (1 by hand). Line coverage target: 80% of new or changed code.

## Spec problems

None.

## Open questions

None.

## Project test setup

Example project: unit tests next to the code under `src/test`, a fake for each outside dependency, test names in backticks.

## Tests

### Validations

#### T-AUTH-001 Empty email shows the required message
- **Covers:** VAL-AUTH-001, UI-AUTH-001
- **Level:** unit · **Priority:** must
- **Under test:** `SignInViewModel.onSignInTapped()`, `state.emailError`
- **Given** the email is empty and the password is `correct-horse`
- **When** Sign in is tapped
- **Then** the email error is "Enter your email address", the password has no error, and no request is sent
- **Fakes:** server (records calls)
- **Data:** email `""`, also `"   "` (only spaces, empty after REQ-AUTH-002)
- **Notes:** unit, because the check is pure logic

#### T-AUTH-002 Malformed email shows the format message
- **Covers:** VAL-AUTH-002, REQ-AUTH-002
- **Level:** unit · **Priority:** must
- **Under test:** `SignInViewModel.onSignInTapped()`, `state.emailError`
- **Given** a password of 8 characters
- **When** Sign in is tapped with each email below
- **Then** `a@b`, `@b.com` and `ab.com` show "Enter a valid email address"; `  a@b.com  ` shows no error and is sent as `a@b.com`
- **Fakes:** server (records calls)
- **Data:** `a@b`, `@b.com`, `ab.com`, `  a@b.com  `

#### T-AUTH-003 Password length boundary
- **Covers:** VAL-AUTH-003
- **Level:** unit · **Priority:** must
- **Under test:** `SignInViewModel.onSignInTapped()`, `state.passwordError`
- **Given** a valid email
- **When** Sign in is tapped with a 7-character and then an 8-character password
- **Then** 7 characters shows "Password must be at least 8 characters"; 8 characters shows no error
- **Fakes:** server (answers 200)
- **Data:** `abcdefg`, `abcdefgh`

### Flow and states

#### T-AUTH-004 Success saves the token and opens Home
- **Covers:** REQ-AUTH-001, STATE-AUTH-005
- **Level:** unit · **Priority:** must
- **Under test:** `SignInViewModel.onSignInTapped()`, `events`, with the real `DefaultSessionRepository`
- **Given** valid fields and a server that answers 200 with token `tok-123`
- **When** Sign in is tapped
- **Then** secure storage holds `tok-123` and the navigation event is "open Home"
- **Fakes:** server, secure storage (in memory)

#### T-AUTH-005 Sending disables the form and shows progress
- **Covers:** STATE-AUTH-002, STATE-AUTH-004
- **Level:** unit · **Priority:** must
- **Under test:** `SignInViewModel.onSignInTapped()`, `state.isSending`
- **Given** valid fields and a server that has not answered yet
- **When** Sign in is tapped
- **Then** the state is Sending: fields disabled, progress shown, one request sent
- **Fakes:** server (holds the answer until released)

#### T-AUTH-006 A second tap while sending sends nothing
- **Covers:** REQ-AUTH-003
- **Level:** unit · **Priority:** must
- **Under test:** `SignInViewModel.onSignInTapped()`
- **Given** a request in progress
- **When** Sign in is tapped again
- **Then** the server has received exactly one request
- **Fakes:** server (holds the answer, counts calls)

#### T-AUTH-007 Saved token skips the sign-in screen
- **Covers:** REQ-AUTH-004
- **Level:** unit · **Priority:** must
- **Under test:** `AppStart.firstScreen()`
- **Given** secure storage already holds a token
- **When** the app decides its first screen
- **Then** it is Home, not sign-in
- **Fakes:** secure storage

### Errors

#### T-AUTH-008 Wrong email or password
- **Covers:** ERR-AUTH-001, STATE-AUTH-003, STATE-AUTH-006, SEC-AUTH-001
- **Level:** unit · **Priority:** must
- **Under test:** `SignInViewModel.onSignInTapped()`, `state`, with the real `DefaultSessionRepository`
- **Given** valid fields
- **When** the server answers 401, once for an unknown email and once for a wrong password
- **Then** both show "Email or password is incorrect", the email keeps its value, the password field is empty, and nothing is saved
- **Fakes:** server (answers 401), secure storage

#### T-AUTH-009 No network or timeout
- **Covers:** ERR-AUTH-002, STATE-AUTH-001, STATE-AUTH-006
- **Level:** unit · **Priority:** must
- **Under test:** `SignInViewModel.onSignInTapped()`, `state`, with the real `DefaultSessionRepository`
- **Given** valid fields
- **When** the server fails with no network, and then does not answer within 15 seconds
- **Then** both show "Can't reach the server. Check your connection and try again.", the form is back to editable, and nothing is saved
- **Fakes:** server (fails, or never answers), clock (advanced 15 seconds)
- **Data:** 14.9 s (still Sending) and 15 s (Failed)

#### T-AUTH-010 The password is never saved or logged
- **Covers:** REQ-AUTH-005
- **Level:** unit · **Priority:** must
- **Under test:** `SignInViewModel.onSignInTapped()`, with the real `DefaultSessionRepository`
- **Given** a full sign-in, once succeeding and once failing
- **When** it finishes
- **Then** neither secure storage nor the captured log output contains the password text
- **Fakes:** server, secure storage, logger (captures lines)
- **Notes:** Passes before the feature is built, because nothing is saved or logged yet

#### T-AUTH-011 Only the failing field shows an error
- **Covers:** UI-AUTH-001
- **Level:** unit · **Priority:** should
- **Under test:** `SignInViewModel.onSignInTapped()`, `state`
- **Given** a valid email and a 3-character password
- **When** Sign in is tapped
- **Then** only the password shows an error

### Screen

#### T-AUTH-012 The screen shows the logic's state
- **Covers:** STATE-AUTH-001, STATE-AUTH-002, STATE-AUTH-003, UI-AUTH-001
- **Level:** integration · **Priority:** must
- **Under test:** `SignInScreen`
- **Given** the real sign-in screen with a fake server
- **When** the person signs in with a wrong password, then with the right one
- **Then** the error text appears under the form, then the progress indicator, then Home
- **Fakes:** server
- **Notes:** integration, because only the real screen proves the wiring; the rules themselves are covered by unit tests

#### T-AUTH-013 Sign in end to end
- **Covers:** REQ-AUTH-001
- **Level:** e2e · **Priority:** must
- **Given** the app on a device against a test server with a known account
- **When** the person signs in
- **Then** Home opens, and after restarting the app it opens on Home again
- **Notes:** the one happy path worth the cost of a device run

## Checked by hand

| Spec ID | How to check | Why not automated |
|---|---|---|
| UI-AUTH-002 | Turn on the screen reader and move through the screen: each field and the button read their label | Screen reader output isn't reliably testable here |

## Coverage

| Spec ID | Tests |
|---|---|
| REQ-AUTH-001 | T-AUTH-004, T-AUTH-013 |
| REQ-AUTH-002 | T-AUTH-002 |
| REQ-AUTH-003 | T-AUTH-006 |
| REQ-AUTH-004 | T-AUTH-007 |
| STATE-AUTH-001 | T-AUTH-009, T-AUTH-012 |
| STATE-AUTH-002 | T-AUTH-005, T-AUTH-012 |
| STATE-AUTH-003 | T-AUTH-008, T-AUTH-012 |
| STATE-AUTH-004 | T-AUTH-005 |
| STATE-AUTH-005 | T-AUTH-004 |
| STATE-AUTH-006 | T-AUTH-008, T-AUTH-009 |
| VAL-AUTH-001 | T-AUTH-001 |
| VAL-AUTH-002 | T-AUTH-002 |
| VAL-AUTH-003 | T-AUTH-003 |
| ERR-AUTH-001 | T-AUTH-008 |
| ERR-AUTH-002 | T-AUTH-009 |
| UI-AUTH-001 | T-AUTH-001, T-AUTH-011, T-AUTH-012 |
| REQ-AUTH-005 | T-AUTH-010 |
| UI-AUTH-002 | by hand |
| SEC-AUTH-001 | T-AUTH-008 |

## Accepted risks

None.

## Changelog

| Version | Date | Spec version | Change | Tests added / changed / removed |
|---|---|---|---|---|
| 0.1 | 2026-12-19 | 1.0 | First draft | T-AUTH-001 to T-AUTH-013 added |
| 1.0 | 2026-12-19 | 1.0 | Approved | |
