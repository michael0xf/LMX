# Designs of plan v3, by step

The author, 1 Dec 2026: design files are kept here, one folder per step. Opus writes the designs; there is no separate
review step now (Fable's reviews of earlier steps are kept beside the designs they reviewed). Working files of the
executors (code copies, controls, counters, inventories, OUTCOMES) stay under `dev/<topic>/<agent>/`.

| Step | Folder | Documents |
|---|---|---|
| Structural call (S1, S2, S3) | [structural-call](structural-call/) | the design, Sonnet's design input, Fable's reviews |
| Names in DATA, P1.2 | [names-p1-2](names-p1-2/) | the design rev2, Fable's review |
| Physical write | [physical-write](physical-write/) | the design and its second part, Fable's review |
| Path step | [path-step](path-step/) | the design, Fable's review |
| General leaf writer (L1) | [leaf-writer](leaf-writer/) | the design (section 11: the pointer leaf), the plan of L1, SPEC-L1-1b, -2, -3, -4, Fable's review |
| Dynamic object | [dynamic-object](dynamic-object/) | Fable's design |
| Pointer and array forms (plan 29.9) | [pointer-forms](pointer-forms/) | the step design, the one TYPE consumer, the records of section 5, the nil item, the pointer-leaf draft, the accessors of pf04 step 1, the dense Array of any row, the switch criterion and its acceptance (`pf07o`), Fable's review |
| Test migration | [test-migration](test-migration/) | Sonnet's plan |
| The author's revision of 1 Dec (plan 29.11) | [revision-20261201](revision-20261201/) | the set rows whose expectation the revision changes; step 1 (redeclaration refused) |

New designs go into the folder of their step; a new step gets a new folder and a row here.

## The author's revision of 1 December (lmx, expressions, arguments, copy/merge)

The map is `docs/spec/REVISION_2026-12-01_LMX.md`; the kernel work is plan item 29.11 (`next_core_tasks_v3.md`,
`#revision-20261201`). Where a design here states a rule the revision replaces, the revision wins:
- a repeated declaration of the same variable on one level is forbidden (it no longer uses the former place):
  corrected in `pointer-forms/DESIGN-TYPE-CONSUMER.md`;
- a written Structure is of type `lmx` (a pointer to an LMX Structure); `[]@` is an Array of void addresses:
  corrected in `pointer-forms/DESIGN-TYPE-CONSUMER.md`;
- `copy` copies the address stored in a slot; only `merge` deep-copies through the source-to-clone map:
  corrected in `leaf-writer/DESIGN-LEAF-WRITER.md`;
- actuals are one array; a bare nonoperator lmx expands from its position; a whole Structure is passed as `@Struct`;
  the old expansion of a single Structure argument is removed. `structural-call/DESIGN-STRUCTURAL-CALL.md` and
  `path-step/DESIGN-PATH-STEP.md` describe the old grouping and expansion of arguments; their argument rules are
  replaced by REVISION §2 and §4 and are reconciled in item 29.11, step 5. The reviews beside the designs are records
  of their time and are not edited.
