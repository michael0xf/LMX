# Acceptance cases with expected exit 0, through the interpreter

The cases: the 285 rows of `/private/tmp/claude-501/s/431164140249/scratchpad/pin-d91c2a732/tools/lmx_dev/acceptance_cases.tsv` whose expected exit is 0. The rows are those of the acceptance table at main d91c2a732.
The kernel: main at `d91c2a732`; generation 3 is built by `dev/k3-work/mac-sonnet/interpreter_generations.sh` from that commit's lmx-dev/kernel-3 with the files of mac-sonnet's folder laid over it, and the wrapper `acceptance_run.lm2` by `build_wrapper.sh` with that generation. Each case is prepared by that commit's `tools/lmx_dev/prepare_case.sh`.
Each process gets quintuples: case, recipe, sources, program, entry; each case in its own arena. A case open when its process ends is a crash; one that passes 20 s is a hang, the process is killed, and the next process starts from the next case.
A value is known where the state of the returned StaticValue is `Static\states\known` (1; none is 0, undefined is 2). The number is the value the method returns; the acceptance compares the native's exit status, so a value that is a multiple of 256 would be the same there and `different` here.
The graph of a case is the kernel of generation 3 and the case's sources as ONE graph (the recipe the preparer writes: components kernel with program test, or kernel and test); the entry is found in it by its names.
A refusal of a call names the call that the case shows (call_names.py): the first call of the entry's text that names nothing in the program, then the other such calls in brackets; a C function (c.name) names nothing. The text is read, not the run's trace.
Processes: 2. Run time: 1040 s.

## Counts

- same: 89
- note: 195
- different: 0
- crash: 0
- hang: 1
- not-run: 0
- total: 285

## Note words, by count

- 62 x `a sizeof of what is no system TYPE and no pointer is not interpreted yet`
- 19 x `a call of what is not one method of the program is not interpreted yet`
- 18 x `a place of this TYPE is not interpreted yet`
- 14 x `a pointer to what the interpreter holds no record of`
- 9 x `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read`
- 9 x `an operation of this sign is not interpreted yet`
- 8 x `an input with no value is not interpreted yet`
- 6 x `a pointer place takes a pointer of its TYPE or 0`
- 6 x `a write to what is no place of an activation is not interpreted yet`
- 5 x `a declaration of an Array from this value is not interpreted yet`
- 4 x `a name that no place of the method has is not interpreted yet`
- 3 x `a floating value returned where an integer is due is not interpreted yet`
- 3 x `a group of several expressions has no one value`
- 3 x `a path whose Structure is not found is not interpreted yet`
- 3 x `an index of what is no Array of a system TYPE or of pointers is not interpreted yet`
- 2 x `a value that is no number is not interpreted yet`
- 2 x `an address of this form is not interpreted yet`
- 1 x `a call of what is not one method of the program is not interpreted yet: L1Platform\path_is_absolute\run (also: L1Platform\replace_file\run)`
- 1 x `a call of what is not one method of the program is not interpreted yet: TargetBranches\first\run (also: TargetBranches\second\run)`
- 1 x `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read (also: Pair\arena_left_right_rules\equal, ParserStreamCheck\arena_reference_count\from_bytes_to\unescaped, Pair\arena_int_int_size_size\kind, sys.toLmx, Pair\arena_int_lmx\known, Pair\arena_root_failing\shown, Pair\arena_census_size_size_label\kinds)`
- 1 x `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read (also: ReferenceText\reference_cursor\number)`
- 1 x `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read (also: ReferenceText\reference_cursor\number, ReferenceText\written_used_text\add, ReferenceText\written_at_lmx\copy, ReferenceText\arena_type_written_used\spelled)`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.__atomic_fetch_add_8 (also: c.__atomic_store_1)`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.fprintf`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.memcpy (also: c.memset)`
- 1 x `a call of what is not one method of the program is not interpreted yet: c.strtof (also: c.memcmp)`
- 1 x `a call of what is not one method of the program is not interpreted yet: sys.c\zero (also: c.memset, c.memcmp)`
- 1 x `a method that ends without return: is not interpreted yet`
- 1 x `a method whose group describes no integer result is not interpreted yet`
- 1 x `a path of one step is not interpreted yet`
- 1 x `a path that names no one value is not interpreted yet`
- 1 x `a read of a place that holds no value`
- 1 x `an assignment between Arrays of different TYPEs is not interpreted yet`
- 1 x `an assignment between Arrays of several axes of different TYPEs is not interpreted yet`
- 1 x `an assignment to an Array of this form is not interpreted yet`
- 1 x `an operation with no value`

## Not-run reasons, by count

- none

## Processes

- process 000-01: 277 cases begun, ended by killed after 20 s with the case open
- process 000-02: 8 cases begun, ended by exit 0

## Rows

| case | entry | outcome | words or value |
| --- | --- | --- | --- |
| running_answer | `RunningAnswer\run` | hang | `no outcome line within 20 s`; SLOW, not waiting: alone with a 200 s limit it ends in 30 s with `RESULT running_answer value state=1 negative=0 magnitude=0`, the expected 0 (same) |
| control_calls_c23 | `ControlCalls\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| control_calls_c24 | `ControlCalls\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| disabled_places | `DisabledPlaces\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| interpreter_check | `InterpreterCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| interpreter_random_s1 | `InterpreterRandomCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| interpreter_random_s2 | `InterpreterRandomCheck2\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| interpreter_random_s3 | `InterpreterRandomCheck3\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| losses | `Losses\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| losses_return_element | `LossesReturnElement\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| losses_type_groups | `LossesTypeGroups\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| mark_byte | `MarkByteCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| places_graph | `PlacesGraphCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| pointer_family | `PointerFamily\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| splice_check | `SpliceCheck\check\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| squares | `SquaresCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| terra_arena_page_index | `TerraArenaPageIndexCheck\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| walk_random_c1 | `WalkRandomCheck11\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| walk_random_c2 | `WalkRandomCheck12\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| walk_random_c3 | `WalkRandomCheck13\run` | note | `a call of what is not one method of the program is not interpreted yet` |
| l1_platform | `L1PlatformCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: L1Platform\path_is_absolute\run (also: L1Platform\replace_file\run)` |
| target_branches | `TargetBranches\check\main` | note | `a call of what is not one method of the program is not interpreted yet: TargetBranches\first\run (also: TargetBranches\second\run)` |
| doc_examples | `DocExamplesCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read` |
| extents | `ExtentsCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read` |
| kernel_lines | `KernelLinesCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read` |
| lexer | `LexerCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read` |
| pair | `Pair\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read` |
| parser_set | `ParserSetCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read` |
| parser_stream | `ParserStreamCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read` |
| platform_file | `PlatformFileCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read` |
| reader_check | `ReaderCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read` |
| printer | `PrinterCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read (also: Pair\arena_left_right_rules\equal, ParserStreamCheck\arena_reference_count\from_bytes_to\unescaped, Pair\arena_int_int_size_size\kind, sys.toLmx, Pair\arena_int_lmx\known, Pair\arena_root_failing\shown, Pair\arena_census_size_size_label\kinds)` |
| fold | `FoldCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read (also: ReferenceText\reference_cursor\number)` |
| walk_check | `WalkCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: TestFile\root_path_out_count\read (also: ReferenceText\reference_cursor\number, ReferenceText\written_used_text\add, ReferenceText\written_at_lmx\copy, ReferenceText\arena_type_written_used\spelled)` |
| prototype_result | `PrototypeResult\run` | note | `a call of what is not one method of the program is not interpreted yet: c.__atomic_fetch_add_8 (also: c.__atomic_store_1)` |
| writer_marks | `WriterMarksCheck\run` | note | `a call of what is not one method of the program is not interpreted yet: c.fprintf` |
| float_printer | `FloatPrinterCheck\all\run` | note | `a call of what is not one method of the program is not interpreted yet: c.memcpy (also: c.memset)` |
| float_midpoint | `FloatMidpointCheck\all\run` | note | `a call of what is not one method of the program is not interpreted yet: c.strtof (also: c.memcmp)` |
| zeroed_object | `ZeroedObjectCheck\check\run` | note | `a call of what is not one method of the program is not interpreted yet: sys.c\zero (also: c.memset, c.memcmp)` |
| array_assign | `ArrayAssign\run` | note | `a declaration of an Array from this value is not interpreted yet` |
| array_result | `ArrayResult\run` | note | `a declaration of an Array from this value is not interpreted yet` |
| arrays_family | `ArrayFamily\run` | note | `a declaration of an Array from this value is not interpreted yet` |
| char_array_text | `CharArrayText\run` | note | `a declaration of an Array from this value is not interpreted yet` |
| view_slots | `ViewSlots\run` | note | `a declaration of an Array from this value is not interpreted yet` |
| choose_type | `ChooseType\run` | note | `a floating value returned where an integer is due is not interpreted yet` |
| double_family | `DoubleFamily\run` | note | `a floating value returned where an integer is due is not interpreted yet` |
| signed_numbers | `SignedNumbersCheck\check\run` | note | `a floating value returned where an integer is due is not interpreted yet` |
| group_occurrence | `GroupOccurrence\run` | note | `a group of several expressions has no one value` |
| group_occurrence_written | `GroupOccurrenceWritten\run` | note | `a group of several expressions has no one value` |
| group_pointer | `GroupPointer\run` | note | `a group of several expressions has no one value` |
| end_without_value | `EndWithoutValue\run` | note | `a method that ends without return: is not interpreted yet` |
| c_type_result | `CTypeResult\run` | note | `a method whose group describes no integer result is not interpreted yet` |
| context_type_block | `ContextTypeBlock\run` | note | `a name that no place of the method has is not interpreted yet` |
| places_context | `PlacesContextCheck\run` | note | `a name that no place of the method has is not interpreted yet` |
| stack_left | `StackLeftCheck\check\run` | note | `a name that no place of the method has is not interpreted yet` |
| thread_stack | `ThreadStackCheck\run` | note | `a name that no place of the method has is not interpreted yet` |
| lexical_path | `LexicalPath\run` | note | `a path of one step is not interpreted yet` |
| counted_calls | `CountedCalls\run` | note | `a path that names no one value is not interpreted yet` |
| array_of_model_pointers | `ArrayOfModelPointers\run` | note | `a path whose Structure is not found is not interpreted yet` |
| pointer_deref_field | `PointerDerefField\run` | note | `a path whose Structure is not found is not interpreted yet` |
| walk_v3_p1_explicit | `WalkV3P1Explicit\run` | note | `a path whose Structure is not found is not interpreted yet` |
| array_grown | `ArrayGrown\run` | note | `a place of this TYPE is not interpreted yet` |
| array_input | `ArrayInput\run` | note | `a place of this TYPE is not interpreted yet` |
| array_of_structures | `ArrayOfStructures\run` | note | `a place of this TYPE is not interpreted yet` |
| call_result | `CallResult\run` | note | `a place of this TYPE is not interpreted yet` |
| call_result_more | `CallResultMore\run` | note | `a place of this TYPE is not interpreted yet` |
| cast_places | `CastPlaces\run` | note | `a place of this TYPE is not interpreted yet` |
| climbed_parent | `ClimbedParent\run` | note | `a place of this TYPE is not interpreted yet` |
| data_rows | `DataRows\run` | note | `a place of this TYPE is not interpreted yet` |
| element_copy | `ElementCopy\run` | note | `a place of this TYPE is not interpreted yet` |
| group_elements | `GroupElements\run` | note | `a place of this TYPE is not interpreted yet` |
| layout_alias | `LayoutAlias\run` | note | `a place of this TYPE is not interpreted yet` |
| lmx_places | `LmxPlaces\run` | note | `a place of this TYPE is not interpreted yet` |
| named_through | `NamedThrough\run` | note | `a place of this TYPE is not interpreted yet` |
| number_in_record | `NumberInRecord\run` | note | `a place of this TYPE is not interpreted yet` |
| path_group_address | `PathGroupAddress\run` | note | `a place of this TYPE is not interpreted yet` |
| pointer_part | `PointerPart\run` | note | `a place of this TYPE is not interpreted yet` |
| prefix_address_path | `PrefixAddressPath\run` | note | `a place of this TYPE is not interpreted yet` |
| type_of_name | `TypeOfName\run` | note | `a place of this TYPE is not interpreted yet` |
| default_of_sibling | `DefaultOfSibling\run` | note | `a pointer place takes a pointer of its TYPE or 0` |
| losses_return_local_array | `LossesReturnLocalArray\run` | note | `a pointer place takes a pointer of its TYPE or 0` |
| number_to_pointer | `NumberToPointer\run` | note | `a pointer place takes a pointer of its TYPE or 0` |
| path_into_literals | `DfltPath\run` | note | `a pointer place takes a pointer of its TYPE or 0` |
| return_of_address | `DfltCall\run` | note | `a pointer place takes a pointer of its TYPE or 0` |
| routed_places | `RoutedPlaces\run` | note | `a pointer place takes a pointer of its TYPE or 0` |
| branch_copy | `BranchCopy\run` | note | `a pointer to what the interpreter holds no record of` |
| enter_probe | `EnterProbe\run` | note | `a pointer to what the interpreter holds no record of` |
| executor | `ExecutorCheck\R0` | note | `a pointer to what the interpreter holds no record of` |
| executor_close_deferred | `ExecutorCheck\watchdog\run` | note | `a pointer to what the interpreter holds no record of` |
| executor_mail | `ExecutorMailCheck\run` | note | `a pointer to what the interpreter holds no record of` |
| parser_service | `ParserServiceCheck\run` | note | `a pointer to what the interpreter holds no record of` |
| running | `RunningCheck\run` | note | `a pointer to what the interpreter holds no record of` |
| running_continue | `RunningContinue\run` | note | `a pointer to what the interpreter holds no record of` |
| running_endless | `RunningEndless\run` | note | `a pointer to what the interpreter holds no record of` |
| running_nested | `RunningNested\run` | note | `a pointer to what the interpreter holds no record of` |
| running_operation | `RunningOperation\run` | note | `a pointer to what the interpreter holds no record of` |
| service_text | `ServiceTextCheck\run` | note | `a pointer to what the interpreter holds no record of` |
| translate_asked | `TranslateAsked\run` | note | `a pointer to what the interpreter holds no record of` |
| turn_lent | `TurnLentCheck\run` | note | `a pointer to what the interpreter holds no record of` |
| unset_then_written | `UnsetThenWritten\run` | note | `a read of a place that holds no value` |
| array_commit | `ArrayCommitCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| array_snapshot | `ArraySnapshotCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| array_snapshot_reason | `ArraySnapshotReasonCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| arrays | `ArrayCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| base | `DraftChecks\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| builder_continue | `BuilderContinueCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| builder_pair | `BuilderPairCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| callback | `CallbackCheck\check\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| child | `ChildCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| collect_current | `CollectCurrentCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| collision_assertions | `CollisionAssertions\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| conversion_rule | `ConversionRuleCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| conversions | `ConversionCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| copy_address | `CopyAddressCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| definition_collision_check | `DefinitionCollisionCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| deliver_letter | `DeliverLetterCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| fold_random | `FoldRandomCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| forms | `FormsCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| graph_tables | `GraphTablesCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| graph_tool_types | `GraphToolTypes\check` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| held_bytes | `HeldBytesCheck\all\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| index_paths | `IndexPaths\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| join_index | `JoinIndexCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_emit_decl | `L1EmitDeclCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_emit_expr | `L1EmitExprCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_emit_fn | `L1EmitFnCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_emit_header | `L1EmitHeaderCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_emit_stmt | `L1EmitStmtCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_graph | `L1GraphCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_receivers | `L1ReceiversCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_state | `L1StateCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_text | `L1TextCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_two_routes | `L1TwoRoutes\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| l1_unit | `L1UnitCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| literal_typed | `LiteralTypedCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| mail | `MailCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| mail_admit_ends | `MailAdmit\ends` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| mail_admit_posts | `MailAdmit\posts` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| mail_admit_skips | `MailAdmit\skips` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| mail_admit_takes | `MailAdmit\takes` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| memory | `MemoryCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| name_identity | `NameIdentityCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| names | `NamesCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| names_index | `NamesIndexCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| numbers_pairs | `NumbersPairsCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| ownership | `OwnershipCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| p0_right_tail | `P0RightTailCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| p0_square_terminal | `P0SquareTerminalCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| parser_parallel | `ParserParallel\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| parser_random | `ParserRandomCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| physical | `PhysicalCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| recipe | `RecipeCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| repair_graph | `RepairGraphCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| returned_cell | `ReturnedCellCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| running_message | `RunningMessageCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| signs_table | `SignsTable\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| static_rules | `StaticRulesCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| thread | `ThreadCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| thread_leave | `ThreadLeaveCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| thread_methods | `ThreadMethodsCheck\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| types_arenas | `TypesArenas\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| watchdog_deferred | `WatchdogCheck\deferred\run` | note | `a sizeof of what is no system TYPE and no pointer is not interpreted yet` |
| element_list | `ElementList\run` | note | `a value that is no number is not interpreted yet` |
| long_numerals | `LongNumerals\run` | note | `a value that is no number is not interpreted yet` |
| array_snapshot_oom | `ArraySnapshotOOMCheck\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| context_input | `ContextInput\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| group_arrays | `GroupArrays\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| group_arrays_mixed | `GroupArraysMixed\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| group_assign | `GroupAssign\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| group_structure | `GroupStructure\run` | note | `a write to what is no place of an activation is not interpreted yet` |
| losses_return_expression | `LossesReturnExpression\run` | note | `an address of this form is not interpreted yet` |
| returned_value | `ReturnedValueCheck\check\run` | note | `an address of this form is not interpreted yet` |
| array_other_type | `ArrayOtherType\run` | note | `an assignment between Arrays of different TYPEs is not interpreted yet` |
| array_shape_parted | `ArrayShapeParted\run` | note | `an assignment between Arrays of several axes of different TYPEs is not interpreted yet` |
| array_fill | `ArrayFill\run` | note | `an assignment to an Array of this form is not interpreted yet` |
| enter_array_probe | `EnterArrayProbe\run` | note | `an index of what is no Array of a system TYPE or of pointers is not interpreted yet` |
| path_store | `PathStore\run` | note | `an index of what is no Array of a system TYPE or of pointers is not interpreted yet` |
| struct_occurrence | `StructOccurrence\run` | note | `an index of what is no Array of a system TYPE or of pointers is not interpreted yet` |
| absent_places | `AbsentPlacesCheck\run` | note | `an input with no value is not interpreted yet` |
| context_type | `ContextType\run` | note | `an input with no value is not interpreted yet` |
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
| walk_random_s1 | `WalkRandomCheck1\run` | note | `an operation of this sign is not interpreted yet` |
| walk_random_s2 | `WalkRandomCheck2\run` | note | `an operation of this sign is not interpreted yet` |
| walk_random_s3 | `WalkRandomCheck3\run` | note | `an operation of this sign is not interpreted yet` |
| fold_quotient | `FoldQuotient\run` | note | `an operation with no value` |
| array_block_copy | `ArrayBlockCopy\run` | same | `0` |
| array_declared_from_array | `ArrayDeclaredFromArray\run` | same | `0` |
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
| computed_default | `ComputedDefault\run` | same | `0` |
| control_calls_family | `ControlCalls\run` | same | `0` |
| deep_pointer | `DeepPointer\run` | same | `0` |
| endturn_deep | `EndturnDeep\run` | same | `0` |
| endturn_past_catch | `EndturnPastCatch\run` | same | `0` |
| fold_bases | `FoldBases\run` | same | `0` |
| folded_field | `FoldedField\run` | same | `0` |
| holder_field | `HolderField\run` | same | `0` |
| immutable_read | `ImmutableRead\run` | same | `0` |
| layout_scalar | `LayoutScalar\run` | same | `0` |
| local_array_init | `LocalArrayInit\run` | same | `0` |
| losses_return_input | `LossesReturnInput\run` | same | `0` |
| losses_return_local | `LossesReturnLocal\run` | same | `0` |
| modified_name | `ModifiedName\run` | same | `0` |
| modified_row_direct | `ModifiedRowDirect\run` | same | `0` |
| nested_same_name | `NestedSameName\run` | same | `0` |
| occurrences | `Occurrences\run` | same | `0` |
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

## Two groups

- the seven rows that 1cf999044 added with expected 0: `array_block_copy` same 0; `mail_admit_ends` note «a sizeof of what is no system TYPE and no pointer is not interpreted yet»; `mail_admit_posts` note «a sizeof of what is no system TYPE and no pointer is not interpreted yet»; `mail_admit_takes` note «a sizeof of what is no system TYPE and no pointer is not interpreted yet»; `mail_admit_skips` note «a sizeof of what is no system TYPE and no pointer is not interpreted yet»; `turn_lent` note «a pointer to what the interpreter holds no record of»; `translate_asked` note «a pointer to what the interpreter holds no record of». Counts: note 6, same 1.
- haiku's eight programs (c.lmx_thread_current, for fifth), expected 0: `parser_service` note «a pointer to what the interpreter holds no record of»; `running` note «a pointer to what the interpreter holds no record of»; `executor` note «a pointer to what the interpreter holds no record of»; `executor_mail` note «a pointer to what the interpreter holds no record of»; `executor_close_deferred` note «a pointer to what the interpreter holds no record of»; `enter_probe` note «a pointer to what the interpreter holds no record of»; `branch_copy` note «a pointer to what the interpreter holds no record of»; `service_text` note «a pointer to what the interpreter holds no record of». Counts: note 8.

## running_answer, alone, 200 s limit (mac-opus's word, 23 December 2026)

- The 20 s limit of the table run ended the case with no outcome line (the row above, `hang`). The same case was then run once, alone, through the wrapper of this pin (generation 3 of d91c2a732, `components: kernel test`), with a 200 s limit (`perl alarm`).
- Result: exit 0, 30 seconds, the output line `RESULT running_answer value state=1 negative=0 magnitude=0`. The value is 0, the expected exit 0: `same`.
- Verdict: SLOW, not waiting. Its time alone is 30 s; the table's 20 s limit is shorter than that. No method stands in a wait.
- The counts of the table above are the 20 s run and stay as they are: same 89, note 195, different 0, crash 0, hang 1, not-run 0.
