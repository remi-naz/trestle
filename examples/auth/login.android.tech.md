---
title: Sign in with email on Android
type: tech-spec
platform: android
spec: auth/login.md
spec_version: 1.0
area: auth
area_code: AUTH
status: approved
version: 1.0
created: 2026-12-25
updated: 2026-12-25
approved: 2026-12-25
---

# Sign in with email on Android

## Overview

`SignInScreen` draws the state of `SignInViewModel` and calls its actions. The ViewModel checks the fields and calls `SessionRepository`, which talks to the server and keeps the token. Navigation is a one-off event, handled by the screen. This follows the example project's pattern: one state object per screen, one repository interface per kind of data.

## Files

| Path | New or changed | Holds |
|---|---|---|
| `app/src/main/java/com/example/auth/SignInViewModel.kt` | New | TECH-AUTH-001, TECH-AUTH-002 |
| `app/src/main/java/com/example/auth/SignInScreen.kt` | New | TECH-AUTH-003, TECH-AUTH-011 |
| `app/src/main/java/com/example/ui/AppTextField.kt` | Changed | TECH-AUTH-012 |
| `app/src/main/java/com/example/auth/SessionRepository.kt` | New | TECH-AUTH-004, TECH-AUTH-005 |
| `app/src/main/java/com/example/auth/TokenStore.kt` | New | TECH-AUTH-006, TECH-AUTH-007 |
| `app/src/main/java/com/example/auth/AuthModule.kt` | New | TECH-AUTH-010 |
| `app/src/main/java/com/example/AppStart.kt` | New | TECH-AUTH-008 |
| `app/src/main/java/com/example/AppNavigation.kt` | Changed | TECH-AUTH-009 |

## State holders

### TECH-AUTH-001 `SignInViewModel`

Holds the form, checks it and sends the sign-in request. Constructed with a `SessionRepository`.

**State** `SignInUiState`, exposed as `val state: StateFlow<SignInUiState>`

| Field | Type | Initial value | Spec IDs |
|---|---|---|---|
| `email` | `String` | `""` | STATE-AUTH-001 |
| `password` | `String` | `""` | STATE-AUTH-001, STATE-AUTH-006 |
| `emailError` | `EmailError?` | `null` | VAL-AUTH-001, VAL-AUTH-002, UI-AUTH-001 |
| `passwordError` | `PasswordError?` | `null` | VAL-AUTH-003, UI-AUTH-001 |
| `isSending` | `Boolean` | `false` | STATE-AUTH-002 |
| `failure` | `SignInFailure?` | `null` | STATE-AUTH-003, ERR-AUTH-001, ERR-AUTH-002 |

**Actions** (no return value; the effect shows in state, an event or a dependency)

| Signature | Called when | Spec IDs |
|---|---|---|
| `fun onEmailChanged(value: String)` | The email field changes | STATE-AUTH-001 |
| `fun onPasswordChanged(value: String)` | The password field changes | STATE-AUTH-001 |
| `fun onSignInTapped()` | Sign in is tapped | REQ-AUTH-002, REQ-AUTH-003, STATE-AUTH-004 |

**One-off events** `SignInEvent`, exposed as `val events: Flow<SignInEvent>`

| Event | Carries | Spec IDs |
|---|---|---|
| `OpenHome` | Nothing | REQ-AUTH-001, STATE-AUTH-005 |

## Screens

### TECH-AUTH-003 `SignInScreen`

`@Composable fun SignInScreen(viewModel: SignInViewModel, onOpenHome: () -> Unit)`. Turns error types into the spec's messages from string resources, and sets the labels for UI-AUTH-002.

**Components**

| Component | Source | Used for | Spec IDs |
|---|---|---|---|
| `AppTextField` | Shared, changed (TECH-AUTH-012) | Email and password fields, each with its error | STATE-AUTH-001, UI-AUTH-001, UI-AUTH-002 |
| `SignInButton` | Custom (TECH-AUTH-011) | Sign in, with the progress indicator | STATE-AUTH-002, UI-AUTH-002 |
| `Text` | Platform (Material 3) | The message under the form | STATE-AUTH-003, ERR-AUTH-001, ERR-AUTH-002 |

- **TECH-AUTH-011** `SignInButton(isSending: Boolean, onClick: () -> Unit)`: wraps Material 3's `Button` and `CircularProgressIndicator`.

## Shared components

- **TECH-AUTH-012** `AppTextField` (changed): gets `errorText: String? = null`, drawn under the field. Other screens that use it: none change, because the parameter is optional.

## Interfaces and services

### TECH-AUTH-004 `SessionRepository`

```kotlin
interface SessionRepository {
    suspend fun signIn(email: String, password: String): SignInResult
    suspend fun hasSession(): Boolean
}
```

`DefaultSessionRepository(api: SessionApi, tokens: TokenStore)` implements it, applies the time limit of ERR-AUTH-002 and saves the token.

### TECH-AUTH-005 `SessionApi`

```kotlin
interface SessionApi {
    suspend fun createSession(email: String, password: String): SessionResponse
}
```

The server call. Tests replace it with a fake; it throws `IOException` without a network and `HttpException` for an error status.

### TECH-AUTH-006 `TokenStore`

```kotlin
interface TokenStore {
    suspend fun read(): String?
    suspend fun save(token: String)
}
```

`EncryptedTokenStore` implements it. Tests replace it with an in-memory fake.

### TECH-AUTH-008 `AppStart`

`class AppStart(sessions: SessionRepository)` with `suspend fun firstScreen(): FirstScreen`, called once at launch.

## Types

- **TECH-AUTH-002** `EmailError`: `Required`, `Malformed`. `PasswordError`: `TooShort`. `SignInFailure`: `WrongCredentials`, `Unreachable`. `SignInResult`: `Success`, `Failed(reason: SignInFailure)`. `FirstScreen`: `Home`, `SignIn`.

## Storage

No database tables.

### Preferences, files and cache

| ID | Where | Key | Type | Kept until |
|---|---|---|---|---|
| TECH-AUTH-007 | Encrypted preferences file `session` | `token` | `String` | Sign-out (separate spec) |

## Navigation

- **TECH-AUTH-009** Route `sign-in`, no arguments. `AppNavigation` starts at the screen `AppStart` returns, and removes `sign-in` from the back stack when it opens Home.

## Wiring

- **TECH-AUTH-010** `AuthModule` provides `SessionApi`, `TokenStore` and `SessionRepository` as singletons, and `SignInViewModel` per screen. Tests control time through the coroutine test dispatcher, so nothing reads the clock directly.

## New dependencies

None.

## Changes to existing code

- `AppTextField` gets an optional `errorText` (TECH-AUTH-012).
- `AppNavigation` gets the `sign-in` route and asks `AppStart` for its first screen.

## Where each rule lives

| Spec ID | Carried out by |
|---|---|
| REQ-AUTH-001 | TECH-AUTH-001, TECH-AUTH-004 |
| REQ-AUTH-002 | TECH-AUTH-001 |
| REQ-AUTH-003 | TECH-AUTH-001 |
| REQ-AUTH-004 | TECH-AUTH-008, TECH-AUTH-009 |
| STATE-AUTH-001 | TECH-AUTH-001, TECH-AUTH-003 |
| STATE-AUTH-002 | TECH-AUTH-001, TECH-AUTH-003, TECH-AUTH-011 |
| STATE-AUTH-003 | TECH-AUTH-001, TECH-AUTH-003 |
| STATE-AUTH-004 | TECH-AUTH-001 |
| STATE-AUTH-005 | TECH-AUTH-001, TECH-AUTH-009 |
| STATE-AUTH-006 | TECH-AUTH-001 |
| VAL-AUTH-001 | TECH-AUTH-001 |
| VAL-AUTH-002 | TECH-AUTH-001 |
| VAL-AUTH-003 | TECH-AUTH-001 |
| ERR-AUTH-001 | TECH-AUTH-001, TECH-AUTH-004 |
| ERR-AUTH-002 | TECH-AUTH-001, TECH-AUTH-004 |
| UI-AUTH-001 | TECH-AUTH-003, TECH-AUTH-012 |
| REQ-AUTH-005 | TECH-AUTH-004, TECH-AUTH-007 |
| UI-AUTH-002 | TECH-AUTH-003 |
| SEC-AUTH-001 | TECH-AUTH-002 (one `WrongCredentials` for both causes) |

## Exceptions to standards

None.

## Open questions

None.

## Changelog

| Version | Date | Spec version | Change | IDs added / changed / removed |
|---|---|---|---|---|
| 0.1 | 2026-12-25 | 1.0 | First draft | TECH-AUTH-001 to TECH-AUTH-012 added |
| 1.0 | 2026-12-25 | 1.0 | Approved | |
