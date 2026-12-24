# Who asks today for the record that builder.lm2 `owed` / `aimed` makes (fifth; coder's walk list not repeated)

Base: origin/main b488893bf (lmx-dev/kernel-3/kernel). Read only.
The record: `name :@Model 0` → `{@Model 0}` (builder.lm2:203–240, `owed`, `slot@ := record` at :238–240); `name :@T @path` → `{@T address}` (builder.lm2:271, `aimed`, steps :313–319). The cell's bytes hold the pointer value (0 or the address); the TYPE is the pointer TYPE of the declaration.

What each reader needs of the record: VALUE = the bytes (the pointer value); TYPE = the record's TYPE (`Records\value\type_of`); IDENTITY = the address as a cell's identity (the target).

## In the interpreter (interpreter.lm2)

| file:line | method | what it asks | needs |
|---|---|---|---|
| interpreter.lm2:794 | `Interpreter\state_holder_…` (method `recorded`, :794) | a path through a record: `holder` and `steps`, the place stands standing | IDENTITY (the holder) and the steps; not the value by itself |
| interpreter.lm2:390–402 | `pointer\target` → `of_aimed\target` | the Structure a pointer TYPE points to | TYPE (`pointer\target`, the registry record) |
| interpreter.lm2:793 | path begins at a place holding a pointer to a registry record | the place of its last field into `state\target`, its TYPE into `state\aimed_type` | VALUE (the address held) and TYPE |
| interpreter.lm2:3360–3366, 3420–3426 | refusals «a declaration of this form is not interpreted yet» | refuses a declaration of another form | none (refusal) |
| interpreter.lm2:360–363 | «the place is declared with no value» | a read before a write is refused | VALUE (absent) |
| interpreter_post.lm2:277 and exchange.lm2:1156 | `Interpreter\state_record_value_to_int\loaded(state, …)` | a setting or held value is loaded from a record | VALUE of the record |

## In the copier (graph_transfer.lm2)

| file:line | method | what it asks | needs |
|---|---|---|---|
| graph_transfer.lm2:330–362 | `context_target\copy` | a pointer's target: the target is copied through the one map by address | IDENTITY (the target's address) and the target's record |
| graph_transfer.lm2:432–436 | `context_source_value_description_bytes` / absent | a cell whose description has no bytes | TYPE (the description) |
| graph_transfer.lm2:528–537 | `filled` | each cell by index: the child value of `from[index]` | VALUE of each cell |

## In a made Thread (copy, thread start, mail)

| file:line | method | what it asks | needs |
|---|---|---|---|
| stub.lm2:380 | `begin:` (stub.lm2:296) → `NativeRows\arena_root_from_to_to_int\bound` | binds native rows by path; the graph is there | no record value (names and paths) |
| stub.lm2:212 | `program_to_ref_lmx:` (stub.lm2:167) | reads the kernel's text | none |
| exchange.lm2:1156 | record value loaded from a mail | VALUE |

## In the walk (for the record of a pointer; counted only as the readers that look at a recorded cell)

| file:line | method | what it asks | needs |
|---|---|---|---|
| printer.lm2:35 | `Printer\arena_slot_to_ref_byte\recorded` | the bytes of a cell | VALUE |
| walk.lm2:3420 | `cell` (in :3402) | held pointer of a cell | VALUE |
| walk.lm2:6150 | `array_local` (:6037) | record value of a by-record local: its TYPE, its fields | VALUE and TYPE |
| walk.lm2:6285 | `array_local` (:6037) | field value of a model's cells | VALUE |
| walk.lm2:6802–6804 | `statement_once` (:6746) | bigint TYPE test and its limbs | TYPE and VALUE |
| unit.lm2:1575 | `printed` (:1552) | the pointed bytes of a cell for printing | VALUE |

## Notes

- No reader needs the written initializer: the record replaces it (builder.lm2:236–240, :258–260).
- Where a reader refuses, it refuses by the declaration form (interpreter.lm2:3365, :3425), not by the record.
- The made-Thread path binds rows by names (stub.lm2:380) and does not read the record of a pointer.
- Caveat: read only; the list is what grep and the reading of these methods show, not a run. join201 (coder's base) was not read: the lines above are main's.
