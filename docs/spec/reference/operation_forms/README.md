# Operation forms and ordinary calls

[The grouping model](../../tools/expression_grouping_reference.py) selects occurrences without running a method. For a user operator it places the common operation type first and reserves one position per declared side. Grouped and direct uses then share [`OperationUse` and `invoke_method`](../../tools/operation_call_reference.py). An explicit `depth` is the final named argument. One invocation enters one selected body.

Each invocation records which inputs were supplied. An omitted operator side receives `nil` and remains unsupplied for `required`. An explicit zero satisfies the supply check. An ordinary call leaves a missing input available for its own defaults. The same check applies on entry for DATA and at a reached `required` in CODE.

[The translator reference](translator_reference.py) normalizes attached `++` and `--` into existing one-place operations, then delegates to the selected lowering. The [operation-form specification](../../OPERATION_FORMS.md) describes their names, effects and original contexts.

Run the host checks from the project root.

```sh
python3 -B -m unittest discover -s docs/spec/reference/operation_forms
python3 -B -m unittest discover -s docs/spec/validation -p '*_reference_test.py'
```

The tests consume views of an already parsed graph. Production parsing, execution and translation require their own checks.
