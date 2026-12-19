<!--
Type: API endpoint. One endpoint, or a small group sharing a resource.
Write it from the contract's point of view so both the server and its
clients can be built and tested from it.

Questions to cover:
- Method and path, and what the endpoint is for. Who calls it (app, web, other service)?
- Auth: which credential, which roles or scopes, what happens when it is missing, expired or insufficient?
- Request: path and query parameters, headers, body fields. For each: type, required or not, format, limits, default.
- Validation: what is rejected, with which status code and error body?
- Response: status codes for success, body fields with types, nullability, and example payloads.
- Errors: every error status, its error code and message, and whether the client may retry.
- Side effects: what is created, changed, deleted or sent (events, emails, notifications)? Is it idempotent? How are retries and duplicate requests handled (idempotency key)?
- Concurrency: what if two requests change the same thing (versions, ETags, last write wins)?
- Pagination, sorting and filtering, if it returns a list.
- Rate limits, timeouts, payload size limits, caching headers.
- Versioning and backward compatibility: who breaks if a field changes?
-->

## Endpoint
- **REQ-<AREA>-001** `<METHOD> <path>`: <what it does, in one sentence.>
- Callers: <who calls it>

## Authentication and authorization
- **SEC-<AREA>-001** <Credential and permission rule.>

## Request
| Location | Name | Type | Required | Rules | Default |
|---|---|---|---|---|---|
| path / query / header / body | | | | | |

```json
{ "example": "request body" }
```

## Validation
| ID | Field | Rule | Status | Error code |
|---|---|---|---|---|
| VAL-<AREA>-001 | | | 400 | |

## Responses
| ID | Status | When | Body |
|---|---|---|---|
| REQ-<AREA>-0NN | 200 | | <fields, or link to schema below> |

```json
{ "example": "response body" }
```

## Errors
| ID | Status | Error code | When | Retry allowed |
|---|---|---|---|---|
| ERR-<AREA>-001 | | | | |

## Side effects and idempotency
- **REQ-<AREA>-0NN** <What changes, what is emitted, and how repeats are handled.>

## Concurrency
- **STATE-<AREA>-0NN** <Rule for simultaneous changes.>

## Pagination, sorting and filtering
<!-- Or "not applicable, because it returns a single item." -->

## Limits
- **PERF-<AREA>-001** <Rate limit, timeout, payload size, latency target.>

## Compatibility
- **REQ-<AREA>-0NN** <Versioning rule, deprecated fields, who depends on this contract.>
