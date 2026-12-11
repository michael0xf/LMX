# LMX links and arguments

[Each case](expectations.pending.json) describes one independent source. The
[rules for groups](../../docs/spec/LMX_semantics.en.md#expression-structural-grouping)
explain which argument an operation receives.

[Case 001](src/001_static_group.lm3) declares `Parts: 2 + 3`. The call
`Sink\read(10 * Parts)` supplies one value. The group adds 2 and 3 before
multiplication, so the result is 50. [Case 002](src/002_computed_group_once.lm3)
obtains the same link from a producer. It records the call count in the last
digit, giving 501 for one call. The [worked examples](../../docs/spec/examples/lmx_expression_revision/README.md)
show the same calculation outside an argument list.

The remaining cases cover a computed operator, explicit pointer passing,
repeated fields, indexed names, repeated declarations, reading a signature,
a grouped right operand and a producer skipped by short-circuit evaluation.

[Case 005](src/005_duplicate_variable_rejected.lm3) constructs a graph. Both
fields remain visible. `Owner\[0]x` selects 1 and `Owner\[1]x` selects 2.
The additional checks on declarations apply when a method uses its parent's
DATA. See [graph occurrences and call validation](../../docs/spec/LMX_semantics_guide.en.md#graph-field-occurrences).
