<!--
Type: data model. Entities, fields, constraints, relationships, and what must
happen to saved data. Stay at the level of meaning and of what a user or a
caller would notice. Tables, columns, indexes, DAOs, migration steps, and
preferences or cache keys go in the tech spec (<name>.<platform>.tech.md).

Questions to cover:
- Which entities are there, and what does each represent in the real world?
- For each field: type, required or not, allowed values or range, format, default, unique or not, who sets it (user, system, server), and can it change after creation?
- How is each entity identified (server id, local id, natural key)? Who generates ids?
- Relationships: one-to-one, one-to-many, many-to-many? What happens to children when the parent is deleted (cascade, block, orphan)?
- Invariants that span fields or entities (end date after start date, total equals sum of lines).
- Lifecycle: can it be soft-deleted, archived, restored? Which states can it be in?
- What must survive (leaving the screen, a restart, reinstalling, being offline)? Is it on the device, on the server or both? What is the source of truth, and how do copies sync? How are conflicts resolved?
- What is sensitive (personal data, secrets)? Is it encrypted, masked, excluded from logs and backups? How long is it kept?
- Expected size and growth (rows per user, total), and which lookups the user waits for that must be fast.
- Existing data: what must still be there after an update, how do old values map to new ones, and what does the user see if converting them fails?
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
- **REQ-<AREA>-0NN** <What survives what, source of truth, sync and conflict rule. How it is stored goes in the tech spec.>

## Sensitive data and retention
- **SEC-<AREA>-001** <What is sensitive and how it is protected, kept and deleted.>

## Size and queries
- **PERF-<AREA>-001** <Expected volume and lookups that must stay fast, with a number.>

## Existing data
- **REQ-<AREA>-0NN** <What existing data is kept, what each old value becomes, and what happens on failure. The migration steps go in the tech spec. Or "not applicable, because this is new data.">
