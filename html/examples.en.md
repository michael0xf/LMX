# Source code examples

Each section explores variations on one problem. Start with the description and expected outcome, then open a listing by its file name. Examples with intentional errors identify the rule being broken.

Some examples show a fragment of a program. Find the method first and then look at the data available to it. See [DATA and CODE](LMX_semantics.en.md#data-code-roles) for the role of the parent structure.

## Topics

- [DATA and call frames](#data-frames)
- [Lexical and dynamic binding](#dynamic-binding)
- [Assignment and updates to places](#assignment-forms)
- [Arrays: storage, shape and initialization](#array-storage)
- [Array and matrix expressions](#array-expressions)
- [Sequence traversal and loop control](#sequence-traversal)
- [Conditional expressions and slices](#expression-slices)
- [Group boundaries and operator forms](#lmx-expression-revision)
- [Elementwise traversal depth](#operator-depth)
- [Failure handling](#catch)
- [Operators using external libraries](#external-operators)

<a id="data-frames"></a>
## DATA and call frames

Methods can share a header. Each call has a **call frame**, its own working state with places for declared inputs and CODE locals. A **free name** is a name the method looks up outside its own declarations; it can refer to an active owner's place through the link established by the method's declaration. Compare [two examples using `change`](LMX_semantics.en.md#retained-data-frame).

[Description and expected results (Russian)](../docs/spec/examples/data_frames/README.md).

- [001_own_and_retained_outer.lm3](../docs/spec/examples/data_frames/001_own_and_retained_outer.lm3) — An owned input and lexical access to an outer variable. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__001_own_and_retained_outer.lm3).
- [002_multiple_depths.lm3](../docs/spec/examples/data_frames/002_multiple_depths.lm3) — Lexical access to an outer place across several levels. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__002_multiple_depths.lm3).
- [003_sibling_branches.lm3](../docs/spec/examples/data_frames/003_sibling_branches.lm3) — Sibling methods and access to an outer variable without a declaration of their own. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__003_sibling_branches.lm3).
- [004_recursive_own_data.lm3](../docs/spec/examples/data_frames/004_recursive_own_data.lm3) — Recursive calls keep their own inputs and CODE locals. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__004_recursive_own_data.lm3).
- [005_independent_activations.lm3](../docs/spec/examples/data_frames/005_independent_activations.lm3) — Independent outer activations retain their own values. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__005_independent_activations.lm3).
- [006_inactive_intermediate.lm3](../docs/spec/examples/data_frames/006_inactive_intermediate.lm3) — Lookup of an outer place skips an inactive intermediate DATA. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__006_inactive_intermediate.lm3).
- [007_code_local_isolation.lm3](../docs/spec/examples/data_frames/007_code_local_isolation.lm3) — Explicit passage of a local value and an object; expected failure when implicitly capturing a CODE local. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__007_code_local_isolation.lm3).
- [008_raw_graph_modifiers.lm3](../docs/spec/examples/data_frames/008_raw_graph_modifiers.lm3) — The source graph, a modifier and an active frame’s value. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__008_raw_graph_modifiers.lm3).
- [009_primitive_graph_records.lm3](../docs/spec/examples/data_frames/009_primitive_graph_records.lm3) — Primitive value records in the graph arena. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__009_primitive_graph_records.lm3).
- [010_root_without_data.lm3](../docs/spec/examples/data_frames/010_root_without_data.lm3) — Running root R0 with CODE locals and no DATA. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__010_root_without_data.lm3).
- [011_repeated_argument_binding.lm3](../docs/spec/examples/data_frames/011_repeated_argument_binding.lm3) — Argument binding in separate frames and an expected type-admission failure. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__011_repeated_argument_binding.lm3).
- [012_code_local_and_raw_record.lm3](../docs/spec/examples/data_frames/012_code_local_and_raw_record.lm3) — An explicit path reads the source CODE record independently of the frame’s local value. [Copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__012_code_local_and_raw_record.lm3).

<a id="dynamic-binding"></a>
## Lexical and dynamic binding

Where does a missing argument get its value? **Lexical binding** looks up a name according to where the method is declared. **Dynamic binding** uses the caller's environment; in LMX the `context` modifier permits this additional lookup. Every declaration specifies a type. Compare `context: x :int`, `context: x :T` after `T :lmx`, and `context: x :type(sample)`.

[Description and expected results (Russian)](../docs/spec/examples/dynamic_binding/README.md).

- [001_typed_own.lm3](../docs/spec/examples/dynamic_binding/001_typed_own.lm3) — A typed `context` input receives a value while retaining its own place. [Copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__001_typed_own.lm3).
- [002_computed_formal.lm3](../docs/spec/examples/dynamic_binding/002_computed_formal.lm3) — `T` supplies the type of `x`. Its value can be explicit or supplied by the caller’s context. [Copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__002_computed_formal.lm3).
- [003_computed_local.lm3](../docs/spec/examples/dynamic_binding/003_computed_local.lm3) — The declaration `context: x :type(sample)` in CODE creates a local variable. [Copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__003_computed_local.lm3).
- [004_external_place.lm3](../docs/spec/examples/dynamic_binding/004_external_place.lm3) — Direct dynamic writing to the caller’s place with `context` on both the receiving and source declarations. [Copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__004_external_place.lm3).
- [005_lexical_and_default.lm3](../docs/spec/examples/dynamic_binding/005_lexical_and_default.lm3) — Lexical binding, an existing initial value and explicit-argument priority. [Copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__005_lexical_and_default.lm3).
- [006_unmarked_missing.lm3](../docs/spec/examples/dynamic_binding/006_unmarked_missing.lm3) — Expected error: a caller’s local does not fill an ordinary input without `context`. [Copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__006_unmarked_missing.lm3).
- [007_source_write_permission.lm3](../docs/spec/examples/dynamic_binding/007_source_write_permission.lm3) — Reading an ordinary source is allowed; a direct dynamic write to it must fail. [Copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__007_source_write_permission.lm3).
- [008_frame_value_binding.lm3](../docs/spec/examples/dynamic_binding/008_frame_value_binding.lm3) — An omitted input can get a value from the active lexical frame. An explicit argument fills its own place. [Copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__008_frame_value_binding.lm3).
- [009_uninit_graph_write_rejected.lm3](../docs/spec/examples/dynamic_binding/009_uninit_graph_write_rejected.lm3) — Expected error: assigning a frame value does not initialize the source graph record. [Copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__009_uninit_graph_write_rejected.lm3).

<a id="assignment-forms"></a>
## Assignment and updates to places

Distinguish the destination of an assignment from the value being written. Start with one variable, then follow a swap and a copy between overlapping parts of an array.

[Description and expected results (Russian)](../docs/spec/examples/assignment_forms/README.md).

- [001_scalar_place.lm3](../docs/spec/examples/assignment_forms/001_scalar_place.lm3) — Scalar `:=` updates an existing variable. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__001_scalar_place.lm3).
- [002_reference_rebinding.lm3](../docs/spec/examples/assignment_forms/002_reference_rebinding.lm3) — Assignment changes the address stored in a reference variable. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__002_reference_rebinding.lm3).
- [003_element_assignment_identity.lm3](../docs/spec/examples/assignment_forms/003_element_assignment_identity.lm3) — Elementwise assignment preserves the destination array and existing references to it. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__003_element_assignment_identity.lm3).
- [004_place_rotation.lm3](../docs/spec/examples/assignment_forms/004_place_rotation.lm3) — Rotating three variables after reading their original values. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__004_place_rotation.lm3).
- [005_scalar_fill.lm3](../docs/spec/examples/assignment_forms/005_scalar_fill.lm3) — Broadcasting the one-element array `[7]` over a slice with `.:`. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__005_scalar_fill.lm3).
- [006_compound_updates.lm3](../docs/spec/examples/assignment_forms/006_compound_updates.lm3) — `+=` updates a scalar and array elements. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__006_compound_updates.lm3).
- [007_overlap_shift.lm3](../docs/spec/examples/assignment_forms/007_overlap_shift.lm3) — Shifting values right when source and destination overlap. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__007_overlap_shift.lm3).
- [008_reverse_places.lm3](../docs/spec/examples/assignment_forms/008_reverse_places.lm3) — Writing to places in reverse order after retaining source values. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__008_reverse_places.lm3).
- [009_returned_array.lm3](../docs/spec/examples/assignment_forms/009_returned_array.lm3) — Assigning elements of an array returned by a call. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__009_returned_array.lm3).
- [010_sibling_groups.lm3](../docs/spec/examples/assignment_forms/010_sibling_groups.lm3) — Three sibling groups are passed as three structural values. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__010_sibling_groups.lm3).
- [011_conditional_rhs.lm3](../docs/spec/examples/assignment_forms/011_conditional_rhs.lm3) — The right-hand side selects an array or a scalar fill value. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__011_conditional_rhs.lm3).
- [012_fused_assignment.lm3](../docs/spec/examples/assignment_forms/012_fused_assignment.lm3) — Assigning a fresh result of fused elementwise evaluation. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__012_fused_assignment.lm3).
- [013_comparison_is_not_assignment.lm3](../docs/spec/examples/assignment_forms/013_comparison_is_not_assignment.lm3) — `=` compares values; `:=` writes a new value. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__013_comparison_is_not_assignment.lm3).
- [017_nested_places.lm3](../docs/spec/examples/assignment_forms/017_nested_places.lm3) — Writing reference elements and separately rebinding a pointer. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__017_nested_places.lm3).
- [018_dynamic_depth.lm3](../docs/spec/examples/assignment_forms/018_dynamic_depth.lm3) — An evaluated traversal depth and a scalar multiplier. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__018_dynamic_depth.lm3).
- [021_flat_row_places.lm3](../docs/spec/examples/assignment_forms/021_flat_row_places.lm3) — Rows of a flat matrix serve as destination regions. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__021_flat_row_places.lm3).
- [022_flat_fused_places.lm3](../docs/spec/examples/assignment_forms/022_flat_fused_places.lm3) — A fresh elementwise result is assigned to a flat matrix. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__022_flat_fused_places.lm3).

### Expected errors

- [014_shape_mismatch.lm3](../docs/spec/examples/assignment_forms/negative/014_shape_mismatch.lm3) — Incompatible shapes: a one-element array does not become a scalar. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__014_shape_mismatch.lm3).
- [015_admission_before_writes.lm3](../docs/spec/examples/assignment_forms/negative/015_admission_before_writes.lm3) — An inadmissible second element must stop assignment before any write. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__015_admission_before_writes.lm3).
- [016_fuse_contraction.lm3](../docs/spec/examples/assignment_forms/negative/016_fuse_contraction.lm3) — Fusing passes does not turn matrix contraction into elementwise multiplication. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__016_fuse_contraction.lm3).
- [019_frame_mismatch.lm3](../docs/spec/examples/assignment_forms/negative/019_frame_mismatch.lm3) — Outer input dimensions differ at depth=1. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__019_depth_mismatch.lm3).
- [020_excess_depth.lm3](../docs/spec/examples/assignment_forms/negative/020_excess_depth.lm3) — Traversal depth exceeds the input array’s rank. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__020_excess_depth.lm3).
- [023_broadcast_mismatch.lm3](../docs/spec/examples/assignment_forms/negative/023_broadcast_mismatch.lm3) — The right-hand shape is incompatible with the destination slice. [Copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__023_scalar_to_row.lm3).

<a id="array-storage"></a>
## Arrays: storage, shape and initialization

Think of an array as a sequence of elements in memory. Its shape determines how coordinates select an element in that sequence. Compare arrays of the same type with different sizes.

[Description and expected results (Russian)](../docs/spec/examples/array_storage/README.md).

- [001_flat_and_coordinates.lm3](../docs/spec/examples/array_storage/001_flat_and_coordinates.lm3) — Flat indices and coordinates read elements of the same array. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__001_flat_and_coordinates.lm3).
- [002_same_place.lm3](../docs/spec/examples/array_storage/002_same_place.lm3) — A flat-index write is visible through the same element’s coordinates. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__002_same_place.lm3).
- [003_inline_whole_value.lm3](../docs/spec/examples/array_storage/003_inline_whole_value.lm3) — An array retained as one whole element, and a present empty array. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__003_inline_whole_value.lm3).
- [004_ordinary_structure_paths.lm3](../docs/spec/examples/array_storage/004_ordinary_structure_paths.lm3) — Named Structure paths and access to pointer storage. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__004_ordinary_structure_paths.lm3).
- [005_axis_depth.lm3](../docs/spec/examples/array_storage/005_axis_depth.lm3) — Traversing logical axes preserves the shape of a flat-stored array. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__005_axis_depth.lm3).
- [006_rectangular_initializers.lm3](../docs/spec/examples/array_storage/006_rectangular_initializers.lm3) — Different rectangular initializer forms produce the same flat data. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__006_rectangular_initializers.lm3).
- [009_data_structure_groups.lm3](../docs/spec/examples/array_storage/009_data_structure_groups.lm3) — Ordinary DATA groups can have different lengths. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__009_data_structure_groups.lm3).
- [012_flatten_rank1.lm3](../docs/spec/examples/array_storage/012_flatten_rank1.lm3) — Initializer groups expand into a rank-1 array’s element stream. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__012_flatten_rank1.lm3).
- [014_flat_lines_width3.lm3](../docs/spec/examples/array_storage/014_flat_lines_width3.lm3) — Twelve elements form rows of width three. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__014_flat_lines_width3.lm3).
- [016_nested_rank3.lm3](../docs/spec/examples/array_storage/016_nested_rank3.lm3) — A fully nested initializer for a 4×2×2 array. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__016_nested_rank3.lm3).
- [017_partial_rank3.lm3](../docs/spec/examples/array_storage/017_partial_rank3.lm3) — A partially nested initializer for a rank-3 array. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__017_partial_rank3.lm3).
- [020_mixed_nesting_depth.lm3](../docs/spec/examples/array_storage/020_mixed_nesting_depth.lm3) — Full and partial nesting in different groups of one initializer. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__020_mixed_nesting_depth.lm3).
- [021_declaration_and_array_copy.lm3](../docs/spec/examples/array_storage/021_declaration_and_array_copy.lm3) — A declaration creates an instance; assignment copies elements into an existing destination. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__021_declaration_and_array_copy.lm3).
- [022_pointer_assignment_dispatch.lm3](../docs/spec/examples/array_storage/022_pointer_assignment_dispatch.lm3) — Assignment through a pointer distinguishes an array, another pointer and a numeric address. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__022_pointer_assignment_dispatch.lm3).
- [023_pointer_target_type_only.lm3](../docs/spec/examples/array_storage/023_pointer_target_type_only.lm3) — A pointer’s target type describes an Array without creating an array instance. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__023_pointer_target_type_only.lm3).

### Expected errors

- [007_unequal_semicolon_rows.lm3](../docs/spec/examples/array_storage/negative/007_unequal_semicolon_rows.lm3) — Semicolon-separated rows have unequal lengths. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__007_unequal_semicolon_rows.lm3).
- [008_unequal_grouped_rows.lm3](../docs/spec/examples/array_storage/negative/008_unequal_grouped_rows.lm3) — Explicitly grouped rows have unequal lengths. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__008_unequal_grouped_rows.lm3).
- [010_unequal_three_three_four.lm3](../docs/spec/examples/array_storage/negative/010_unequal_three_three_four.lm3) — Rows of lengths 3, 3 and 4 do not form a rectangular typed array. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__010_unequal_three_three_four.lm3).
- [011_ragged_rank2.lm3](../docs/spec/examples/array_storage/negative/011_ragged_rank2.lm3) — Ragged nested groups are incompatible with a rank-2 array. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__011_ragged_rank2.lm3).
- [013_explicit_wrong_width.lm3](../docs/spec/examples/array_storage/negative/013_explicit_wrong_width.lm3) — A group length differs from the declared axis width. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__013_explicit_wrong_width.lm3).
- [015_flat_lines_width5.lm3](../docs/spec/examples/array_storage/negative/015_flat_lines_width5.lm3) — Twelve elements cannot form rows of width five. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__015_flat_lines_width5.lm3).
- [018_partial_wrong_layer.lm3](../docs/spec/examples/array_storage/negative/018_partial_wrong_layer.lm3) — The total length fits, but individual groups do not match the layer dimensions. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__018_partial_wrong_layer.lm3).
- [019_explicit_groups_override_total.lm3](../docs/spec/examples/array_storage/negative/019_explicit_groups_override_total.lm3) — Explicit group boundaries must match the shape regardless of total length. [Copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__019_explicit_groups_override_total.lm3).

<a id="array-expressions"></a>
## Array and matrix expressions

An operation can take a whole matrix, a row or an individual element. Identify what reaches the method in one call and predict the shape of the result.

[Description and expected results (Russian)](../docs/spec/examples/array_expressions/README.md).

- [matrix_and_elementwise.lm3](../docs/spec/examples/array_expressions/matrix_and_elementwise.lm3) — Matrix multiplication and elementwise evaluation with compatible inputs. [Copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__001_matrix_and_elementwise.lm3).
- [fused_update.lm3](../docs/spec/examples/array_expressions/fused_update.lm3) — A fresh elementwise result, subsequent assignment and lazy branch selection. [Copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__002_fused_update.lm3).
- [place_rotation.lm3](../docs/spec/examples/array_expressions/place_rotation.lm3) — Retaining values before rotating existing variables. [Copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__003_place_rotation.lm3).
- [flat_depth.lm3](../docs/spec/examples/array_expressions/flat_depth.lm3) — Processing a whole matrix, rows or individual scalar elements. [Copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__004_flat_depth.lm3).
- [inline_array_chains.lm3](../docs/spec/examples/array_expressions/inline_array_chains.lm3) — Inline array groups in numeric and matrix expressions. [Copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__005_inline_array_chains.lm3).
- [integer_matrix_power.lm3](../docs/spec/examples/array_expressions/integer_matrix_power.lm3) — Integer matrix powers, negative exponents and an empty matrix. [Copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__007_integer_matrix_power.lm3).
- [matrix_bridge_models.lm3](../docs/spec/examples/array_expressions/matrix_bridge_models.lm3) — Representations for reverse views, complex matrices and sparse matrices. [Copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__008_matrix_bridge_models.lm3).

### Expected errors

- [inline_singleton_mismatch.lm3](../docs/spec/examples/array_expressions/negative/inline_singleton_mismatch.lm3) — The one-element wrapper `[arr2]` is incompatible in addition with the left array of length 2. [Copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__006_inline_singleton_mismatch.lm3).

<a id="sequence-traversal"></a>
## Sequence traversal and loop control

- [map_many.lm3](../docs/spec/examples/sequences/map_many.lm3) calculates order line totals from three lists. `Order\totals()` returns records holding `19` and `56`. There is no third line because the list of quantities has only two elements. [How `mapMany` works](operators/seq.en.md#map-many).
- [finish_restart.lm3](../docs/spec/examples/control/finish_restart.lm3) exercises four transfers in one loop. `FinishRestart\run()` returns `1` if the condition was checked twice, the body started three times and the `retryable` block started four times. The inner `finally` records `1` and the outer one records `2`. The expected order is `1121212`. [Control transfers](LMX_semantics.en.md#branches).

<a id="expression-slices"></a>
## Conditional expressions and slices

A condition selects one branch. A slice selects part of an array. When a condition computes a slice bound, pair `?` with its `:` before reading the other bounds.

[Description and expected results (Russian)](../docs/spec/examples/expression_slices/README.md).

- [001_author_slices.lm3](../docs/spec/examples/expression_slices/001_author_slices.lm3) — Slices with steps, reverse direction and different bounds. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__001_author_slices.lm3).
- [002_slice_omission.lm3](../docs/spec/examples/expression_slices/002_slice_omission.lm3) — Omitted slice bounds and an empty result. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__002_slice_omission.lm3).
- [003_lazy_conditional.lm3](../docs/spec/examples/expression_slices/003_lazy_conditional.lm3) — An unselected failing branch is not called. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__003_lazy_conditional.lm3).
- [004_conditional_receiver.lm3](../docs/spec/examples/expression_slices/004_conditional_receiver.lm3) — The same laziness in an explicit call to `?:`. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__004_conditional_receiver.lm3).
- [005_overlap_reverse.lm3](../docs/spec/examples/expression_slices/005_overlap_reverse.lm3) — Reversing an array when source and destination overlap. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__005_overlap_reverse.lm3).
- [006_group_rotation.lm3](../docs/spec/examples/expression_slices/006_group_rotation.lm3) — Cyclic rotation of three variables. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__006_group_rotation.lm3).
- [007_pointer_neighbor.lm3](../docs/spec/examples/expression_slices/007_pointer_neighbor.lm3) — Reading a neighboring element through pointer arithmetic in L2. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__007_pointer_neighbor.lm3).
- [008_nested_conditional.lm3](../docs/spec/examples/expression_slices/008_nested_conditional.lm3) — Nested selection among three values. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__008_nested_conditional.lm3).
- [009_conditional_bound.lm3](../docs/spec/examples/expression_slices/009_conditional_bound.lm3) — A conditional expression supplies a slice bound. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__009_conditional_bound.lm3).
- [010_slice_zero_step.lm3](../docs/spec/examples/expression_slices/010_slice_zero_step.lm3) — Expected `SequenceStep` failure: the slice step is zero. [Copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__010_slice_zero_step.lm3).

<a id="lmx-expression-revision"></a>
## Group boundaries and operator forms

Which fields make up one argument? Compare a written group with a reference to it and then with a call that returns the reference. [Registered forms](LMX_semantics.en.md#operand-receiver) specify one operand side for unary use and two for binary use. Unary forms adjoin their operand; binary forms are separated by spaces.

[Description and expected results (Russian)](../docs/spec/examples/lmx_expression_revision/README.md).

- [001_static_expansion.lm3](../docs/spec/examples/lmx_expression_revision/001_static_expansion.lm3) — A named data group retains its boundary as the right operand of multiplication.
- [002_computed_expansion.lm3](../docs/spec/examples/lmx_expression_revision/002_computed_expansion.lm3) — A group returned by a call retains its boundary; the producer runs once.
- [003_operator_sides.lm3](../docs/spec/examples/lmx_expression_revision/003_operator_sides.lm3) — Infix, prefix and suffix uses of an operator.

<a id="operator-depth"></a>
## Elementwise traversal depth

The `depth` argument specifies how many outer array axes to traverse. Compare a named method argument with the modifier next to an operator. When the modifier is present, `depth := n` is passed last.

[Description and expected results (Russian)](../docs/spec/examples/operator_depth/README.md).

- [001_nested_values.lm3](../docs/spec/examples/operator_depth/001_nested_values.lm3) — Maximum-depth traversal of a matrix with a scalar right argument. [Copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__001_nested_values.lm3).
- [002_assignment_levels.lm3](../docs/spec/examples/operator_depth/002_assignment_levels.lm3) — A group rotation followed by an update to one variable. [Copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__002_assignment_levels.lm3).
- [003_custom_dynamic_depth.lm3](../docs/spec/examples/operator_depth/003_custom_dynamic_depth.lm3) — Depth is evaluated once in infix and prefix uses. [Copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__003_custom_dynamic_depth.lm3).
- [004_receiver_depth.lm3](../docs/spec/examples/operator_depth/004_receiver_depth.lm3) — An explicit call to `+` receives a named depth argument. [Copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__004_receiver_depth.lm3).
- [005_lazy_depth.lm3](../docs/spec/examples/operator_depth/005_lazy_depth.lm3) — An unselected branch does not evaluate its depth expression. [Copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__005_lazy_depth.lm3).

<a id="catch"></a>
## Failure handling

- [catch_shared_handlers.lmx](../docs/spec/examples/catch_shared_handlers.lmx) — A common header for `catch` handlers, calls to nested methods and delivery of distinct failures.

`CatchExamples\ordinary()` returns 18. The call to `Double(4)` changes its own input and returns 12. Then `Read()` obtains 3 from the active `Chain(3)` frame. The local `saved` in `Chain` still holds 3.

<a id="external-operators"></a>
## Operators using external libraries

- [Production planning with GNU GLPK (Russian)](../docs/spec/examples/external_gpl_operators/README.md#план-производства-через-gnu-glpk) — an operator receives constraints, resource amounts, variable types and a time limit in one argument group.
- [Minimum network cut with igraph (Russian)](../docs/spec/examples/external_gpl_operators/README.md#минимальный-разрез-сети-через-igraph) — an operator receives vertices by name or number and edge capacities.
- [The Python example](../docs/spec/examples/external_gpl_operators/run.py) connects both problems to GLPK and igraph. [How the operators are connected (Russian)](../docs/spec/examples/external_gpl_operators/README.md#как-подключены-операции).
