<!--
Type: data model. Entities, fields, constraints, relationships, persistence
and migration. Stay at the level of meaning and rules; table or class
layout is the implementer's choice unless the developer requires it.

Questions to cover:
- Which entities are there, and what does each represent in the real world?
- For each field: type, required or not, allowed values or range, format, default, unique or not, who sets it (user, system, server), and can it change after creation?
- How is each entity identified (server id, local id, natural key)? Who generates ids?
- Relationships: one-to-one, one-to-many, many-to-many? What happens to children when the parent is deleted (cascade, block, orphan)?
- Invariants that span fields or entities (end date after start date, total equals sum of lines).
- Lifecycle: can it be soft-deleted, archived, restored? Which states can it be in?
- Where does it live (local database, server, cache, memory)? What is the source of truth, and how do copies sync? How are conflicts resolved?
- What is sensitive (personal data, secrets)? Is it encrypted, masked, excluded from logs and backups? How long is it kept?
- Expected size and growth (rows per user, total), and the queries that must be fast.
- Migration: what existing data must be converted, and what happens if migration fails?
-->

## Entities
```mermaid
erDiagram
  ENTITY_A ||--o{ ENTITY_B : has
```

### <Entity name>
<!-- One section per entity. -->
<What it represents.>

| ID | Field | Type | Required | Rules | Default | Set by | Mutable |
|---|---|---|---|---|---|---|---|
| VAL-<AREA>-001 | | | | | | | |

## Identity
- **REQ-<AREA>-001** <How each entity is identified and who generates the id.>

## Relationships
| ID | From | To | Cardinality | On delete |
|---|---|---|---|---|
| REQ-<AREA>-0NN | | | | |

## Invariants
- **VAL-<AREA>-0NN** <Rule that spans fields or entities.>

## Lifecycle
| ID | State | Entered when | Allowed next states |
|---|---|---|---|
| STATE-<AREA>-001 | | | |

## Storage and sync
- **REQ-<AREA>-0NN** <Where it lives, source of truth, sync and conflict rule.>

## Sensitive data and retention
- **SEC-<AREA>-001** <What is sensitive and how it is protected, kept and deleted.>

## Size and queries
- **PERF-<AREA>-001** <Expected volume and queries that must stay fast, with a number.>

## Migration
- **REQ-<AREA>-0NN** <What existing data is converted, how, and what happens on failure. Or "not applicable, because this is new data.">
