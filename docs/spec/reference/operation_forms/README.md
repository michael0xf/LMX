# Operation forms and ordinary calls

[The grouping model](../../tools/expression_grouping_reference.py) selects occurrences without running a method. The current language registers user operations in `sys.operators` through an operation address and a template with left/right flags. Automatic T and explicit depth do not occupy operand sides. Each registered side consumes at most one occurrence; a complete group occupies one position. Grouped and direct uses then share [`OperationUse` and `invoke_method`](../../tools/operation_call_reference.py). An explicit `depth` is the final named argument. One invocation enters one selected body.

Each invocation records which inputs were supplied. An omitted operator side receives `nil` and remains unsupplied for `required`. An explicit zero satisfies the supply check. An ordinary call leaves a missing input available for its own defaults. The same check applies on entry for DATA and at a reached `required` in CODE.

[The translator reference](translator_reference.py) normalizes attached `++` and `--` into existing one-place operations, then delegates to the selected lowering. The [operation-form specification](../../OPERATION_FORMS.md) describes their names, effects and original contexts.

**Reference-model status.** These Python files model already-parsed uses and ordinary call preparation. They have not been migrated into or run as the repaired production parser, registry, interpreter or native backend. Their existing cases cover the narrower call/update contracts; an old PASS does not establish the new declaration, path, modifier or computed-type rules. The [current repair map](../../../../lmx-dev/redesign/astra/02-LMX-repair-map.ru.md) and [registration contract](../../patterns/LMX_Fn_Receivers/OPERATOR_REGISTRATION_MIGRATION.md) govern that migration.

The retained host checks can be run from the project root when reviewing those model contracts:

```sh
python3 -B -m unittest discover -s docs/spec/reference/operation_forms
python3 -B -m unittest discover -s docs/spec/validation -p '*_reference_test.py'
```

The tests consume views of an already parsed graph. Production parsing, execution and translation require their own checks.
