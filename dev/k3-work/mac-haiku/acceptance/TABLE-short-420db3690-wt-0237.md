# Acceptance cases with expected exit 0, through the interpreter

The cases: all the 103 rows of `/private/tmp/claude-501/s/431164140249/scratchpad/short-rows-420db3690-wt.tsv`; the expected exits there are the translator's, the outcome written is the interpreter's. The rows are those of the acceptance table at main 420db3690.
The kernel: main at `420db3690`; generation 3 is built by `dev/k3-work/mac-sonnet/interpreter_generations.sh` from that commit's lmx-dev/kernel-3 with the files of mac-sonnet's folder laid over it, and the wrapper `acceptance_run.lm2` by `build_wrapper.sh` with that generation. Each case is prepared by that commit's `tools/lmx_dev/prepare_case.sh`.
Each process gets quintuples: case, recipe, sources, program, entry; each case in its own arena. A case open when its process ends is a crash; one that passes 20 s is a hang, the process is killed, and the next process starts from the next case.
A value is known where the state of the returned StaticValue is `Static\states\known` (1; none is 0, undefined is 2). The number is the value the method returns; the acceptance compares the native's exit status, so a value that is a multiple of 256 would be the same there and `different` here.
The graph of a case is the kernel of generation 3 and the case's sources as ONE graph (the recipe the preparer writes: components kernel with program test, or kernel and test); the entry is found in it by its names.
A refusal of a call names the call that the case shows (call_names.py): the first call of the entry's text that names nothing in the program, then the other such calls in brackets; a C function (c.name) names nothing. The text is read, not the run's trace.
Processes: 1. Run time: 217 s.

## Counts

- same: 103
- note: 0
- different: 0
- crash: 0
- hang: 0
- not-run: 0
- total: 103

## Note words, by count

- none

## Not-run reasons, by count

- none

## Processes

- process 000-01: 103 cases begun, ended by exit 0

## Rows

| case | entry | outcome | words or value |
| --- | --- | --- | --- |
| array_block_copy | `ArrayBlockCopy\run` | same | `0` |
| array_declared_from_array | `ArrayDeclaredFromArray\run` | same | `0` |
| array_fill | `ArrayFill\run` | same | `0` |
| array_flat_six | `ArrayFlatSix\run` | same | `0` |
| array_resized | `ArrayResized\run` | same | `0` |
| array_run_length_same | `ArrayRunLengthSame\run` | same | `0` |
| c_words | `CWords\run` | same | `0` |
| catch_after_call | `CatchAfterCall\run` | same | `0` |
| catch_after_call_control | `CatchAfterCallControl\run` | same | `0` |
| catch_before_call | `CatchBeforeCall\run` | same | `0` |
| catch_before_call_control | `CatchBeforeCallControl\run` | same | `0` |
| catch_break | `CatchBreak\run` | same | `0` |
| catch_break_control | `CatchBreak\run` | same | `0` |
| catch_nested_blocks | `CatchNestedBlocks\run` | same | `0` |
| catch_nested_blocks_control | `CatchNestedBlocks\run` | same | `0` |
| catch_rethrow | `CatchRethrow\run` | same | `0` |
| catch_rethrow_control | `CatchRethrow\run` | same | `0` |
| choose_uint_or_ulong | `ChooseUintOrUlong\run` | same | `0` |
| computed_default | `ComputedDefault\run` | same | `0` |
| control_calls_family | `ControlCalls\run` | same | `0` |
| deep_pointer | `DeepPointer\run` | same | `0` |
| dl_07_dyn_longer | `DeclDynLonger\run` | same | `0` |
| dl_08_dyn_shorter | `DeclDynShorter\run` | same | `0` |
| dl_09_dyn_empty | `DeclDynEmpty\run` | same | `0` |
| dl_17_dyn_assign_two | `DeclDynAssignTwo\run` | same | `0` |
| dl_18_dyn_assign_five | `DeclDynAssignFive\run` | same | `0` |
| endturn_deep | `EndturnDeep\run` | same | `0` |
| endturn_past_catch | `EndturnPastCatch\run` | same | `0` |
| fold_bases | `FoldBases\run` | same | `0` |
| folded_field | `FoldedField\run` | same | `0` |
| holder_field | `HolderField\run` | same | `0` |
| immutable_read | `ImmutableRead\run` | same | `0` |
| layout_scalar | `LayoutScalar\run` | same | `0` |
| left_out_from_frame | `LeftOutFromFrame\run` | same | `0` |
| left_out_unread | `LeftOutUnread\run` | same | `0` |
| local_array_init | `LocalArrayInit\run` | same | `0` |
| losses_return_input | `LossesReturnInput\run` | same | `0` |
| losses_return_local | `LossesReturnLocal\run` | same | `0` |
| modified_name | `ModifiedName\run` | same | `0` |
| modified_row_direct | `ModifiedRowDirect\run` | same | `0` |
| nested_same_name | `NestedSameName\run` | same | `0` |
| number_in_record | `NumberInRecord\run` | same | `0` |
| occurrences | `Occurrences\run` | same | `0` |
| omitted_under_shadow | `ProbeOmittedUnderShadow\run` | same | `0` |
| pointer_field | `PointerField\run` | same | `0` |
| pointer_field_zero | `PointerFieldZero\run` | same | `0` |
| pointer_model | `PointerModel\run` | same | `0` |
| pointer_return | `PointerReturn\run` | same | `0` |
| prefix_address_path | `PrefixAddressPath\run` | same | `0` |
| returned_local | `ReturnedLocalCheck\check\run` | same | `0` |
| routed_actuals | `RoutedActuals\run` | same | `0` |
| routed_places | `RoutedPlaces\run` | same | `0` |
| shape_input | `ShapeInput\run` | same | `0` |
| signature_aliases | `SignatureAliases\run` | same | `0` |
| sized_literals | `SizedLiterals\run` | same | `0` |
| step_names_modifier | `StepNamesModifier\run` | same | `0` |
| stored_no_operand | `StoredMissing\run` | same | `0` |
| test_data_group | `CheckData\run` | same | `0` |
| test_uncalled | `CheckStored\run` | same | `0` |
| throws_chain | `ThrowsChain\run` | same | `0` |
| throws_depth | `ThrowsDepth\run` | same | `0` |
| throws_depth_control | `ThrowsDepth\run` | same | `0` |
| throws_in_argument | `ThrowsInArgument\run` | same | `0` |
| throws_in_argument_control | `ThrowsInArgumentControl\run` | same | `0` |
| throws_in_condition | `ThrowsInCondition\run` | same | `0` |
| throws_in_condition_control | `ThrowsInConditionControl\run` | same | `0` |
| throws_in_sum | `ThrowsInSum\run` | same | `0` |
| throws_in_sum_control | `ThrowsInSumControl\run` | same | `0` |
| throws_in_two | `ThrowsInTwo\run` | same | `0` |
| throws_in_two_control | `ThrowsInTwoControl\run` | same | `0` |
| throws_value | `ThrowsValue\run` | same | `0` |
| throws_value_before_exit | `ThrowsValueBeforeExit\run` | same | `0` |
| throws_value_before_exit_control | `ThrowsValueBeforeExitControl\run` | same | `0` |
| throws_value_control | `ThrowsValueControl\run` | same | `0` |
| throws_value_depth | `ThrowsValueDepth\run` | same | `0` |
| throws_value_depth_control | `ThrowsValueDepthControl\run` | same | `0` |
| throws_value_rethrow | `ThrowsValueRethrow\run` | same | `0` |
| throws_value_rethrow_control | `ThrowsValueRethrowControl\run` | same | `0` |
| throws_value_rethrow_control_nested | `NestedThrowsValueRethrowControl\run` | same | `0` |
| throws_value_rethrow_nested | `NestedThrowsValueRethrow\run` | same | `0` |
| throws_value_shared | `ThrowsValueShared\run` | same | `0` |
| throws_value_shared_control | `ThrowsValueSharedControl\run` | same | `0` |
| throws_value_taken | `ThrowsValueTaken\run` | same | `0` |
| throws_value_taken_control | `ThrowsValueTakenControl\run` | same | `0` |
| throws_value_two | `ThrowsValueTwo\run` | same | `0` |
| throws_value_two_control | `ThrowsValueTwoControl\run` | same | `0` |
| throws_values | `ThrowsValues\run` | same | `0` |
| type_word_names | `TypeWordNames\run` | same | `0` |
| unread_default | `UnreadDefault\run` | same | `0` |
| unset_locals_63 | `UnsetLocals63\run` | same | `0` |
| unset_locals_64 | `UnsetLocals64\run` | same | `0` |
| unset_locals_65 | `UnsetLocals65\run` | same | `0` |
| unset_locals_96 | `UnsetLocals96\run` | same | `0` |
| unset_shadowed | `UnsetShadowed\run` | same | `0` |
| unset_void_written | `VoidWritesFirst\run` | same | `0` |
| valued_path_read | `ValuedPathRead\run` | same | `0` |
| walk_v3_hand9 | `WalkV3Hand9\run` | same | `0` |
| walk_v3_p1_decl_paren | `WalkV3P1DeclParen\run` | same | `0` |
| walk_v3_p5_slots | `WalkV3P5Slots\run` | same | `0` |
| walk_v3_refused_p2_pointer | `WalkV3RefusedP2Pointer\run` | same | `0` |
| walk_v3_s1 | `WalkV3Check1\run` | same | `0` |
| walk_v3_s2 | `WalkV3Check2\run` | same | `0` |
| walk_v3_s3 | `WalkV3Check3\run` | same | `0` |

## Wrong values in this run: 0

Kernel: the commit 420db3690. Interpreter: wt, mac-sonnet's kernel-3 folder with the checksum d8659d59244d622f. The seed/linux is that of a7bdfaeef. main отличается строкой system_end, задумано; счёт с SKIP_MAIN=1.

none

## Counts beside the last whole table

| outcome | this run | last whole table, the same rows |
|---|---|---|
| same | 103 | 102 |
| note | 0 | 0 |
| different | 0 | 1 |
| crash | 0 | 0 |
| hang | 0 | 0 |
| not-run | 0 | 0 |
