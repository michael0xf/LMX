# Source code examples

Examples from `docs/spec/examples/`, grouped by topic. Each filename opens the complete source; “documentation copy” opens the same text from `doc_examples/src/`.

The index covers all 184 LMX source files: 94 primary files and 90 copies. Many files contain a DATA fragment with named methods rather than a standalone program. Expected-error cases are marked separately. Each group’s README describes expected results and recorded checks; inclusion here does not imply that an example has passed every execution stage.

## Topics

- [DATA and call frames](#data-frames)
- [Lexical and dynamic binding](#dynamic-binding)
- [Assignment and updates to places](#assignment-forms)
- [Arrays: storage, shape and initialization](#array-storage)
- [Array and matrix expressions](#array-expressions)
- [Conditional expressions and slices](#expression-slices)
- [Group boundaries and operator forms](#lmx-expression-revision)
- [Elementwise traversal depth](#operator-depth)
- [Failure handling](#catch)
- [Operators using external libraries](#external-operators)

<a id="data-frames"></a>
## DATA and call frames

Reuse of active DATA, lexical binding and each call’s own local variables.

[Description and expected results (Russian)](../docs/spec/examples/data_frames/README.md).

- [001_own_and_retained_outer.lm3](../docs/spec/examples/data_frames/001_own_and_retained_outer.lm3) — Shared DATA and reads or writes to a retained outer place. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__001_own_and_retained_outer.lm3).
- [002_multiple_depths.lm3](../docs/spec/examples/data_frames/002_multiple_depths.lm3) — Access to retained DATA through several nesting levels. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__002_multiple_depths.lm3).
- [003_sibling_branches.lm3](../docs/spec/examples/data_frames/003_sibling_branches.lm3) — Sibling nested methods use their shared DATA owner’s places. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__003_sibling_branches.lm3).
- [004_recursive_own_data.lm3](../docs/spec/examples/data_frames/004_recursive_own_data.lm3) — Recursive calls share DATA and keep separate CODE locals. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__004_recursive_own_data.lm3).
- [005_independent_activations.lm3](../docs/spec/examples/data_frames/005_independent_activations.lm3) — Independent outer activations retain their own values. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__005_independent_activations.lm3).
- [006_inactive_intermediate.lm3](../docs/spec/examples/data_frames/006_inactive_intermediate.lm3) — Lookup of an outer place skips an inactive intermediate DATA. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__006_inactive_intermediate.lm3).
- [007_code_local_isolation.lm3](../docs/spec/examples/data_frames/007_code_local_isolation.lm3) — Explicit passage of a local value and an object; expected failure when implicitly capturing a CODE local. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__007_code_local_isolation.lm3).
- [008_raw_graph_modifiers.lm3](../docs/spec/examples/data_frames/008_raw_graph_modifiers.lm3) — The source graph, a modifier and an active frame’s value. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__008_raw_graph_modifiers.lm3).
- [009_primitive_graph_records.lm3](../docs/spec/examples/data_frames/009_primitive_graph_records.lm3) — Primitive value records in the graph arena. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__009_primitive_graph_records.lm3).
- [010_root_without_data.lm3](../docs/spec/examples/data_frames/010_root_without_data.lm3) — Running root R0 with CODE locals and no DATA. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__010_root_without_data.lm3).
- [011_repeated_argument_binding.lm3](../docs/spec/examples/data_frames/011_repeated_argument_binding.lm3) — Repeated argument binding into shared DATA, including an expected type-admission failure. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__011_repeated_argument_binding.lm3).
- [012_code_local_and_raw_record.lm3](../docs/spec/examples/data_frames/012_code_local_and_raw_record.lm3) — An explicit path reads the source CODE record independently of the frame’s local value. [Documentation copy](../docs/spec/examples/data_frames/doc_examples/src/data_frames__012_code_local_and_raw_record.lm3).

<a id="dynamic-binding"></a>
## Lexical and dynamic binding

Obtaining arguments from available frames, choosing a source and checking write permission.

[Description and expected results (Russian)](../docs/spec/examples/dynamic_binding/README.md).

- [001_typed_own.lm3](../docs/spec/examples/dynamic_binding/001_typed_own.lm3) — A typed dynamic input receives a value while retaining its own place. [Documentation copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__001_typed_own.lm3).
- [002_computed_formal.lm3](../docs/spec/examples/dynamic_binding/002_computed_formal.lm3) — A dynamic input without an explicit type obtains its type and value from the selected source. [Documentation copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__002_computed_formal.lm3).
- [003_computed_local.lm3](../docs/spec/examples/dynamic_binding/003_computed_local.lm3) — A dynamic declaration in CODE creates a local variable. [Documentation copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__003_computed_local.lm3).
- [004_external_place.lm3](../docs/spec/examples/dynamic_binding/004_external_place.lm3) — Direct dynamic writing to the caller’s place with `dynamic` on both the receiving and source declarations. [Documentation copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__004_external_place.lm3).
- [005_lexical_and_default.lm3](../docs/spec/examples/dynamic_binding/005_lexical_and_default.lm3) — Lexical binding, an existing initial value and explicit-argument priority. [Documentation copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__005_lexical_and_default.lm3).
- [006_unmarked_missing.lm3](../docs/spec/examples/dynamic_binding/006_unmarked_missing.lm3) — Expected error: a caller’s local does not fill an ordinary input without dynamic. [Documentation copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__006_unmarked_missing.lm3).
- [007_source_write_permission.lm3](../docs/spec/examples/dynamic_binding/007_source_write_permission.lm3) — Reading an ordinary source is allowed; a direct dynamic write to it must fail. [Documentation copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__007_source_write_permission.lm3).
- [008_frame_value_binding.lm3](../docs/spec/examples/dynamic_binding/008_frame_value_binding.lm3) — Implicit and explicit argument passage read the frame value; shared DATA permits an omitted argument. [Documentation copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__008_frame_value_binding.lm3).
- [009_uninit_graph_write_rejected.lm3](../docs/spec/examples/dynamic_binding/009_uninit_graph_write_rejected.lm3) — Expected error: assigning a frame value does not initialize the source graph record. [Documentation copy](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__009_uninit_graph_write_rejected.lm3).

<a id="assignment-forms"></a>
## Assignment and updates to places

Scalar variables, references, arrays, rotations and overlapping regions.

[Description and expected results (Russian)](../docs/spec/examples/assignment_forms/README.md).

- [001_scalar_place.lm3](../docs/spec/examples/assignment_forms/001_scalar_place.lm3) — Scalar `:=` updates an existing variable. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__001_scalar_place.lm3).
- [002_reference_rebinding.lm3](../docs/spec/examples/assignment_forms/002_reference_rebinding.lm3) — Assignment changes the address stored in a reference variable. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__002_reference_rebinding.lm3).
- [003_element_assignment_identity.lm3](../docs/spec/examples/assignment_forms/003_element_assignment_identity.lm3) — Elementwise assignment preserves the destination array and existing references to it. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__003_element_assignment_identity.lm3).
- [004_place_rotation.lm3](../docs/spec/examples/assignment_forms/004_place_rotation.lm3) — Rotating three variables after reading their original values. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__004_place_rotation.lm3).
- [005_scalar_fill.lm3](../docs/spec/examples/assignment_forms/005_scalar_fill.lm3) — Broadcasting the one-element array `[7]` over a slice with `.:`. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__005_scalar_fill.lm3).
- [006_compound_updates.lm3](../docs/spec/examples/assignment_forms/006_compound_updates.lm3) — `+=` updates a scalar and array elements. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__006_compound_updates.lm3).
- [007_overlap_shift.lm3](../docs/spec/examples/assignment_forms/007_overlap_shift.lm3) — Shifting values right when source and destination overlap. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__007_overlap_shift.lm3).
- [008_reverse_places.lm3](../docs/spec/examples/assignment_forms/008_reverse_places.lm3) — Writing to places in reverse order after retaining source values. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__008_reverse_places.lm3).
- [009_returned_array.lm3](../docs/spec/examples/assignment_forms/009_returned_array.lm3) — Assigning elements of an array returned by a call. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__009_returned_array.lm3).
- [010_sibling_groups.lm3](../docs/spec/examples/assignment_forms/010_sibling_groups.lm3) — Three sibling groups are passed as three structural values. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__010_sibling_groups.lm3).
- [011_conditional_rhs.lm3](../docs/spec/examples/assignment_forms/011_conditional_rhs.lm3) — The right-hand side selects an array or a scalar fill value. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__011_conditional_rhs.lm3).
- [012_fused_assignment.lm3](../docs/spec/examples/assignment_forms/012_fused_assignment.lm3) — Assigning a fresh result of fused elementwise evaluation. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__012_fused_assignment.lm3).
- [013_comparison_is_not_assignment.lm3](../docs/spec/examples/assignment_forms/013_comparison_is_not_assignment.lm3) — `=` compares values; `:=` writes a new value. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__013_comparison_is_not_assignment.lm3).
- [017_nested_places.lm3](../docs/spec/examples/assignment_forms/017_nested_places.lm3) — Writing reference elements and separately rebinding a pointer. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__017_nested_places.lm3).
- [018_dynamic_depth.lm3](../docs/spec/examples/assignment_forms/018_dynamic_depth.lm3) — An evaluated traversal depth and a scalar multiplier. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__018_dynamic_depth.lm3).
- [021_flat_row_places.lm3](../docs/spec/examples/assignment_forms/021_flat_row_places.lm3) — Rows of a flat matrix serve as destination regions. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__021_flat_row_places.lm3).
- [022_flat_fused_places.lm3](../docs/spec/examples/assignment_forms/022_flat_fused_places.lm3) — A fresh elementwise result is assigned to a flat matrix. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__022_flat_fused_places.lm3).

### Expected errors

- [014_shape_mismatch.lm3](../docs/spec/examples/assignment_forms/negative/014_shape_mismatch.lm3) — Incompatible shapes: a one-element array does not become a scalar. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__014_shape_mismatch.lm3).
- [015_admission_before_writes.lm3](../docs/spec/examples/assignment_forms/negative/015_admission_before_writes.lm3) — An inadmissible second element must stop assignment before any write. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__015_admission_before_writes.lm3).
- [016_fuse_contraction.lm3](../docs/spec/examples/assignment_forms/negative/016_fuse_contraction.lm3) — Fusing passes does not turn matrix contraction into elementwise multiplication. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__016_fuse_contraction.lm3).
- [019_frame_mismatch.lm3](../docs/spec/examples/assignment_forms/negative/019_frame_mismatch.lm3) — Outer input dimensions differ at depth=1. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__019_depth_mismatch.lm3).
- [020_excess_depth.lm3](../docs/spec/examples/assignment_forms/negative/020_excess_depth.lm3) — Traversal depth exceeds the input array’s rank. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__020_excess_depth.lm3).
- [023_broadcast_mismatch.lm3](../docs/spec/examples/assignment_forms/negative/023_broadcast_mismatch.lm3) — The right-hand shape is incompatible with the destination slice. [Documentation copy](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__023_scalar_to_row.lm3).

<a id="array-storage"></a>
## Arrays: storage, shape and initialization

Flat element storage, coordinates, nested initializers and the distinction between a type and an instance.

[Description and expected results (Russian)](../docs/spec/examples/array_storage/README.md).

- [001_flat_and_coordinates.lm3](../docs/spec/examples/array_storage/001_flat_and_coordinates.lm3) — Flat indices and coordinates read elements of the same array. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__001_flat_and_coordinates.lm3).
- [002_same_place.lm3](../docs/spec/examples/array_storage/002_same_place.lm3) — A flat-index write is visible through the same element’s coordinates. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__002_same_place.lm3).
- [003_inline_whole_value.lm3](../docs/spec/examples/array_storage/003_inline_whole_value.lm3) — An array retained as one whole element, and a present empty array. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__003_inline_whole_value.lm3).
- [004_ordinary_structure_paths.lm3](../docs/spec/examples/array_storage/004_ordinary_structure_paths.lm3) — Named Structure paths and access to pointer storage. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__004_ordinary_structure_paths.lm3).
- [005_axis_depth.lm3](../docs/spec/examples/array_storage/005_axis_depth.lm3) — Traversing logical axes preserves the shape of a flat-stored array. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__005_axis_depth.lm3).
- [006_rectangular_initializers.lm3](../docs/spec/examples/array_storage/006_rectangular_initializers.lm3) — Different rectangular initializer forms produce the same flat data. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__006_rectangular_initializers.lm3).
- [009_data_structure_groups.lm3](../docs/spec/examples/array_storage/009_data_structure_groups.lm3) — Ordinary DATA groups can have different lengths. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__009_data_structure_groups.lm3).
- [012_flatten_rank1.lm3](../docs/spec/examples/array_storage/012_flatten_rank1.lm3) — Initializer groups expand into a rank-1 array’s element stream. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__012_flatten_rank1.lm3).
- [014_flat_lines_width3.lm3](../docs/spec/examples/array_storage/014_flat_lines_width3.lm3) — Twelve elements form rows of width three. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__014_flat_lines_width3.lm3).
- [016_nested_rank3.lm3](../docs/spec/examples/array_storage/016_nested_rank3.lm3) — A fully nested initializer for a 4×2×2 array. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__016_nested_rank3.lm3).
- [017_partial_rank3.lm3](../docs/spec/examples/array_storage/017_partial_rank3.lm3) — A partially nested initializer for a rank-3 array. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__017_partial_rank3.lm3).
- [020_mixed_nesting_depth.lm3](../docs/spec/examples/array_storage/020_mixed_nesting_depth.lm3) — Full and partial nesting in different groups of one initializer. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__020_mixed_nesting_depth.lm3).
- [021_declaration_and_array_copy.lm3](../docs/spec/examples/array_storage/021_declaration_and_array_copy.lm3) — A declaration creates an instance; assignment copies elements into an existing destination. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__021_declaration_and_array_copy.lm3).
- [022_pointer_assignment_dispatch.lm3](../docs/spec/examples/array_storage/022_pointer_assignment_dispatch.lm3) — Assignment through a pointer distinguishes an array, another pointer and a numeric address. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__022_pointer_assignment_dispatch.lm3).
- [023_pointer_target_type_only.lm3](../docs/spec/examples/array_storage/023_pointer_target_type_only.lm3) — A pointer’s target type describes an Array without creating an array instance. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__023_pointer_target_type_only.lm3).

### Expected errors

- [007_unequal_semicolon_rows.lm3](../docs/spec/examples/array_storage/negative/007_unequal_semicolon_rows.lm3) — Semicolon-separated rows have unequal lengths. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__007_unequal_semicolon_rows.lm3).
- [008_unequal_grouped_rows.lm3](../docs/spec/examples/array_storage/negative/008_unequal_grouped_rows.lm3) — Explicitly grouped rows have unequal lengths. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__008_unequal_grouped_rows.lm3).
- [010_unequal_three_three_four.lm3](../docs/spec/examples/array_storage/negative/010_unequal_three_three_four.lm3) — Rows of lengths 3, 3 and 4 do not form a rectangular typed array. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__010_unequal_three_three_four.lm3).
- [011_ragged_rank2.lm3](../docs/spec/examples/array_storage/negative/011_ragged_rank2.lm3) — Ragged nested groups are incompatible with a rank-2 array. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__011_ragged_rank2.lm3).
- [013_explicit_wrong_width.lm3](../docs/spec/examples/array_storage/negative/013_explicit_wrong_width.lm3) — A group length differs from the declared axis width. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__013_explicit_wrong_width.lm3).
- [015_flat_lines_width5.lm3](../docs/spec/examples/array_storage/negative/015_flat_lines_width5.lm3) — Twelve elements cannot form rows of width five. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__015_flat_lines_width5.lm3).
- [018_partial_wrong_layer.lm3](../docs/spec/examples/array_storage/negative/018_partial_wrong_layer.lm3) — The total length fits, but individual groups do not match the layer dimensions. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__018_partial_wrong_layer.lm3).
- [019_explicit_groups_override_total.lm3](../docs/spec/examples/array_storage/negative/019_explicit_groups_override_total.lm3) — Explicit group boundaries must match the shape regardless of total length. [Documentation copy](../docs/spec/examples/array_storage/doc_examples/src/array_storage__019_explicit_groups_override_total.lm3).

<a id="array-expressions"></a>
## Array and matrix expressions

Matrix operations, elementwise evaluation and traversal depth.

[Description and expected results (Russian)](../docs/spec/examples/array_expressions/README.md).

- [matrix_and_elementwise.lm3](../docs/spec/examples/array_expressions/matrix_and_elementwise.lm3) — Matrix multiplication and elementwise evaluation with compatible inputs. [Documentation copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__001_matrix_and_elementwise.lm3).
- [fused_update.lm3](../docs/spec/examples/array_expressions/fused_update.lm3) — A fresh elementwise result, subsequent assignment and lazy branch selection. [Documentation copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__002_fused_update.lm3).
- [place_rotation.lm3](../docs/spec/examples/array_expressions/place_rotation.lm3) — Retaining values before rotating existing variables. [Documentation copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__003_place_rotation.lm3).
- [flat_depth.lm3](../docs/spec/examples/array_expressions/flat_depth.lm3) — Processing a whole matrix, rows or individual scalar elements. [Documentation copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__004_flat_depth.lm3).
- [inline_array_chains.lm3](../docs/spec/examples/array_expressions/inline_array_chains.lm3) — Inline array groups in numeric and matrix expressions. [Documentation copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__005_inline_array_chains.lm3).
- [integer_matrix_power.lm3](../docs/spec/examples/array_expressions/integer_matrix_power.lm3) — Integer matrix powers, negative exponents and an empty matrix. [Documentation copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__007_integer_matrix_power.lm3).
- [matrix_bridge_models.lm3](../docs/spec/examples/array_expressions/matrix_bridge_models.lm3) — Representations for reverse views, complex matrices and sparse matrices. [Documentation copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__008_matrix_bridge_models.lm3).

### Expected errors

- [inline_singleton_mismatch.lm3](../docs/spec/examples/array_expressions/negative/inline_singleton_mismatch.lm3) — The one-element wrapper `[arr2]` is incompatible in addition with the left array of length 2. [Documentation copy](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__006_inline_singleton_mismatch.lm3).

<a id="expression-slices"></a>
## Conditional expressions and slices

Conditional branch selection, slice bounds and reading a source before writing.

[Description and expected results (Russian)](../docs/spec/examples/expression_slices/README.md).

- [001_author_slices.lm3](../docs/spec/examples/expression_slices/001_author_slices.lm3) — Slices with steps, reverse direction and different bounds. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__001_author_slices.lm3).
- [002_slice_omission.lm3](../docs/spec/examples/expression_slices/002_slice_omission.lm3) — Omitted slice bounds and an empty result. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__002_slice_omission.lm3).
- [003_lazy_conditional.lm3](../docs/spec/examples/expression_slices/003_lazy_conditional.lm3) — An unselected failing branch is not called. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__003_lazy_conditional.lm3).
- [004_conditional_receiver.lm3](../docs/spec/examples/expression_slices/004_conditional_receiver.lm3) — The same laziness in an explicit call to `?:`. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__004_conditional_receiver.lm3).
- [005_overlap_reverse.lm3](../docs/spec/examples/expression_slices/005_overlap_reverse.lm3) — Reversing an array when source and destination overlap. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__005_overlap_reverse.lm3).
- [006_group_rotation.lm3](../docs/spec/examples/expression_slices/006_group_rotation.lm3) — Cyclic rotation of three variables. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__006_group_rotation.lm3).
- [007_pointer_neighbor.lm3](../docs/spec/examples/expression_slices/007_pointer_neighbor.lm3) — Reading a neighboring element through pointer arithmetic in L2. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__007_pointer_neighbor.lm3).
- [008_nested_conditional.lm3](../docs/spec/examples/expression_slices/008_nested_conditional.lm3) — Nested selection among three values. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__008_nested_conditional.lm3).
- [009_conditional_bound.lm3](../docs/spec/examples/expression_slices/009_conditional_bound.lm3) — A conditional expression supplies a slice bound. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__009_conditional_bound.lm3).
- [010_slice_zero_step.lm3](../docs/spec/examples/expression_slices/010_slice_zero_step.lm3) — Expected `SequenceStep` failure: the slice step is zero. [Documentation copy](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__010_slice_zero_step.lm3).

<a id="lmx-expression-revision"></a>
## Group boundaries and operator forms

Named and computed references to data groups, and operator sides.

[Description and expected results (Russian)](../docs/spec/examples/lmx_expression_revision/README.md).

- [001_static_expansion.lm3](../docs/spec/examples/lmx_expression_revision/001_static_expansion.lm3) — A named data group retains its boundary as the right operand of multiplication.
- [002_computed_expansion.lm3](../docs/spec/examples/lmx_expression_revision/002_computed_expansion.lm3) — A group returned by a call retains its boundary; the producer runs once.
- [003_operator_sides.lm3](../docs/spec/examples/lmx_expression_revision/003_operator_sides.lm3) — Infix, prefix and suffix forms receive their declared sides.

<a id="operator-depth"></a>
## Elementwise traversal depth

The depth input, its evaluation and its use in ordinary or operator calls.

[Description and expected results (Russian)](../docs/spec/examples/operator_depth/README.md).

- [001_nested_values.lm3](../docs/spec/examples/operator_depth/001_nested_values.lm3) — Maximum-depth traversal of a matrix with a scalar right argument. [Documentation copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__001_nested_values.lm3).
- [002_assignment_levels.lm3](../docs/spec/examples/operator_depth/002_assignment_levels.lm3) — A group rotation followed by an update to one variable. [Documentation copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__002_assignment_levels.lm3).
- [003_custom_dynamic_depth.lm3](../docs/spec/examples/operator_depth/003_custom_dynamic_depth.lm3) — Custom infix and prefix operators receive an evaluated depth once. [Documentation copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__003_custom_dynamic_depth.lm3).
- [004_receiver_depth.lm3](../docs/spec/examples/operator_depth/004_receiver_depth.lm3) — An explicit call to `+` receives a named depth argument. [Documentation copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__004_receiver_depth.lm3).
- [005_lazy_depth.lm3](../docs/spec/examples/operator_depth/005_lazy_depth.lm3) — An unselected branch does not evaluate its depth expression. [Documentation copy](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__005_lazy_depth.lm3).

<a id="catch"></a>
## Failure handling

- [catch_shared_handlers.lmx](../docs/spec/examples/catch_shared_handlers.lmx) — shared DATA of `catch` handlers, ordinary calls to nested methods and delivery of different failures.

<a id="external-operators"></a>
## Operators using external libraries

- [Production planning with GNU GLPK (Russian)](../docs/spec/examples/external_gpl_operators/README.md#план-производства-через-gnu-glpk) — an operator receives constraints, resource amounts, variable types and a time limit in one argument group.
- [Minimum network cut with igraph (Russian)](../docs/spec/examples/external_gpl_operators/README.md#минимальный-разрез-сети-через-igraph) — an operator receives vertices by name or number and edge capacities.
- [run.py on GitHub](https://github.com/michael0xf/LMX/blob/main/docs/spec/examples/external_gpl_operators/run.py) — a runnable Python example: the shared expression grouper calls native GLPK and igraph. See the [README (Russian)](../docs/spec/examples/external_gpl_operators/README.md#воспроизведение) for dependencies.
