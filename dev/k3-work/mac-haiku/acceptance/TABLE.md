# Acceptance cases with expected exit 0, through the interpreter

The cases: the 214 rows of `tools/lmx_dev/acceptance_cases.tsv` whose expected exit is 0.
The wrapper: `dev/k3-work/mac-haiku/acceptance/acceptance_run.lm2`, built by `build_wrapper.sh` with generation 3 of `dev/k3-work/mac-sonnet/interpreter_generations.sh` (texts `f1d382f05` and mac-sonnet's files).
The outcomes are classified again from the output saved in RUNS by the run; no case was run again.
A value is known where the state of the returned StaticValue is `Static\states\known` (1; none is 0, undefined is 2). The number is the value the method returns; the acceptance compares the native's exit status, so a value that is a multiple of 256 would be the same there and `different` here.
The graph of a case is its case file alone (the wrapper reads no other file): a call of a method outside it is refused with the interpreter's words.
Processes: 1.

## Counts

- same: 40
- note: 174
- different: 0
- crash: 0
- hang: 0
- not-run: 0
- total: 214

## Note words, by count

- 97 x `a call of what is not one method of the program is not interpreted yet`
- 34 x `a place of this TYPE is not interpreted yet`
- 8 x `a path that names no one value is not interpreted yet`
- 7 x `an input with no value is not interpreted yet`
- 6 x `an operation of this sign is not interpreted yet`
- 4 x `a write to what is no place of an activation is not interpreted yet`
- 3 x `a floating value returned where an integer is due is not interpreted yet`
- 3 x `a path whose Structure is not found is not interpreted yet`
- 2 x `a name that no place of the method has is not interpreted yet`
- 2 x `a pointer place takes a pointer of its TYPE or 0`
- 2 x `an address of this form is not interpreted yet`
- 1 x `a cast to this TYPE is not interpreted yet`
- 1 x `a group of several expressions has no one value`
- 1 x `a method that ends without return: is not interpreted yet`
- 1 x `a method whose group describes no integer result is not interpreted yet`
- 1 x `a path of one step is not interpreted yet`
- 1 x `a value that is no number is not interpreted yet`

## Not-run reasons, by count

- none

## Processes

- process 1: 214 cases begun, ended by exit not recorded in the saved output

## Rows

| case | entry | outcome | words or value |
| --- | --- | --- | --- |
| array_commit | `ArrayCommitCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| array_snapshot | `ArraySnapshotCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| array_snapshot_oom | `ArraySnapshotOOMCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| array_snapshot_reason | `ArraySnapshotReasonCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| arrays | `ArrayCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| base | `DraftChecks\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| branch_copy | `BranchCopy\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| builder_pair | `BuilderPairCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| callback | `CallbackCheck\check\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| child | `ChildCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| collect_current | `CollectCurrentCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| collision_assertions | `CollisionAssertions\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| control_calls_c23 | `ControlCalls\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| control_calls_c24 | `ControlCalls\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| conversions | `ConversionCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| copy_address | `CopyAddressCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| definition_collision_check | `DefinitionCollisionCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| deliver_letter | `DeliverLetterCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| disabled_places | `DisabledPlaces\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| doc_examples | `DocExamplesCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| enter_probe | `EnterProbe\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| executor | `ExecutorCheck\R0` | note | `a call of what is not one method of the program is not interpreted yet` |
| executor_close_deferred | `ExecutorCheck\watchdog\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| executor_mail | `ExecutorMailCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| extents | `ExtentsCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| float_midpoint | `FloatMidpointCheck\all\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| float_printer | `FloatPrinterCheck\all\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| fold | `FoldCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| fold_random | `FoldRandomCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| forms | `FormsCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| graph_tables | `GraphTablesCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| graph_tool_types | `GraphToolTypes\check` | note | `a call of what is not one method of the program is not interpreted yet` |
| held_bytes | `HeldBytesCheck\all\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| interpreter_check | `InterpreterCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| interpreter_random_s1 | `InterpreterRandomCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| interpreter_random_s2 | `InterpreterRandomCheck2\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| interpreter_random_s3 | `InterpreterRandomCheck3\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| join_index | `JoinIndexCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| kernel_lines | `KernelLinesCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_emit_decl | `L1EmitDeclCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_emit_expr | `L1EmitExprCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_emit_fn | `L1EmitFnCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_emit_header | `L1EmitHeaderCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_emit_stmt | `L1EmitStmtCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_graph | `L1GraphCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_platform | `L1PlatformCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_receivers | `L1ReceiversCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_state | `L1StateCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_text | `L1TextCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_two_routes | `L1TwoRoutes\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_unit | `L1UnitCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| lexer | `LexerCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| literal_typed | `LiteralTypedCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| losses | `Losses\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| losses_return_element | `LossesReturnElement\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| losses_type_groups | `LossesTypeGroups\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| mail | `MailCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| mark_byte | `MarkByteCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| memory | `MemoryCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| name_identity | `NameIdentityCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| names | `NamesCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| names_index | `NamesIndexCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| numbers_pairs | `NumbersPairsCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| ownership | `OwnershipCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| p0_right_tail | `P0RightTailCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| p0_square_terminal | `P0SquareTerminalCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| pair | `Pair\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| parser_parallel | `ParserParallel\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| parser_random | `ParserRandomCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| parser_service | `ParserServiceCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| parser_set | `ParserSetCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| parser_stream | `ParserStreamCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| places_graph | `PlacesGraphCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| platform_file | `PlatformFileCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| pointer_family | `PointerFamily\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| printer | `PrinterCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| prototype_result | `PrototypeResult\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| reader_check | `ReaderCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| recipe | `RecipeCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| repair_graph | `RepairGraphCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| returned_cell | `ReturnedCellCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| running | `RunningCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| running_message | `RunningMessageCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| service_text | `ServiceTextCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| signs_table | `SignsTable\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| splice_check | `SpliceCheck\check\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| static_rules | `StaticRulesCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| target_branches | `TargetBranches\check\main` | note | `a call of what is not one method of the program is not interpreted yet` |
| terra_arena_page_index | `TerraArenaPageIndexCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| thread_leave | `ThreadLeaveCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| thread_methods | `ThreadMethodsCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| thread_stack | `ThreadStackCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| types_arenas | `TypesArenas\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| walk_check | `WalkCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| watchdog_deferred | `WatchdogCheck\deferred\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| writer_marks | `WriterMarksCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| zeroed_object | `ZeroedObjectCheck\check\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| index_paths | `IndexPaths\run` | note | `a cast to this TYPE is not interpreted yet` |
| choose_type | `ChooseType\run` | note | `a floating value returned where an integer is due is not interpreted yet` |
| double_family | `DoubleFamily\run` | note | `a floating value returned where an integer is due is not interpreted yet` |
| signed_numbers | `SignedNumbersCheck\check\run` | note | `a floating value returned where an integer is due is not interpreted yet` |
| group_pointer | `GroupPointer\run` | note | `a group of several expressions has no one value` |
| end_without_value | `EndWithoutValue\run` | note | `a method that ends without return: is not interpreted yet` |
| losses_return_local_array | `LossesReturnLocalArray\run` | note | `a method whose group describes no integer result is not interpreted yet` |
| context_type_block | `ContextTypeBlock\run` | note | `a name that no place of the method has is not interpreted yet` |
| places_context | `PlacesContextCheck\run` | note | `a name that no place of the method has is not interpreted yet` |
| lexical_path | `LexicalPath\run` | note | `a path of one step is not interpreted yet` |
| control_calls_family | `ControlCalls\run` | note | `a path that names no one value is not interpreted yet` |
| counted_calls | `CountedCalls\run` | note | `a path that names no one value is not interpreted yet` |
| occurrences | `Occurrences\run` | note | `a path that names no one value is not interpreted yet` |
| struct_occurrence | `StructOccurrence\run` | note | `a path that names no one value is not interpreted yet` |
| walk_v3_hand9 | `WalkV3Hand9\run` | note | `a path that names no one value is not interpreted yet` |
| walk_v3_s1 | `WalkV3Check1\run` | note | `a path that names no one value is not interpreted yet` |
| walk_v3_s2 | `WalkV3Check2\run` | note | `a path that names no one value is not interpreted yet` |
| walk_v3_s3 | `WalkV3Check3\run` | note | `a path that names no one value is not interpreted yet` |
| pointer_deref_field | `PointerDerefField\run` | note | `a path whose Structure is not found is not interpreted yet` |
| prefix_address_path | `PrefixAddressPath\run` | note | `a path whose Structure is not found is not interpreted yet` |
| walk_v3_p1_explicit | `WalkV3P1Explicit\run` | note | `a path whose Structure is not found is not interpreted yet` |
| array_assign | `ArrayAssign\run` | note | `a place of this TYPE is not interpreted yet` |
| array_declared_from_array | `ArrayDeclaredFromArray\run` | note | `a place of this TYPE is not interpreted yet` |
| array_of_model_pointers | `ArrayOfModelPointers\run` | note | `a place of this TYPE is not interpreted yet` |
| array_of_structures | `ArrayOfStructures\run` | note | `a place of this TYPE is not interpreted yet` |
| arrays_family | `ArrayFamily\run` | note | `a place of this TYPE is not interpreted yet` |
| cast_places | `CastPlaces\run` | note | `a place of this TYPE is not interpreted yet` |
| char_array_text | `CharArrayText\run` | note | `a place of this TYPE is not interpreted yet` |
| climbed_parent | `ClimbedParent\run` | note | `a place of this TYPE is not interpreted yet` |
| data_rows | `DataRows\run` | note | `a place of this TYPE is not interpreted yet` |
| default_of_sibling | `DefaultOfSibling\run` | note | `a place of this TYPE is not interpreted yet` |
| element_copy | `ElementCopy\run` | note | `a place of this TYPE is not interpreted yet` |
| enter_array_probe | `EnterArrayProbe\run` | note | `a place of this TYPE is not interpreted yet` |
| layout_alias | `LayoutAlias\run` | note | `a place of this TYPE is not interpreted yet` |
| lmx_places | `LmxPlaces\run` | note | `a place of this TYPE is not interpreted yet` |
| local_array_init | `LocalArrayInit\run` | note | `a place of this TYPE is not interpreted yet` |
| named_through | `NamedThrough\run` | note | `a place of this TYPE is not interpreted yet` |
| number_in_record | `NumberInRecord\run` | note | `a place of this TYPE is not interpreted yet` |
| path_group_address | `PathGroupAddress\run` | note | `a place of this TYPE is not interpreted yet` |
| path_into_literals | `DfltPath\run` | note | `a place of this TYPE is not interpreted yet` |
| physical | `PhysicalCheck\run` | note | `a place of this TYPE is not interpreted yet` |
| pointer_part | `PointerPart\run` | note | `a place of this TYPE is not interpreted yet` |
| return_of_address | `DfltCall\run` | note | `a place of this TYPE is not interpreted yet` |
| squares | `SquaresCheck\run` | note | `a place of this TYPE is not interpreted yet` |
| stack_left | `StackLeftCheck\check\run` | note | `a place of this TYPE is not interpreted yet` |
| thread | `ThreadCheck\run` | note | `a place of this TYPE is not interpreted yet` |
| type_of_name | `TypeOfName\run` | note | `a place of this TYPE is not interpreted yet` |
| view_slots | `ViewSlots\run` | note | `a place of this TYPE is not interpreted yet` |
| walk_random_c1 | `WalkRandomCheck11\run` | note | `a place of this TYPE is not interpreted yet` |
| walk_random_c2 | `WalkRandomCheck12\run` | note | `a place of this TYPE is not interpreted yet` |
| walk_random_c3 | `WalkRandomCheck13\run` | note | `a place of this TYPE is not interpreted yet` |
| walk_random_s1 | `WalkRandomCheck1\run` | note | `a place of this TYPE is not interpreted yet` |
| walk_random_s2 | `WalkRandomCheck2\run` | note | `a place of this TYPE is not interpreted yet` |
| walk_random_s3 | `WalkRandomCheck3\run` | note | `a place of this TYPE is not interpreted yet` |
| walk_v3_p5_slots | `WalkV3P5Slots\run` | note | `a place of this TYPE is not interpreted yet` |
| number_to_pointer | `NumberToPointer\run` | note | `a pointer place takes a pointer of its TYPE or 0` |
| routed_places | `RoutedPlaces\run` | note | `a pointer place takes a pointer of its TYPE or 0` |
| element_list | `ElementList\run` | note | `a value that is no number is not interpreted yet` |
| context_input | `ContextInput\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| group_assign | `GroupAssign\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| group_structure | `GroupStructure\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| path_store | `PathStore\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| losses_return_expression | `LossesReturnExpression\run` | note | `an address of this form is not interpreted yet` |
| returned_value | `ReturnedValueCheck\check\run` | note | `an address of this form is not interpreted yet` |
| absent_places | `AbsentPlacesCheck\run` | note | `an input with no value is not interpreted yet` |
| fold_random_gen | `FoldRandomGen\run` | note | `an input with no value is not interpreted yet` |
| left_out_from_frame | `LeftOutFromFrame\run` | note | `an input with no value is not interpreted yet` |
| left_out_unread | `LeftOutUnread\run` | note | `an input with no value is not interpreted yet` |
| places | `PlacesCheck\run` | note | `an input with no value is not interpreted yet` |
| walk_random_gen | `WalkRandomGen\run1` | note | `an input with no value is not interpreted yet` |
| walk_random_gen3 | `WalkV3Gen\run1` | note | `an input with no value is not interpreted yet` |
| conditional | `Conditional\run` | note | `an operation of this sign is not interpreted yet` |
| family_types | `TypesFamilyVL\run` | note | `an operation of this sign is not interpreted yet` |
| int_family | `IntFamily\run` | note | `an operation of this sign is not interpreted yet` |
| postfix_update | `PostfixUpdate\run` | note | `an operation of this sign is not interpreted yet` |
| throws_propagate | `ThrowsPropagate\run` | note | `an operation of this sign is not interpreted yet` |
| throws_propagate_control | `ThrowsPropagateControl\run` | note | `an operation of this sign is not interpreted yet` |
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
| computed_default | `ComputedDefault\run` | same | `0` |
| deep_pointer | `DeepPointer\run` | same | `0` |
| fold_bases | `FoldBases\run` | same | `0` |
| folded_field | `FoldedField\run` | same | `0` |
| holder_field | `HolderField\run` | same | `0` |
| immutable_read | `ImmutableRead\run` | same | `0` |
| layout_scalar | `LayoutScalar\run` | same | `0` |
| losses_return_input | `LossesReturnInput\run` | same | `0` |
| losses_return_local | `LossesReturnLocal\run` | same | `0` |
| modified_name | `ModifiedName\run` | same | `0` |
| modified_row_direct | `ModifiedRowDirect\run` | same | `0` |
| nested_same_name | `NestedSameName\run` | same | `0` |
| pointer_field | `PointerField\run` | same | `0` |
| pointer_field_zero | `PointerFieldZero\run` | same | `0` |
| pointer_model | `PointerModel\run` | same | `0` |
| pointer_return | `PointerReturn\run` | same | `0` |
| returned_local | `ReturnedLocalCheck\check\run` | same | `0` |
| routed_actuals | `RoutedActuals\run` | same | `0` |
| shape_input | `ShapeInput\run` | same | `0` |
| signature_aliases | `SignatureAliases\run` | same | `0` |
| sized_literals | `SizedLiterals\run` | same | `0` |
| step_names_modifier | `StepNamesModifier\run` | same | `0` |
| stored_no_operand | `StoredMissing\run` | same | `0` |
| test_data_group | `CheckData\run` | same | `0` |
| test_uncalled | `CheckStored\run` | same | `0` |
| throws_depth | `ThrowsDepth\run` | same | `0` |
| throws_depth_control | `ThrowsDepth\run` | same | `0` |
| unread_default | `UnreadDefault\run` | same | `0` |
| walk_v3_p1_decl_paren | `WalkV3P1DeclParen\run` | same | `0` |
