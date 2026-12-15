# Каталог: нетипизированный указатель `@: name Type` в документации

Задание: FABLE-HAIKU-POINTER-WORDING-20261129-01 (fable_pc, TASK-HAIKU-1.md). Только поиск и каталог;
документация не менялась, коммитов нет. Исполнитель: haiku. Сборка: `build_catalog.py` (этот каталог).

Классы: А — запись `@: name Type` без пояснения; Б — то же, рядом сказано, что ссылка универсальная или void;
В — словесное описание без записи; Г — прочее (C `void`, слово вне указательного контекста). Классы назначены
автоматически по абзацу строки (абзац — строки между пустыми); вручную каждое место не проверялось.
Колонка «типизированная форма» — есть ли в том же абзаце `@Тип: имя` (только для А и Б).
Отбор: регулярное выражение задания (второе слово с заглавной) и вариант со строчным вторым словом,
стоящим одно в конце строки (`@: ptr knownModel`); выражения вроде `@: r a + b` не отбираются.
Сокращения путей: `S:` = docs/spec/, `P:` = provenance/, `E:` = tests/doc_examples/, `R` = READ.ME.

## Итоги

Мест (строк таблицы): 6391; файлов с местами: 632.

| класс | мест |
| --- | --- |
| А | 5578 |
| Б | 78 |
| В | 110 |
| Г | 625 |

Из классов А и Б с типизированной формой в том же абзаце: 447 из 5656.

### По областям (места по классам)

| область | А | Б | В | Г | всего |
| --- | --- | --- | --- | --- | --- |
| READ.ME | 1 | 2 | 0 | 0 | 3 |
| docs | 4037 | 64 | 89 | 568 | 4758 |
| provenance | 49 | 12 | 21 | 50 | 132 |
| tests | 1491 | 0 | 0 | 7 | 1498 |

### По файлам (места по классам)

| файл | А | Б | В | Г | всего |
| --- | --- | --- | --- | --- | --- |
| READ.ME | 1 | 2 | 0 | 0 | 3 |
| S:ARRAY_EXPRESSIONS.en.md | 11 | 0 | 0 | 1 | 12 |
| S:ARRAY_EXPRESSIONS.ru.md | 11 | 0 | 0 | 1 | 12 |
| S:ARRAY_STORAGE.ru.md | 0 | 0 | 1 | 1 | 2 |
| S:ARROW_EXAMPLES.md | 0 | 0 | 0 | 4 | 4 |
| S:CORE.md | 1 | 1 | 0 | 1 | 3 |
| S:CORE_FUNCTIONS.md | 0 | 0 | 0 | 4 | 4 |
| S:CORE_SEQUENCES_REGEX.en.md | 1 | 0 | 2 | 2 | 5 |
| S:CORE_SEQUENCES_REGEX.ru.md | 1 | 0 | 11 | 2 | 14 |
| S:C_ABI_TYPES_2026-11-29.md | 0 | 0 | 1 | 3 | 4 |
| S:EXPRESSION_ALGORITHM.md | 0 | 0 | 0 | 3 | 3 |
| S:EXPRESSION_GROUPING.md | 0 | 0 | 0 | 1 | 1 |
| S:FABLE_CLARIFICATIONS.md | 0 | 1 | 4 | 0 | 5 |
| S:GENERIC_EQUALITY.md | 4 | 0 | 0 | 1 | 5 |
| S:GENERIC_OPERATIONS.md | 15 | 0 | 1 | 2 | 18 |
| S:INTEGRATION_REPORT.md | 0 | 0 | 1 | 0 | 1 |
| S:INTERPRETER_AND_NATIVE.md | 0 | 0 | 0 | 2 | 2 |
| S:L1_spec_en.md | 1 | 0 | 0 | 3 | 4 |
| S:L1_spec_ru.md | 1 | 0 | 1 | 6 | 8 |
| S:L2_L3_CODING_INSTRUCTION.md | 1 | 1 | 0 | 1 | 3 |
| S:L2_spec_en.md | 6 | 1 | 0 | 9 | 16 |
| S:L2_spec_ru.md | 6 | 1 | 3 | 15 | 25 |
| S:LMX_grammar.en.md | 1 | 1 | 0 | 0 | 2 |
| S:LMX_grammar.ru.md | 1 | 1 | 3 | 5 | 10 |
| S:LMX_semantics.en.md | 13 | 6 | 3 | 20 | 42 |
| S:LMX_semantics.ru.md | 13 | 6 | 19 | 31 | 69 |
| S:LMX_semantics_guide.en.md | 6 | 2 | 2 | 1 | 11 |
| S:LMX_semantics_guide.ru.md | 6 | 2 | 4 | 4 | 16 |
| S:MONADIC_OPERATIONS.md | 10 | 0 | 0 | 1 | 11 |
| S:NAMING_2026-11-22.md | 0 | 1 | 0 | 1 | 2 |
| S:OPERATION_FORMS.md | 0 | 0 | 0 | 8 | 8 |
| S:OPERATOR_DEPTH.en.md | 6 | 0 | 0 | 1 | 7 |
| S:OPERATOR_DEPTH.ru.md | 6 | 0 | 0 | 2 | 8 |
| S:README.md | 0 | 1 | 0 | 0 | 1 |
| S:RESTORATION_2026-11-23.md | 0 | 0 | 0 | 1 | 1 |
| S:REVISION_2026-11-22.md | 0 | 1 | 0 | 0 | 1 |
| S:SIGNATURE_EXPRESSION_REVIEW.md | 0 | 0 | 0 | 1 | 1 |
| S:TENSOR_EXPRESSIONS.md | 9 | 0 | 3 | 8 | 20 |
| S:TYPE_DECLARATION_FORMS.md | 2 | 5 | 1 | 0 | 8 |
| S:TYPE_REFERENCES.md | 0 | 0 | 1 | 1 | 2 |
| S:examples/array_expressions/README.md | 0 | 0 | 1 | 0 | 1 |
| S:examples/array_storage/004_ordinary_structure_paths.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:examples/array_storage/README.md | 2 | 0 | 0 | 0 | 2 |
| S:examples/array_storage/doc_examples/src/array_storage__004_ordinary_structure_paths.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:examples/assignment_forms/002_reference_rebinding.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:examples/assignment_forms/003_element_assignment_identity.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:examples/assignment_forms/017_nested_places.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:examples/assignment_forms/021_flat_row_places.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:examples/assignment_forms/022_flat_fused_places.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:examples/assignment_forms/README.md | 6 | 0 | 1 | 0 | 7 |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__002_reference_rebinding.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__003_element_assignment_identity.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__017_nested_places.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__021_flat_row_places.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__022_flat_fused_places.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:implementation-notes.en.md | 11 | 1 | 1 | 3 | 16 |
| S:implementation-notes.ru.md | 10 | 1 | 2 | 5 | 18 |
| S:kernel-implementation.en.md | 1 | 1 | 1 | 9 | 12 |
| S:kernel-implementation.ru.md | 1 | 1 | 7 | 15 | 24 |
| S:patterns/01_iterator_comparison.md | 1 | 0 | 0 | 4 | 5 |
| S:patterns/01_ui_and_navigation/001_mvc_comparision.md | 2 | 0 | 0 | 2 | 4 |
| S:patterns/01_ui_and_navigation/002_mvp_comparision.md | 2 | 0 | 0 | 4 | 6 |
| S:patterns/01_ui_and_navigation/003_mvvm_comparision.md | 1 | 0 | 0 | 2 | 3 |
| S:patterns/01_ui_and_navigation/004_flux_redux_comparision.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/01_ui_and_navigation/examples/lmx/001_mvc.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/01_ui_and_navigation/examples/lmx/002_mvp.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/01_ui_and_navigation/examples/lmx/003_mvvm.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/02_architecture_and_boundaries/008_onion_architecture_comparision.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/02_architecture_and_boundaries/010_event_driven_architecture_comparision.md | 0 | 0 | 0 | 3 | 3 |
| S:patterns/02_architecture_and_boundaries/014_blackboard_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/02_architecture_and_boundaries/015_microkernel_comparision.md | 1 | 0 | 0 | 1 | 2 |
| S:patterns/02_architecture_and_boundaries/093_pipe_implementation_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/02_architecture_and_boundaries/examples/lmx/014_blackboard.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/02_architecture_and_boundaries/examples/lmx/015_microkernel.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/02_architecture_and_boundaries/examples/lmx/093_pipe_implementation.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/093_pipe_implementation_generalized_comparision.md | 5 | 0 | 0 | 0 | 5 |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/source/lmx/093_pipe_implementation_generalized.lm3 | 5 | 0 | 0 | 0 | 5 |
| S:patterns/02_strategy_comparison.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/03_domain_and_persistence/017_unit_of_work_comparision.md | 0 | 0 | 0 | 4 | 4 |
| S:patterns/03_domain_and_persistence/018_data_mapper_comparision.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/03_domain_and_persistence/019_active_record_comparision.md | 0 | 0 | 0 | 3 | 3 |
| S:patterns/03_domain_and_persistence/025_transaction_script_comparision.md | 0 | 0 | 0 | 3 | 3 |
| S:patterns/03_domain_and_persistence/027_service_layer_comparision.md | 0 | 0 | 0 | 4 | 4 |
| S:patterns/03_domain_and_persistence/030_query_object_comparision.md | 0 | 0 | 0 | 3 | 3 |
| S:patterns/03_domain_and_persistence/032_value_object_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/03_domain_and_persistence/033_optimistic_offline_lock_comparision.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/03_domain_and_persistence/094_find_by_id_implementation_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md | 7 | 0 | 0 | 0 | 7 |
| S:patterns/03_domain_and_persistence/096_money_value_equality_implementation_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/03_domain_and_persistence/examples/lmx/032_value_object.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/03_domain_and_persistence/examples/lmx/094_find_by_id_implementation.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3 | 7 | 0 | 0 | 0 | 7 |
| S:patterns/03_domain_and_persistence/examples/lmx/096_money_value_equality_implementation.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/03_domain_and_persistence/extended_comparisons/094_find_by_id_implementation_generalized_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md | 7 | 0 | 0 | 0 | 7 |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/094_find_by_id_implementation_generalized.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3 | 7 | 0 | 0 | 0 | 7 |
| S:patterns/03_factory_method_node_prototype_comparison.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/04_adapter_comparison.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/04_events_and_consistency/011_cqrs_comparision.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/04_events_and_consistency/041_saga_comparision.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/04_events_and_consistency/048_transactional_outbox_comparision.md | 0 | 0 | 0 | 7 | 7 |
| S:patterns/04_events_and_consistency/055_leader_election_comparision.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/04_events_and_consistency/057_claim_check_comparision.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.md | 0 | 0 | 0 | 4 | 4 |
| S:patterns/05_cloud_and_resilience/039_retry_comparision.md | 0 | 0 | 0 | 4 | 4 |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 0 | 0 | 0 | 10 | 10 |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 0 | 0 | 0 | 9 | 9 |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 0 | 0 | 0 | 10 | 10 |
| S:patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/05_cloud_and_resilience/087_backpressure_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/05_cloud_and_resilience/097_retry_library_implementation_comparision.md | 2 | 0 | 0 | 4 | 6 |
| S:patterns/05_cloud_and_resilience/examples/lmx/097_retry_library_implementation.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md | 1 | 0 | 0 | 1 | 2 |
| S:patterns/05_cloud_and_resilience/extended_comparisons/source/lmx/097_retry_library_implementation_generalized.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/05_observer_comparison.md | 3 | 0 | 0 | 15 | 18 |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 1 | 0 | 0 | 8 | 9 |
| S:patterns/06_async_and_messages/059_producer_consumer_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/06_async_and_messages/061_active_object_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/06_async_and_messages/062_reactor_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/06_async_and_messages/063_proactor_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/06_async_and_messages/064_future_promise_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/06_async_and_messages/071_half_sync_half_async_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/06_async_and_messages/088_structured_concurrency_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/06_async_and_messages/089_supervision_tree_comparision.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 1 | 0 | 0 | 8 | 9 |
| S:patterns/06_async_and_messages/examples/lmx/058_thread_pool.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/06_async_and_messages/examples/lmx/090_map_reduce.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/06_decorator_comparison.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/07_command_comparison.md | 2 | 0 | 0 | 9 | 11 |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 0 | 0 | 0 | 9 | 9 |
| S:patterns/07_state_coordination/069_thread_local_storage_comparision.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/08_objects_and_composition/073_service_locator_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/08_objects_and_composition/074_null_object_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/08_objects_and_composition/075_object_pool_comparision.md | 4 | 0 | 0 | 1 | 5 |
| S:patterns/08_objects_and_composition/076_simple_factory_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/08_objects_and_composition/077_multiton_comparision.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/08_objects_and_composition/080_type_object_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/08_objects_and_composition/081_extension_object_comparision.md | 2 | 0 | 0 | 1 | 3 |
| S:patterns/08_objects_and_composition/examples/lmx/073_service_locator.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/08_objects_and_composition/examples/lmx/074_null_object.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/08_objects_and_composition/examples/lmx/075_object_pool.lm3 | 4 | 0 | 0 | 0 | 4 |
| S:patterns/08_objects_and_composition/examples/lmx/076_simple_factory.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/08_objects_and_composition/examples/lmx/077_multiton.lm3 | 3 | 0 | 0 | 0 | 3 |
| S:patterns/08_objects_and_composition/examples/lmx/080_type_object.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/08_objects_and_composition/examples/lmx/081_extension_object.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/08_template_method_comparison.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/09_functional_computation/085_currying_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/09_functional_computation/091_maybe_container_and_bind_implementation_comparision.md | 1 | 0 | 0 | 4 | 5 |
| S:patterns/09_functional_computation/092_trampoline_container_and_runner_implementation_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/09_functional_computation/098_execute_around_implementation_comparision.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.md | 5 | 0 | 0 | 2 | 7 |
| S:patterns/09_functional_computation/CURRY_ADAPTER_VARIANT.md | 8 | 0 | 0 | 0 | 8 |
| S:patterns/09_functional_computation/FAILURE_BOUNDARIES.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/09_functional_computation/IMPLEMENTATION_DEPENDENCIES.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/09_functional_computation/LMX_Comparison_09_functional_computation.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/09_functional_computation/LMX_Design_Patterns.en.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/09_functional_computation/LMX_Design_Patterns.ru.md | 0 | 0 | 0 | 3 | 3 |
| S:patterns/09_functional_computation/examples/lmx/091_maybe_container_and_bind_implementation.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/09_functional_computation/examples/lmx/092_trampoline_container_and_runner_implementation.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/09_functional_computation/examples/lmx/099_integer_partial_application_implementation.lm3 | 5 | 0 | 0 | 0 | 5 |
| S:patterns/09_functional_computation/examples/lmx/procedural/085_currying.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/09_visitor_comparison.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/10_algorithms/100_lower_bound_comparision.md | 4 | 0 | 0 | 0 | 4 |
| S:patterns/10_algorithms/104_edit_distance_comparision.md | 5 | 0 | 0 | 0 | 5 |
| S:patterns/10_algorithms/README.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/10_algorithms/examples/lmx/100_lower_bound.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/10_algorithms/examples/lmx/104_edit_distance.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/10_algorithms/examples/lmx/common/104_edit_distance.lm3 | 3 | 0 | 0 | 0 | 3 |
| S:patterns/10_algorithms/examples/lmx/common/array.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/10_algorithms/examples/lmx/procedural/100_lower_bound.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/10_algorithms/examples/lmx/procedural/104_edit_distance.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/11_chain_of_responsibility_comparison.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.md | 1 | 0 | 0 | 2 | 3 |
| S:patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/11_state_and_simulation_patterns/examples/lmx/106_double_buffer.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/11_state_and_simulation_patterns/examples/lmx/108_fixed_timestep.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/11_state_and_simulation_patterns/examples/lmx/procedural/106_double_buffer.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/11_state_and_simulation_patterns/examples/lmx/procedural/108_fixed_timestep.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/13_proxy_comparison.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/15_builder_comparison.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/17_memento_comparison.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/18_bridge_comparison.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/19_singleton_comparison.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/22_mediator_comparison.md | 0 | 0 | 0 | 12 | 12 |
| S:patterns/23_interpreter_comparison.md | 0 | 0 | 1 | 0 | 1 |
| S:patterns/APPLICATION_REVIEW.md | 0 | 1 | 1 | 0 | 2 |
| S:patterns/CORE_COMPARISONS_2026-11-23.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/CORE_RECEIVERS_REVIEW.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/LMX_Design_Patterns.en.md | 8 | 0 | 0 | 0 | 8 |
| S:patterns/LMX_Design_Patterns.ru.md | 7 | 0 | 0 | 0 | 7 |
| S:patterns/LMX_Design_Patterns10-18.en.md | 6 | 0 | 0 | 0 | 6 |
| S:patterns/LMX_Design_Patterns10-18.ru.md | 6 | 0 | 0 | 0 | 6 |
| S:patterns/LMX_Design_Patterns19-23.en.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/LMX_Design_Patterns19-23.ru.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/LMX_Fn_Receivers/ADAPTER_IMPLEMENTATION.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/LMX_Fn_Receivers/API.md | 0 | 0 | 4 | 5 | 9 |
| S:patterns/LMX_Fn_Receivers/CATALOG.md | 0 | 0 | 0 | 5 | 5 |
| S:patterns/LMX_Fn_Receivers/CORE_COMPARISON_GROUPS.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_LISP.md | 0 | 0 | 0 | 4 | 4 |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_OBJECTS.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_OBJECTS_CONTRACT.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_OBJECTS_TZ.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_TEXT_NUMERIC.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/LMX_Fn_Receivers/GENERIC_IMPLEMENTATION.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/LMX_Fn_Receivers/INTEGRATION_COVERAGE.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 0 | 0 | 0 | 9 | 9 |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1441 | 13 | 0 | 10 | 1464 |
| S:patterns/LMX_Fn_Receivers/PUBLICATION_CONTRACT.md | 0 | 0 | 0 | 3 | 3 |
| S:patterns/LMX_Fn_Receivers/README.md | 0 | 0 | 1 | 0 | 1 |
| S:patterns/LMX_Fn_Receivers/REGEX_IMPLEMENTATION.md | 0 | 1 | 0 | 0 | 1 |
| S:patterns/LMX_Fn_Receivers/SEQUENCES_IMPLEMENTATION.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 9 | 0 | 0 | 1 | 10 |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 13 | 0 | 0 | 0 | 13 |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 12 | 0 | 0 | 0 | 12 |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 34 | 0 | 0 | 0 | 34 |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 13 | 0 | 0 | 0 | 13 |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 9 | 0 | 0 | 0 | 9 |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 12 | 0 | 0 | 0 | 12 |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 22 | 0 | 0 | 0 | 22 |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 28 | 0 | 0 | 1 | 29 |
| S:patterns/LMX_Fn_Receivers/src/containers.lmx | 5 | 0 | 0 | 0 | 5 |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 2 | 0 | 0 | 0 | 2 |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 4 | 6 | 0 | 2 | 12 |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 16 | 0 | 0 | 0 | 16 |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 7 | 4 | 0 | 0 | 11 |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 36 | 0 | 0 | 0 | 36 |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 15 | 0 | 0 | 1 | 16 |
| S:patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 7 | 0 | 0 | 0 | 7 |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 11 | 0 | 0 | 0 | 11 |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 9 | 0 | 0 | 0 | 9 |
| S:patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 2 | 0 | 0 | 1 | 3 |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 46 | 0 | 0 | 0 | 46 |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 33 | 0 | 0 | 1 | 34 |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 10 | 0 | 0 | 0 | 10 |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 17 | 3 | 0 | 2 | 22 |
| S:patterns/LMX_Fn_Receivers/src/kernel_contracts.lmx | 0 | 0 | 0 | 1 | 1 |
| S:patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 2 | 0 | 0 | 0 | 2 |
| S:patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 1 | 0 | 0 | 0 | 1 |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 214 | 0 | 0 | 0 | 214 |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 454 | 0 | 0 | 0 | 454 |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 208 | 0 | 0 | 0 | 208 |
| S:patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 1 | 0 | 0 | 0 | 1 |
| S:patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 8 | 0 | 0 | 0 | 8 |
| S:patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 6 | 0 | 0 | 0 | 6 |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 43 | 0 | 0 | 0 | 43 |
| S:patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 5 | 0 | 0 | 0 | 5 |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 11 | 0 | 0 | 0 | 11 |
| S:patterns/LMX_Fn_Receivers/src/regex/support.lmx | 3 | 0 | 0 | 0 | 3 |
| S:patterns/LMX_Fn_Receivers/src/regex/text.lmx | 4 | 0 | 0 | 0 | 4 |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 33 | 0 | 0 | 0 | 33 |
| S:patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 3 | 0 | 0 | 0 | 3 |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 28 | 0 | 0 | 0 | 28 |
| S:patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 6 | 0 | 0 | 0 | 6 |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 9 | 0 | 0 | 0 | 9 |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 18 | 0 | 0 | 0 | 18 |
| S:patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md | 0 | 0 | 0 | 8 | 8 |
| S:patterns/LMX_Fn_Receivers/tests/ADAPTER_ACCEPTANCE.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 12 | 0 | 0 | 0 | 12 |
| S:patterns/LMX_Fn_Receivers/tests/regex/case_28.lmx | 1 | 0 | 0 | 0 | 1 |
| S:patterns/LMX_Fn_Receivers/tests/regex/case_35.lmx | 1 | 0 | 0 | 0 | 1 |
| S:patterns/LMX_examples_and_analogies.ru.md | 8 | 0 | 0 | 4 | 12 |
| S:patterns/LMX_regression_examples.to_fable.en.md | 26 | 0 | 0 | 0 | 26 |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 0 | 0 | 0 | 11 | 11 |
| S:patterns/OPERAND_LIBRARY_REVIEW.md | 0 | 0 | 4 | 0 | 4 |
| S:patterns/README.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/RECEIVERS.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/STATISTICS_2026-11-22.md | 0 | 0 | 1 | 2 | 3 |
| S:patterns/THROWS_REVISION_2026-11-22.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/TZ_APPLICATION_REVIEW.md | 0 | 1 | 1 | 0 | 2 |
| S:patterns/UNIFIED_OPERATIONS.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/about_languages_comparision.ru.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/examples/GUIDE_SUPPLEMENTARY.md | 2 | 0 | 0 | 1 | 3 |
| S:patterns/examples/SBCL_comparison/COMMON_LISP_COVERAGE.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/examples/SBCL_comparison/S10_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/SBCL_comparison/S22_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/SBCL_comparison/STANDARD_LISP_AND_EXPRESSION.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/examples/SBCL_comparison/TZ_Standard_Lisp_and_Expression.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/examples/SBCL_comparison/alternatives/lmx/S10_copied_owner_closure.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 16 | 0 | 0 | 0 | 16 |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md | 6 | 0 | 0 | 0 | 6 |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 11 | 0 | 0 | 0 | 11 |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md | 7 | 0 | 0 | 0 | 7 |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI05_comparision.md | 5 | 0 | 0 | 0 | 5 |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI06_comparision.md | 5 | 0 | 0 | 1 | 6 |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 16 | 0 | 0 | 0 | 16 |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx | 6 | 0 | 0 | 0 | 6 |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 11 | 0 | 0 | 0 | 11 |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx | 7 | 0 | 0 | 0 | 7 |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI05.lmx | 5 | 0 | 0 | 0 | 5 |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI06.lmx | 5 | 0 | 0 | 0 | 5 |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 43 | 0 | 0 | 0 | 43 |
| S:patterns/examples/SBCL_comparison/source/lmx/procedural/S10.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/SBCL_comparison/source/lmx/procedural/S22.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/SBCL_comparison/tools/verify_manifest.lm2 | 0 | 0 | 0 | 1 | 1 |
| S:patterns/examples/STATISTICS.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/examples/haskell_comparision/A01_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/haskell_comparision/H01_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/haskell_comparision/H03_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/haskell_comparision/LMX_Comparison_Haskell.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/examples/haskell_comparision/M05_comparision.md | 0 | 0 | 0 | 2 | 2 |
| S:patterns/examples/haskell_comparision/R06a_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/haskell_comparision/README.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/examples/haskell_comparision/V04_comparision.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/examples/haskell_comparision/source/lmx/A01.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/haskell_comparision/source/lmx/H01.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/haskell_comparision/source/lmx/R06a.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/haskell_comparision/source/lmx/procedural/H03.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/julia_comparison/J01_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/julia_comparison/J02_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/julia_comparison/J03_comparision.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/julia_comparison/J04_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/julia_comparison/J17_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/julia_comparison/J18_comparision.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/julia_comparison/J19_comparision.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/julia_comparison/J20_comparision.md | 4 | 0 | 0 | 0 | 4 |
| S:patterns/examples/julia_comparison/J21_comparision.md | 6 | 0 | 0 | 0 | 6 |
| S:patterns/examples/julia_comparison/J23_comparision.md | 5 | 0 | 0 | 0 | 5 |
| S:patterns/examples/julia_comparison/J25_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/julia_comparison/J26_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 29 | 0 | 0 | 0 | 29 |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 29 | 0 | 0 | 0 | 29 |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 26 | 0 | 0 | 0 | 26 |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 26 | 0 | 0 | 0 | 26 |
| S:patterns/examples/julia_comparison/library_comparisons/JI03.lmx | 8 | 0 | 0 | 0 | 8 |
| S:patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md | 8 | 0 | 0 | 0 | 8 |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 14 | 0 | 0 | 0 | 14 |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 14 | 0 | 0 | 0 | 14 |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 34 | 0 | 0 | 0 | 34 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J01.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J02.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J03.lm3 | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J04.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J17.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J18.lm3 | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J19.lm3 | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J20.lm3 | 4 | 0 | 0 | 0 | 4 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J21.lm3 | 6 | 0 | 0 | 0 | 6 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J23.lm3 | 5 | 0 | 0 | 0 | 5 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J25.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J26.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/library_comparisons/h01_apply_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/library_comparisons/h03_capture_comparision.md | 5 | 0 | 0 | 0 | 5 |
| S:patterns/examples/library_comparisons/h06_pipe_comparision.md | 4 | 0 | 0 | 0 | 4 |
| S:patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md | 5 | 0 | 0 | 2 | 7 |
| S:patterns/examples/library_comparisons/h09_iterator_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/perl_comparison/P06_comparision.md | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/perl_comparison/P07_comparision.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/perl_comparison/P08_comparision.md | 5 | 0 | 0 | 0 | 5 |
| S:patterns/examples/perl_comparison/P11_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/perl_comparison/P13_comparision.md | 6 | 0 | 0 | 0 | 6 |
| S:patterns/examples/perl_comparison/P15_comparision.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/perl_comparison/P20_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/perl_comparison/P24_comparision.md | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 20 | 0 | 0 | 0 | 20 |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 17 | 0 | 0 | 0 | 17 |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 11 | 0 | 0 | 1 | 12 |
| S:patterns/examples/perl_comparison/library_comparisons/PI04_comparision.md | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/perl_comparison/library_comparisons/PI06_comparision.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 36 | 0 | 0 | 0 | 36 |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 65 | 0 | 0 | 0 | 65 |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 20 | 0 | 0 | 0 | 20 |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 17 | 0 | 0 | 0 | 17 |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 11 | 0 | 0 | 0 | 11 |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI04.lmx | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 36 | 0 | 0 | 0 | 36 |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P06.lm3 | 2 | 0 | 0 | 0 | 2 |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P07.lm3 | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P08.lm3 | 5 | 0 | 0 | 0 | 5 |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P11.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P13.lm3 | 6 | 0 | 0 | 0 | 6 |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P15.lm3 | 3 | 0 | 0 | 0 | 3 |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P20.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P24.lm3 | 1 | 0 | 0 | 0 | 1 |
| S:patterns/examples/signatures/arrow_signatures.lm3 | 0 | 0 | 0 | 3 | 3 |
| S:patterns/lmx_beauty.ru.md | 0 | 0 | 0 | 1 | 1 |
| S:patterns/validation/new_receivers_review_01_04.md | 0 | 0 | 2 | 2 | 4 |
| S:source-comparison.ru.md | 0 | 0 | 0 | 1 | 1 |
| S:tools/register_expression_slices_examples.lm2 | 0 | 0 | 0 | 2 | 2 |
| P:s2_entry_sites_checklist.md | 23 | 0 | 0 | 0 | 23 |
| P:semantics-book.md | 26 | 12 | 21 | 50 | 109 |
| E:retired/src/02_architecture_and_boundaries__015_microkernel_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b01.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:retired/src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/02_strategy_comparison.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/03_domain_and_persistence__094_find_by_id_implementation_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b01.lm3 | 7 | 0 | 0 | 0 | 7 |
| E:retired/src/03_domain_and_persistence__096_money_value_equality_implementation_comparision.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/05_cloud_and_resilience__097_retry_library_implementation_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/05_cloud_and_resilience__097_retry_library_implementation_comparision.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/05_cloud_and_resilience__extended_comparisons__097_retry_library_implementation_generalized_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/05_observer_comparison.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/07_command_comparison.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/08_template_method_comparison.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/09_functional_computation__083_trampoline_comparision.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/09_functional_computation__091_maybe_container_and_bind_implementation_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/09_functional_computation__091_maybe_container_and_bind_implementation_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/09_functional_computation__099_integer_partial_application_implementation_comparision.b01.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b02.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b03.lm3 | 4 | 0 | 0 | 0 | 4 |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b04.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/10_algorithms__100_lower_bound_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__100_lower_bound_comparision.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__101_breadth_first_search_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__101_breadth_first_search_comparision.b04.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__102_topological_sort_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__102_topological_sort_comparision.b04.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__103_union_find_comparision.b01.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/10_algorithms__103_union_find_comparision.b04.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/10_algorithms__103_union_find_comparision.b06.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b01.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b04.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b05.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/10_algorithms__105_dijkstra_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__105_dijkstra_comparision.b04.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/10_algorithms__examples__lmx__common__array.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/10_state_comparison.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/11_chain_of_responsibility_comparison.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/11_state_and_simulation_patterns__106_double_buffer_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/11_state_and_simulation_patterns__106_double_buffer_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/13_proxy_comparison.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/18_bridge_comparison.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/ARROW_EXAMPLES.b13.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_examples_and_analogies.ru.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_examples_and_analogies.ru.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_examples_and_analogies.ru.b34.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_examples_and_analogies.ru.b36.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_regression_examples.to_fable.en.b05.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_regression_examples.to_fable.en.b10.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_regression_examples.to_fable.en.b11.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_regression_examples.to_fable.en.b20.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/LMX_regression_examples.to_fable.en.b22.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_regression_examples.to_fable.en.b23.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/LMX_regression_examples.to_fable.en.b43.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_regression_examples.to_fable.en.b47.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/LMX_regression_examples.to_fable.en.b50.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/LMX_regression_examples.to_fable.en.b52.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_regression_examples.to_fable.en.b53.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/LMX_regression_examples.to_fable.en.b55.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_regression_examples.to_fable.en.b56.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/LMX_regression_examples.to_fable.en.b58.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/LMX_regression_examples.to_fable.en.b63.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/LMX_regression_examples.to_fable.en.b65.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/examples__SBCL_comparison__S22_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 16 | 0 | 0 | 0 | 16 |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 16 | 0 | 0 | 0 | 16 |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b01.lm3 | 6 | 0 | 0 | 0 | 6 |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b02.lm3 | 6 | 0 | 0 | 0 | 6 |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 11 | 0 | 0 | 0 | 11 |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b01.lm3 | 7 | 0 | 0 | 0 | 7 |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b02.lm3 | 7 | 0 | 0 | 0 | 7 |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b01.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b02.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 43 | 0 | 0 | 0 | 43 |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 43 | 0 | 0 | 0 | 43 |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 43 | 0 | 0 | 0 | 43 |
| E:retired/src/examples__julia_comparison__J01_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__julia_comparison__J03_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/examples__julia_comparison__J04_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/examples__julia_comparison__J17_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__julia_comparison__J17_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__julia_comparison__J19_comparision.b01.lm3 | 4 | 0 | 0 | 0 | 4 |
| E:retired/src/examples__julia_comparison__J19_comparision.b03.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/examples__julia_comparison__J20_comparision.b01.lm3 | 4 | 0 | 0 | 0 | 4 |
| E:retired/src/examples__julia_comparison__J21_comparision.b03.lm3 | 6 | 0 | 0 | 0 | 6 |
| E:retired/src/examples__julia_comparison__J23_comparision.b01.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:retired/src/examples__julia_comparison__J23_comparision.b03.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 29 | 0 | 0 | 0 | 29 |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 29 | 0 | 0 | 0 | 29 |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 26 | 0 | 0 | 0 | 26 |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 26 | 0 | 0 | 0 | 26 |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 26 | 0 | 0 | 0 | 26 |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03.lmx | 8 | 0 | 0 | 0 | 8 |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03_comparision.b01.lm3 | 8 | 0 | 0 | 0 | 8 |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 14 | 0 | 0 | 0 | 14 |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 14 | 0 | 0 | 0 | 14 |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.lmx | 6 | 0 | 0 | 0 | 6 |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v02.lmx | 6 | 0 | 0 | 0 | 6 |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v03.lmx | 6 | 0 | 0 | 0 | 6 |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v04.lmx | 6 | 0 | 0 | 0 | 6 |
| E:retired/src/examples__library_comparisons__h01_apply_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__library_comparisons__h06_pipe_comparision.b01.lm3 | 4 | 0 | 0 | 0 | 4 |
| E:retired/src/examples__library_comparisons__h07_evaluation_modes_comparision.b01.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:retired/src/examples__library_comparisons__h09_iterator_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/examples__perl_comparison__P06_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/examples__perl_comparison__P06_comparision.b03.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/examples__perl_comparison__P06_comparision.b05.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:retired/src/examples__perl_comparison__P08_comparision.b01.lm3 | 4 | 0 | 0 | 0 | 4 |
| E:retired/src/examples__perl_comparison__P11_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__perl_comparison__P13_comparision.b01.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:retired/src/examples__perl_comparison__P13_comparision.b03.lm3 | 6 | 0 | 0 | 0 | 6 |
| E:retired/src/examples__perl_comparison__P15_comparision.b03.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/examples__perl_comparison__P20_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__perl_comparison__P24_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__perl_comparison__P24_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 20 | 0 | 0 | 0 | 20 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 20 | 0 | 0 | 0 | 20 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 17 | 0 | 0 | 0 | 17 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 17 | 0 | 0 | 0 | 17 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 11 | 0 | 0 | 0 | 11 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI04_comparision.b01.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI04_comparision.b02.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 36 | 0 | 0 | 0 | 36 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 36 | 0 | 0 | 0 | 36 |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 36 | 0 | 0 | 0 | 36 |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 30 | 0 | 0 | 0 | 30 |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 38 | 0 | 0 | 0 | 38 |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 37 | 0 | 0 | 0 | 37 |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 37 | 0 | 0 | 0 | 37 |
| E:retired/src/examples__perl_comparison__source__lmx__procedural__P15.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:retired/src/examples__perl_comparison__source__lmx__procedural__P20.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:retired/src/examples__signatures__arrow_signatures.lm3 | 0 | 0 | 0 | 3 | 3 |
| E:src/01_ui_and_navigation__001_mvc_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/01_ui_and_navigation__002_mvp_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/01_ui_and_navigation__003_mvvm_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/02_architecture_and_boundaries__014_blackboard_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/02_architecture_and_boundaries__015_microkernel_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b03.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/02_architecture_and_boundaries__extended_comparisons__093_pipe_implementation_generalized_comparision.b01.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:src/02_strategy_comparison.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/03_domain_and_persistence__094_find_by_id_implementation_comparision.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b02.lm3 | 7 | 0 | 0 | 0 | 7 |
| E:src/03_domain_and_persistence__096_money_value_equality_implementation_comparision.b03.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/03_domain_and_persistence__examples__lmx__032_value_object.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/03_factory_method_node_prototype_comparison.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/05_cloud_and_resilience__097_retry_library_implementation_comparision.b03.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/05_cloud_and_resilience__extended_comparisons__097_retry_library_implementation_generalized_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/05_observer_comparison.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/06_async_and_messages__058_thread_pool_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/06_async_and_messages__090_map_reduce_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/07_command_comparison.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/08_objects_and_composition__073_service_locator_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/08_objects_and_composition__074_null_object_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/08_objects_and_composition__075_object_pool_comparision.b02.lm3 | 4 | 0 | 0 | 0 | 4 |
| E:src/08_objects_and_composition__076_simple_factory_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/08_objects_and_composition__077_multiton_comparision.b01.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/08_objects_and_composition__080_type_object_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/08_objects_and_composition__081_extension_object_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/09_functional_computation__085_currying_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/09_functional_computation__091_maybe_container_and_bind_implementation_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b03.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/09_functional_computation__099_integer_partial_application_implementation_comparision.b03.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b05.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b06.lm3 | 4 | 0 | 0 | 0 | 4 |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b07.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/10_algorithms__100_lower_bound_comparision.b03.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/10_algorithms__100_lower_bound_comparision.b04.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/10_algorithms__104_edit_distance_comparision.b06.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/10_algorithms__104_edit_distance_comparision.b07.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/10_algorithms__104_edit_distance_comparision.b08.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/10_algorithms__README.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/10_algorithms__examples__lmx__procedural__100_lower_bound.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/11_chain_of_responsibility_comparison.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/11_state_and_simulation_patterns__106_double_buffer_comparision.b05.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/11_state_and_simulation_patterns__106_double_buffer_comparision.b06.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b05.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b06.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/13_proxy_comparison.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/18_bridge_comparison.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/19_singleton_comparison.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_Fn_Receivers__API.b04.lm3 | 0 | 0 | 0 | 1 | 1 |
| E:src/LMX_examples_and_analogies.ru.b01.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/LMX_examples_and_analogies.ru.b06.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_examples_and_analogies.ru.b20.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_examples_and_analogies.ru.b24.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/LMX_regression_examples.to_fable.en.b09.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/LMX_regression_examples.to_fable.en.b103.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_regression_examples.to_fable.en.b104.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_regression_examples.to_fable.en.b106.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/LMX_regression_examples.to_fable.en.b109.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/LMX_regression_examples.to_fable.en.b110.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_regression_examples.to_fable.en.b111.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/LMX_regression_examples.to_fable.en.b113.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_regression_examples.to_fable.en.b114.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_regression_examples.to_fable.en.b13.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/LMX_regression_examples.to_fable.en.b33.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/LMX_regression_examples.to_fable.en.b48.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/LMX_regression_examples.to_fable.en.b64.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_regression_examples.to_fable.en.b74.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/LMX_regression_examples.to_fable.en.b99.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__SBCL_comparison__S10_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__SBCL_comparison__S22_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 16 | 0 | 0 | 0 | 16 |
| E:src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b03.lm3 | 6 | 0 | 0 | 0 | 6 |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 11 | 0 | 0 | 0 | 11 |
| E:src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b03.lm3 | 7 | 0 | 0 | 0 | 7 |
| E:src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b03.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 43 | 0 | 0 | 0 | 43 |
| E:src/examples__julia_comparison__J01_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__julia_comparison__J02_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/examples__julia_comparison__J03_comparision.b03.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/examples__julia_comparison__J04_comparision.b03.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/examples__julia_comparison__J17_comparision.b05.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__julia_comparison__J18_comparision.b01.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/examples__julia_comparison__J19_comparision.b05.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/examples__julia_comparison__J20_comparision.b03.lm3 | 4 | 0 | 0 | 0 | 4 |
| E:src/examples__julia_comparison__J21_comparision.b05.lm3 | 6 | 0 | 0 | 0 | 6 |
| E:src/examples__julia_comparison__J23_comparision.b05.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:src/examples__julia_comparison__J25_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/examples__julia_comparison__J26_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 29 | 0 | 0 | 0 | 29 |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 26 | 0 | 0 | 0 | 26 |
| E:src/examples__julia_comparison__library_comparisons__JI03_comparision.b02.lm3 | 8 | 0 | 0 | 0 | 8 |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 14 | 0 | 0 | 0 | 14 |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 34 | 0 | 0 | 0 | 34 |
| E:src/examples__library_comparisons__h01_apply_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__library_comparisons__h06_pipe_comparision.b02.lm3 | 4 | 0 | 0 | 0 | 4 |
| E:src/examples__library_comparisons__h07_evaluation_modes_comparision.b02.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:src/examples__library_comparisons__h09_iterator_comparision.b02.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/examples__perl_comparison__P06_comparision.b07.lm3 | 2 | 0 | 0 | 0 | 2 |
| E:src/examples__perl_comparison__P07_comparision.b01.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/examples__perl_comparison__P08_comparision.b03.lm3 | 5 | 0 | 0 | 0 | 5 |
| E:src/examples__perl_comparison__P11_comparision.b03.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__perl_comparison__P13_comparision.b05.lm3 | 6 | 0 | 0 | 0 | 6 |
| E:src/examples__perl_comparison__P15_comparision.b05.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/examples__perl_comparison__P20_comparision.b05.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__perl_comparison__P24_comparision.b05.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 20 | 0 | 0 | 0 | 20 |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 17 | 0 | 0 | 0 | 17 |
| E:src/examples__perl_comparison__library_comparisons__PI04_comparision.b03.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 36 | 0 | 0 | 0 | 36 |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 65 | 0 | 0 | 0 | 65 |
| E:src/examples__perl_comparison__source__lmx__procedural__P15.v02.lm3 | 3 | 0 | 0 | 0 | 3 |
| E:src/examples__perl_comparison__source__lmx__procedural__P20.v02.lm3 | 1 | 0 | 0 | 0 | 1 |
| E:src/examples__signatures__arrow_signatures.v02.lm3 | 0 | 0 | 0 | 3 | 3 |

## Места

| файл | строка | фрагмент | класс | типизированная форма рядом | примечание |
| --- | --- | --- | --- | --- | --- |
| READ.ME | 876 | `Отдельный preexisting OPEN: written DATA `@: pick a` остаёт…` | Б | нет | pointer record в предложении (обратные кавычки) |
| READ.ME | 985 | `Голый атом не добавляет ненаписанный вызов callable; чтение…` | Б | да | pointer record |
| READ.ME | 987 | `**Роли `data` и `code` (решение автора 2026-11-11; [журнал]…` | А | да | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 34 | `@: components A * B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 36 | `@: matrices A [*] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 38 | `@: mask A > 2` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 78 | `@: cells A .(0)* B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 80 | `@: explicitCells A .(2)* B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 82 | `@: rowDots A .(1)[*] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 84 | `@: wholeProduct A [*] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 94 | `Frames of iterated Arrays agree exactly. Zero frame extents…` | Г |  | без указательного контекста: void |
| S:ARRAY_EXPRESSIONS.en.md | 111 | `@: matrix A [*] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 112 | `@: outer A [* ()] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 113 | `@: sums A [+ ()] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.en.md | 114 | `@: shortest A [+ 1:0; reduce := min] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 34 | `@: components A * B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 36 | `@: matrices A [*] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 38 | `@: mask A > 2` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 78 | `@: cells A .(0)* B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 80 | `@: explicitCells A .(2)* B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 82 | `@: rowDots A .(1)[*] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 84 | `@: wholeProduct A [*] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 94 | `Frame перебираемых Array совпадают точно. Нулевая длина fra…` | Г |  | без указательного контекста: void |
| S:ARRAY_EXPRESSIONS.ru.md | 111 | `@: matrix A [*] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 112 | `@: outer A [* ()] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 113 | `@: sums A [+ ()] B` | А | нет | pointer record |
| S:ARRAY_EXPRESSIONS.ru.md | 114 | `@: shortest A [+ 1:0; reduce := min] B` | А | нет | pointer record |
| S:ARRAY_STORAGE.ru.md | 370 | `фиксированное `p - 4` и не универсальное `p - sizeof(size_t…` | В |  | словесное описание без записи |
| S:ARRAY_STORAGE.ru.md | 732 | `[Depth операции](OPERATOR_DEPTH.ru.md#evaluation) считает о…` | Г |  | без указательного контекста: универсальн |
| S:ARROW_EXAMPLES.md | 23 | `/ `` reset :: `->`(void) `` / Нет / `void` / Процедура без …` | Г |  | без указательного контекста: void |
| S:ARROW_EXAMPLES.md | 36 | `/ `change :: @Model -> int void` / `@Model`, `int` / `void`…` | Г |  | без указательного контекста: void |
| S:ARROW_EXAMPLES.md | 38 | `/ `writeCell :: @int -> int void` / `@int`, `int` / `void` …` | Г |  | без указательного контекста: void |
| S:ARROW_EXAMPLES.md | 41 | `Имена вроде `total`, `find` и `change` показывают назначени…` | Г |  | без указательного контекста: void |
| S:CORE.md | 291 | ``@: ptr myModel` declares a void pointer to `myModel`. `@Mo…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:CORE.md | 412 | `Two forms do not erase NAME/TYPE/DATA/RAW/PLACE, void, fiel…` | Г |  | без указательного контекста: void |
| S:CORE.md | 457 | ``@: ptr Struct` passes the ordinary reference. `@Struct` ex…` | А | нет | pointer record |
| S:CORE_FUNCTIONS.md | 102 | `/ `apply(operation; args)` / arbitrary actual record vector…` | Г |  | без указательного контекста: void |
| S:CORE_FUNCTIONS.md | 125 | `/ `trace(operation; sink)` / arbitrary signature, events re…` | Г |  | без указательного контекста: void |
| S:CORE_FUNCTIONS.md | 126 | `/ `contract(operation; pre; post)` / same signature, pre(ar…` | Г |  | без указательного контекста: void |
| S:CORE_FUNCTIONS.md | 317 | `/ `asOperand(operation; priority)` / Construct one ordinary…` | Г |  | без указательного контекста: void |
| S:CORE_SEQUENCES_REGEX.en.md | 55 | `/ `@: values [1 2 3]` / Universal reference to a Structure;…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.en.md | 243 | `A typed declaration puts its complete requirement in the he…` | А | да | pointer record |
| S:CORE_SEQUENCES_REGEX.en.md | 269 | `The compact form exists at every depth: `@@(name)` in the p…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.en.md | 317 | `The relation above keeps its direction; it is not pointer e…` | Г |  | без указательного контекста: void |
| S:CORE_SEQUENCES_REGEX.en.md | 476 | `A zero value, a null reference, an empty sequence, void, `N…` | Г |  | без указательного контекста: void |
| S:CORE_SEQUENCES_REGEX.ru.md | 32 | `структурные/callable требования. В `[]@` тип элемента `@` —…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 52 | `/ `@: values [1 2 3]` / Универсальная ссылка на Structure; …` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 55 | `/ `@: p` / `@T: p` / Неинициализированная универсальная/тип…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 62 | `Одобренные автором структурные формы `@Model: p`, `@int: le…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 238 | `Типизированное объявление записывает полное требование в го…` | А | да | pointer record |
| S:CORE_SEQUENCES_REGEX.ru.md | 264 | `Компактная форма существует на любой глубине: `@@(name)` в …` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 304 | `Полная структурная/callable модель не стирается до универса…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 311 | `Это отношение сохраняет своё направление; оно не есть равен…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 331 | `## 3. Универсальные операции над последовательностями` | Г |  | без указательного контекста: универсальн |
| S:CORE_SEQUENCES_REGEX.ru.md | 333 | `Универсальный `@` указывает прямо на запись `{type value}`.…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 422 | ``select`, `omit` и `reorder` принимают индексы через `@` ка…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 428 | `Явный фактический аргумент подавляет инициализатор своего в…` | В |  | словесное описание без записи |
| S:CORE_SEQUENCES_REGEX.ru.md | 432 | `Нулевое значение, нулевая ссылка, пустая последовательность…` | Г |  | без указательного контекста: void |
| S:CORE_SEQUENCES_REGEX.ru.md | 537 | ``then(patterns := S)` и `choice(patterns := S)` принимают г…` | В |  | словесное описание без записи |
| S:C_ABI_TYPES_2026-11-29.md | 17 | `включая `None` и `void`. Уже присутствуют `schar`, `short`,…` | Г |  | без указательного контекста: void |
| S:C_ABI_TYPES_2026-11-29.md | 34 | `ячейки нельзя использовать как универсальное описание C ABI…` | Г |  | без указательного контекста: универсальн |
| S:C_ABI_TYPES_2026-11-29.md | 74 | `/ `intptr_t` / `uintptr_t` / Опциональны; их наличие не даё…` | В |  | словесное описание без записи |
| S:C_ABI_TYPES_2026-11-29.md | 190 | ``void (*)(void *)` внешний pointer depth равен одному; poin…` | Г |  | void в значении C (функция или тип) |
| S:EXPRESSION_ALGORITHM.md | 125 | `Префиксные и постфиксные формы используют уже установленные…` | Г |  | без указательного контекста: универсальн |
| S:EXPRESSION_ALGORITHM.md | 185 | `Группировщик одинаков для обеих строк. Потребление области …` | Г |  | без указательного контекста: универсальн |
| S:EXPRESSION_ALGORITHM.md | 201 | `**Парсер и передача методу сохраняют это различие.** Первый…` | Г |  | без указательного контекста: универсальн |
| S:EXPRESSION_GROUPING.md | 276 | `Отсутствие depth сохраняет default выбранного метода. У обы…` | Г |  | без указательного контекста: универсальн |
| S:FABLE_CLARIFICATIONS.md | 38 | `**Переформулировка:** нужно ли ещё разбирать старые неодноз…` | Б | нет | pointer record |
| S:FABLE_CLARIFICATIONS.md | 49 | `Если подходящей дочерней Structure или иной доступной ссылк…` | В |  | словесное описание без записи |
| S:FABLE_CLARIFICATIONS.md | 51 | `Поэтому утверждение «корень нельзя назвать вообще» слишком …` | В |  | словесное описание без записи |
| S:FABLE_CLARIFICATIONS.md | 98 | `Способность получить Structure и затем исполнить её не треб…` | В |  | словесное описание без записи |
| S:FABLE_CLARIFICATIONS.md | 159 | `/ В2 / Для каждого конкретного значения нужно проверить доп…` | В |  | словесное описание без записи |
| S:GENERIC_EQUALITY.md | 98 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:GENERIC_EQUALITY.md | 100 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:GENERIC_EQUALITY.md | 104 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:GENERIC_EQUALITY.md | 108 | `@: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| S:GENERIC_EQUALITY.md | 207 | ``groupBy(items; keyOf := 0; sameKey := 0)` использует уже п…` | Г |  | без указательного контекста: универсальн |
| S:GENERIC_OPERATIONS.md | 113 | `const: @: unique FxForms\make(FxUnique\unique; sys\priority…` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 230 | `[]@: inputs FxSeqSlice\slice(tokens; 0; last)` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 364 | `@: candidate FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 460 | `@: prepared RxTextBuild\make(text; profile\profile)` | А | да | pointer record |
| S:GENERIC_OPERATIONS.md | 464 | `@: literalUnits RxArrayLiteralUnits\make` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 467 | `@: literalUnits RxTextLiteralUnits\make` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 489 | `@: text RxPrepare\make(source)` | А | да | pointer record |
| S:GENERIC_OPERATIONS.md | 571 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 576 | `@: integerType FxKernel\normalizeType(` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 604 | `@: item FxSeqRead\read(source\units; position)` | А | да | pointer record |
| S:GENERIC_OPERATIONS.md | 605 | `@: accepted FxApply\apply(payload; FxOne\make(item))` | А | да | pointer record |
| S:GENERIC_OPERATIONS.md | 654 | `@: item FxSeqRead\read(source\units; position)` | А | да | pointer record |
| S:GENERIC_OPERATIONS.md | 674 | `@: config RxPartsPrepare\prepare(patterns := patterns)` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 691 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 735 | `/ `padLeft`, `padRight` / Общие `cycle`, `slice` и `concat`…` | Г |  | без указательного контекста: универсальн |
| S:GENERIC_OPERATIONS.md | 759 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:GENERIC_OPERATIONS.md | 787 | `- Если стадии меняют тип, построитель готового `pipe` извле…` | В |  | словесное описание без записи |
| S:GENERIC_OPERATIONS.md | 858 | `Использование остаётся обычным `throws: copy(Throws)`. Для …` | Г |  | без указательного контекста: универсальн |
| S:INTEGRATION_REPORT.md | 17 | `/ [Типизированные объявления](TYPE_DECLARATION_FORMS.md) / …` | В |  | словесное описание без записи |
| S:INTERPRETER_AND_NATIVE.md | 84 | `вставлять перед ним универсальную упаковку аргументов, обхо…` | Г |  | без указательного контекста: универсальн |
| S:INTERPRETER_AND_NATIVE.md | 153 | `Нативному коду не следует добавлять новую универсальную про…` | Г |  | без указательного контекста: универсальн |
| S:L1_spec_en.md | 25 | ``void *` slots, while numeric Array<T> uses dense T. Every …` | Г |  | void в значении C (функция или тип) |
| S:L1_spec_en.md | 50 | `Lowering ordinary receiver [`sys\descriptor`](L2_spec_en.md…` | Г |  | void в значении C (функция или тип) |
| S:L1_spec_en.md | 101 | `During incremental self-build, the translator emits C99 acc…` | Г |  | void в значении C (функция или тип) |
| S:L1_spec_en.md | 235 | `written record and does not execute its RHS. Given `@: fptr…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:L1_spec_ru.md | 3 | `**Текущее расширение:** [типы, универсальные последовательн…` | Г |  | без указательного контекста: универсальн |
| S:L1_spec_ru.md | 24 | `Array адресует заголовок; Structure/Array<@> хранит `void *…` | Г |  | void в значении C (функция или тип) |
| S:L1_spec_ru.md | 48 | `Понижение обычного ресивера [`sys\descriptor`](L2_spec_ru.m…` | Г |  | void в значении C (функция или тип) |
| S:L1_spec_ru.md | 96 | `При поэтапной самосборке транслятор выдаёт C99-доступ к `vo…` | Г |  | void в значении C (функция или тип) |
| S:L1_spec_ru.md | 99 | `отдельное правило `void **`, а не несовместимый доступ как …` | Г |  | void в значении C (функция или тип) |
| S:L1_spec_ru.md | 171 | ``NewContainer: ExistingCode` хранит ссылку на `ExistingCode…` | В |  | словесное описание без записи |
| S:L1_spec_ru.md | 224 | ``D\field` читает записанную запись и не выполняет её RHS. П…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:L1_spec_ru.md | 310 | `и нужными скрытыми аргументами. Граф, таблица call, универс…` | Г |  | без указательного контекста: универсальн |
| S:L2_L3_CODING_INSTRUCTION.md | 152 | `In `@: ptr myModel`, `ptr` is a void pointer to the Structu…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:L2_L3_CODING_INSTRUCTION.md | 398 | `Normal reference passing remains `@: ptr Struct`. Prefix `@…` | А | нет | pointer record |
| S:L2_L3_CODING_INSTRUCTION.md | 686 | `inspect actual dense/reference storage; they do not cast de…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_en.md | 55 | `These are `Lmx *`, `size_t`, and `void *`; the typed requir…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_en.md | 60 | `Structure and Array<@> store `void *` elements and are inte…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_en.md | 133 | `Machine types are Lmx**, size_t*, void**. `\(d\length) := n…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_en.md | 333 | `In a graph Array, `void *storage` holds the address of the …` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_en.md | 606 | ``@: p Model` retains its ordinary two-argument meaning: it …` | А | нет | pointer record |
| S:L2_spec_en.md | 695 | ``D\field` reads the written record and does not execute its…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:L2_spec_en.md | 1023 | `not overlay the former declaration. Physical `S[n] := p` re…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_en.md | 1056 | ``Lmx **`, `size_t *`, `void **`. This differs from an ordin…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_en.md | 1057 | `address `void **`: it cannot arbitrarily be read as `Lmx **…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_en.md | 1065 | ``@: p 0`, `@: p Model`, `@Model: p 0`, or `@Model: p Other`…` | А | да | pointer record |
| S:L2_spec_en.md | 1067 | `contract. A two-argument `@: p Model` initially refers to M…` | А | да | pointer record |
| S:L2_spec_en.md | 1072 | `A nested `@: p Model: Other` is not the typed declaration `…` | А | да | pointer record |
| S:L2_spec_en.md | 1086 | `In `@: ptr method`, the `@` receiver comes first, while `pt…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:L2_spec_en.md | 1092 | `A reference field retains its exact pointer type; a primiti…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_en.md | 1202 | `remove a reference layer to reinterpret the target as an ar…` | Б | нет | pointer record |
| S:L2_spec_en.md | 1271 | `Zero-payload uninit has no storage bytes to read, and void …` | Г |  | без указательного контекста: void |
| S:L2_spec_ru.md | 3 | `**Текущее расширение:** [типы, универсальные последовательн…` | Г |  | без указательного контекста: универсальн |
| S:L2_spec_ru.md | 50 | `то есть `Lmx *`, `size_t`, `void *`. Тип стоит в голове объ…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_ru.md | 54 | `примитивов, ссылок и Array. Structure и Array<@> хранят эле…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_ru.md | 124 | `Машинные типы — Lmx**, size_t*, void**. `\(d\length) := n` …` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_ru.md | 318 | `У графового Array `void *storage` хранит адрес хранилища эл…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_ru.md | 320 | `уже созданный блок элементов `void *` как массив произвольн…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_ru.md | 321 | `элементы графа сохраняют собственный контракт `void **` и к…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_ru.md | 518 | ``NewContainer: ExistingCode` хранит ссылку на `ExistingCode…` | В |  | словесное описание без записи |
| S:L2_spec_ru.md | 572 | `Голова `@SumSignature` задаёт именованное требование; её дв…` | А | нет | pointer record |
| S:L2_spec_ru.md | 623 | ``dynamic: int: x` сочетает разрешение динамики с обычным об…` | Г |  | без указательного контекста: универсальн |
| S:L2_spec_ru.md | 656 | ``D\field` читает записанную запись и не выполняет её RHS. П…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:L2_spec_ru.md | 787 | `графовая упаковка, поиск в call или универсальный trampolin…` | Г |  | без указательного контекста: универсальн |
| S:L2_spec_ru.md | 793 | `или универсальным журналом. Обычные механизмы памяти сохран…` | Г |  | без указательного контекста: универсальн |
| S:L2_spec_ru.md | 957 | `запись `S[n] := p` остаётся обычной записью в элемент типа …` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_ru.md | 998 | ``void **`. Это отличается от адреса обычного графового элем…` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_ru.md | 1004 | `Ссылочное место объявляется с именем первым среди аргументо…` | А | да | pointer record |
| S:L2_spec_ru.md | 1006 | `контракт разрешённого ресивера. Двухаргументная форма `@: p…` | А | да | pointer record |
| S:L2_spec_ru.md | 1010 | `Вложенная форма `@: p Model: Other` — не типизированное объ…` | А | да | pointer record |
| S:L2_spec_ru.md | 1023 | `В `@: ptr method` ресивер `@` идёт первым, тогда как `ptr` …` | А | нет | pointer record в предложении (обратные кавычки) |
| S:L2_spec_ru.md | 1046 | `физически хранит void*; алиас через Lmx** не подменяет его …` | Г |  | void в значении C (функция или тип) |
| S:L2_spec_ru.md | 1185 | `Нет ни регистрации `sys\operand`, ни отдельной таблицы имён…` | В |  | словесное описание без записи |
| S:L2_spec_ru.md | 1199 | `результата выражения с надлежащим временем жизни. Подходяще…` | В |  | словесное описание без записи |
| S:L2_spec_ru.md | 1205 | `чтобы переинтерпретировать цель как произвольный результат.…` | Б | нет | pointer record |
| S:L2_spec_ru.md | 1269 | `void — не нулевой @.` | Г |  | без указательного контекста: void |
| S:L2_spec_ru.md | 1278 | `во всех остальных поддерживаемых позициях принимаются оба о…` | Г |  | без указательного контекста: универсальн |
| S:LMX_grammar.en.md | 268 | `The two-field `int: i 5` and typed-head `@Model: ptr Other`…` | А | да | pointer record |
| S:LMX_grammar.en.md | 883 | `Heads `@:`, `@@:`, `@@@:` and further depths use one parame…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:LMX_grammar.ru.md | 41 | `**Текущее расширение:** [типы, универсальные последовательн…` | Г |  | без указательного контекста: универсальн |
| S:LMX_grammar.ru.md | 51 | `Грамматическое правило универсально в пределах своей област…` | Г |  | без указательного контекста: универсальн |
| S:LMX_grammar.ru.md | 148 | `Восьмеричный escape поглощает до трёх цифр, `\x` — следующи…` | Г |  | без указательного контекста: универсальн |
| S:LMX_grammar.ru.md | 268 | `Двухполевая `int: i 5` и типизированная голова `@Model: ptr…` | А | да | pointer record |
| S:LMX_grammar.ru.md | 469 | `Это универсальные структурные действия, не особые правила `…` | В |  | словесное описание без записи |
| S:LMX_grammar.ru.md | 526 | ``return` на уровне тела не становится универсальным отсекат…` | В |  | словесное описание без записи |
| S:LMX_grammar.ru.md | 670 | ``return`, `return: value`, `until: condition` являются канд…` | В |  | словесное описание без записи |
| S:LMX_grammar.ru.md | 859 | `Головы `@:`, `@@:`, `@@@:` и следующие глубины используют о…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:LMX_grammar.ru.md | 897 | `Типовые головы `int`, `char`, `size_t` и другие не требуют …` | Г |  | без указательного контекста: универсальн |
| S:LMX_grammar.ru.md | 1442 | `промежуточный универсальный Array ради последующей конверси…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.en.md | 221 | `The ordinary Array/Structure value overload `sys\descriptor…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.en.md | 278 | `An empty Structure is a present value with zero fields. It …` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 364 | `The numeric contract chain is flag → nonnegative integer → …` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 424 | `Named receiving places use the ordinary admission contract.…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.en.md | 526 | `Source notation constructs the complete graph of written fo…` | А | да | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 693 | `An assignment updates resolved primitive or reference-varia…` | А | нет | pointer record |
| S:LMX_semantics.en.md | 700 | `A place with a requirement is declared by the receiver's ow…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 708 | `The author-approved prefix forms are `@Model: p`, `@int: le…` | Б | да | pointer record |
| S:LMX_semantics.en.md | 712 | `Array and pointer constructors are prefixes in every TYPE p…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 714 | `A typed reference declaration is `@Model: ptr Other`, and `…` | А | да | pointer record |
| S:LMX_semantics.en.md | 722 | `A structural name is a constant binding. `Struct1 := Struct…` | Б | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 773 | `Suppose `myModel` denotes an existing Structure satisfying …` | Б | да | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 775 | `A repeated declaration at the same CODE level with no new c…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 784 | `A method reference is assigned through `@`, which comes fir…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 786 | `Unary `@ptr` selects the address of the variable cell ptr, …` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 788 | `Candidate conversion and admission follow the receiving con…` | А | нет | pointer record |
| S:LMX_semantics.en.md | 878 | `VALUE, NAME, TYPE, DATA, BODY/RAW and PLACE roles remain di…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 902 | `A positional callable-signature requirement remains a diffe…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 1028 | `For an unknown reference such as `@void`, if the available …` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 1282 | `The method returns its ordinary declared value: `return: in…` | В |  | словесное описание без записи |
| S:LMX_semantics.en.md | 1372 | `/ O09 / `@: ptr add` with a suitable method / An ordinary r…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 1688 | `A signature describes inputs and the result; it is not an e…` | Б | да | pointer record |
| S:LMX_semantics.en.md | 1768 | `Other data cannot be substituted by the call itself: for an…` | В |  | словесное описание без записи |
| S:LMX_semantics.en.md | 1967 | `The head `@SumSignature` supplies the signature requirement…` | А | нет | pointer record |
| S:LMX_semantics.en.md | 2609 | `Reading a computed place by a bare name is the work of the …` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 2832 | `An ordinary Array has a stable descriptor identity. `[]T` o…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.en.md | 3020 | `An L3 pointer to an Array element has a type distinct from …` | В |  | словесное описание без записи |
| S:LMX_semantics.en.md | 3032 | `A Structure and `Array<@>` are addressed identically. `S[i]…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.en.md | 3218 | `A reference receiver can retain a factory result, for examp…` | А | нет | pointer record |
| S:LMX_semantics.en.md | 3334 | `In the namespace of `Use` three root constant names are add…` | Б | да | pointer record |
| S:LMX_semantics.en.md | 3349 | `The argument of `sys\toLmx(S)` selects the saved Structure.…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.en.md | 3999 | `A dense Array retains its physical representation and must …` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.en.md | 4025 | `dereference/consumption rules. A procedure result is an exp…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.en.md | 4142 | `Canonical void denotes no result; `@`, `uninit:@`, null and…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 4193 | `/ `apply` / arbitrary actual record vector; result record i…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 4235 | `/ `trace` / arbitrary signature, events retain typed args/r…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 4236 | `/ `contract` / same signature, pre(args), post(args,result)…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 4528 | `sets the number N of input positions, their full requiremen…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 4555 | `result is returned by R/void; otherwise for every stage i f…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 4559 | `returned by the final R/void, otherwise the actual result b…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.en.md | 4635 | `/ A20 / Mixed types, an array, a Structure, a callable, a v…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.en.md | 4647 | `/ B06 / The final R is a callable; separately a Structure, …` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 3 | `**И данные, и исполняемые тела являются массивами**, предст…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 7 | `**Текущее расширение:** [типы, универсальные последовательн…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 70 | `Каждое правило языка универсально в своей объявленной облас…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 143 | `Проверки возвращают диагностики и используют работающий код…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 189 | `Перегрузка обычного значения Array/Structure `sys\descripto…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.ru.md | 246 | `Пустая структура — присутствующее значение с нулём полей. О…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 248 | ``None` — контекстное значение: его представление задаёт ожи…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 332 | `Численная цепочка контрактов: флаг → неотрицательное целое …` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 392 | `Именованное принимающее место проверяется по общему контрак…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.ru.md | 494 | `Исходная запись строит полный граф записанных форм: объявле…` | А | да | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 611 | `Присваивание обновляет разрешённые места примитивов или пер…` | А | нет | pointer record |
| S:LMX_semantics.ru.md | 618 | `Место с требованием объявляется собственной формой аргумент…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 626 | `Утверждённые автором префиксные формы — `@Model: p`, `@int:…` | Б | да | pointer record |
| S:LMX_semantics.ru.md | 630 | `Все конструкторы массива и указателя в TYPE пишутся слева и…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 632 | `Типизированное объявление ссылки — `@Model: ptr Other`, а `…` | А | да | pointer record |
| S:LMX_semantics.ru.md | 640 | `Структурное имя — это константное связывание. `Struct1 := S…` | Б | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 691 | `Пусть `myModel` обозначает существующую Structure, удовлетв…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 693 | `Повторное объявление на том же уровне CODE без нового канди…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 702 | `Ссылка на метод присваивается через `@`, который стоит перв…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 704 | `Унарное `@ptr` выбирает адрес ячейки переменной ptr, отличн…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 706 | `Преобразование кандидата и его допуск следуют контракту при…` | А | нет | pointer record |
| S:LMX_semantics.ru.md | 793 | `Каждый ресивер уже структурно допустим в Expression. Трансл…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 812 | `Позиционное требование сигнатуры вызываемого остаётся отдел…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 940 | `Для неизвестной ссылки, например `@void`, если по доступном…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 1200 | `Метод возвращает своё обычное объявленное значение: `return…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 1260 | `Существующее каноническое представление имени и таблица слу…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 1290 | `/ O09 / `@: ptr add` при подходящем методе / Обычная ссылка…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 1439 | ``left := right` записывает уже разрешённое место; неизвестн…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 1585 | `Сигнатура описывает входы и результат; она не является испо…` | Б | да | pointer record |
| S:LMX_semantics.ru.md | 1665 | `Подставить другие данные самим вызовом нельзя: для другой к…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 1712 | `**Получение ссылки на корень.** Если доступная Structure `c…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 1735 | ``::` сохраняет этот объявляющий контракт и в CODE Expressio…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 1784 | `Голова `@SumSignature` задаёт требование сигнатуры; её аргу…` | А | нет | pointer record |
| S:LMX_semantics.ru.md | 1854 | ``dynamic: x` в настоящем DATA/parent входит в обычное число…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 1997 | `Любая Structure `C` компилируется общим механизмом тела и к…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 2157 | `Форма без явно указанного типа — полноценное объявление с в…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 2426 | `Чтение вычисляемого места по голому имени — работа вызова: …` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 2466 | `универсальной упаковки actuals или графового кадра ради орг…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 2500 | `Кадры `data` и `code` не публикуются в граф. Удаляются load…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 2516 | ``match` выбирает подходящую ветвь по выраженным шаблонам. В…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 2641 | `Обычный Array имеет устойчивую идентичность дескриптора. `[…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics.ru.md | 2832 | `L3-указатель на элемент массива имеет отличный от сырого L2…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 2844 | `Structure и `Array<@>` адресуются одинаково. `S[i]` читает …` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.ru.md | 2915 | ``reduce` и включающий/исключающий `scan` сохраняют свои явн…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 3030 | `Ресивер-ссылка может сохранить результат фабрики, например …` | А | нет | pointer record |
| S:LMX_semantics.ru.md | 3146 | `В namespace `Use` добавляются три корневых константных имен…` | Б | да | pointer record |
| S:LMX_semantics.ru.md | 3161 | `Аргумент `sys\toLmx(S)` задаёт сохраняемую структуру. Для L…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.ru.md | 3270 | `Маршрут, полномочия, срок жизни и допустимые эффекты предст…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 3399 | `Исходный профиль отправляет полный документ LMX методом POS…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 3767 | `Плотный Array сохраняет своё физическое представление, и ег…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics.ru.md | 3777 | ``apply` и универсальный API коллекций и контейнеров передаю…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 3779 | `Граница общего вызова сохраняет обычные допуск, преобразова…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 3838 | `void означает отсутствие результата; `@`, `uninit:@`, null …` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 3864 | `/ `apply` / произвольный вектор записей фактических аргумен…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 3871 | `/ `map` / универсальная последовательность, обычный допуск …` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 3872 | `/ `filter` / универсальная последовательность; устойчивый о…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 3906 | `/ `trace` / произвольная сигнатура, события сохраняют типиз…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 3907 | `/ `contract` / та же сигнатура, pre(args), post(args,result…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 3915 | `/ `list` / вход — универсальная последовательность, неглубо…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 3916 | `/ `bind` / bind для универсальной последовательности, без и…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 3983 | `Полные текущие имена, сигнатуры, принимающие роли и исходни…` | В |  | словесное описание без записи |
| S:LMX_semantics.ru.md | 4031 | `Конструктору, которому даны только типы и нет исходного F, …` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 4058 | ``uncurry(curried; contract; failures)` сохраняется. Явный п…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 4062 | `При вызове результата U: сохраняются обычные подготовка акт…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 4071 | `Сгенерированный текст не переразбирается при каждом вызове.…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 4073 | `После семантической приёмки сравниваются прямой F, пустой и…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics.ru.md | 4101 | `/ A20 / Смешанные типы, массив, Structure, callable, void-r…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 4113 | `/ B06 / Окончательный R — callable; отдельно Structure, при…` | Г |  | без указательного контекста: void |
| S:LMX_semantics.ru.md | 4165 | `[Текущая единая глава](CORE_SEQUENCES_REGEX.ru.md) применяе…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics_guide.en.md | 113 | `@: ptr         # void reference without an initial address` | В |  | словесное описание без записи |
| S:LMX_semantics_guide.en.md | 114 | `@: ptr 0       # void reference with an explicit null addre…` | В |  | словесное описание без записи |
| S:LMX_semantics_guide.en.md | 115 | `@: ptr myModel       # void pointer to the Structure myModel` | Б | да | pointer record, второе слово строчное |
| S:LMX_semantics_guide.en.md | 292 | `Lmx **, size_t *, void **. Omitting the argument selects th…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics_guide.en.md | 391 | ``myFunc()` directly calls a declared method. After `@: ptr …` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics_guide.en.md | 392 | ``ptr()` calls through the pointer; repeated `@: ptr otherFu…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics_guide.en.md | 477 | `and actual candidate. The ordinary universal-reference init…` | Б | нет | pointer record |
| S:LMX_semantics_guide.en.md | 997 | `In CODE, `@: add5 makeAdder(5)` explicitly calls the factor…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics_guide.en.md | 1021 | `@: product Product` | А | нет | pointer record |
| S:LMX_semantics_guide.en.md | 1288 | `@: ptr SomeStructure` | А | нет | pointer record |
| S:LMX_semantics_guide.en.md | 1391 | `value, `@: result trampoline(first)` followed by `int: answ…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics_guide.ru.md | 3 | `**Текущее расширение:** [типы, универсальные последовательн…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics_guide.ru.md | 117 | `@: ptr         # void reference without an initial address` | В |  | словесное описание без записи |
| S:LMX_semantics_guide.ru.md | 118 | `@: ptr 0       # void reference with an explicit null addre…` | В |  | словесное описание без записи |
| S:LMX_semantics_guide.ru.md | 119 | `@: ptr myModel       # void pointer to the Structure myModel` | Б | да | pointer record, второе слово строчное |
| S:LMX_semantics_guide.ru.md | 298 | `*, void **. Без аргумента выбираются данные текущего вызова…` | Г |  | void в значении C (функция или тип) |
| S:LMX_semantics_guide.ru.md | 397 | ``myFunc()` напрямую вызывает объявленный метод. После `@: p…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics_guide.ru.md | 398 | ``@: ptr otherFunc` в CODE назначает другой совместимый мето…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics_guide.ru.md | 449 | `Запуск всегда исполняет корень как обычный L3 Thread без DA…` | В |  | словесное описание без записи |
| S:LMX_semantics_guide.ru.md | 478 | `Типизированная голова `@SumSignature` задаёт требование; её…` | Б | нет | pointer record |
| S:LMX_semantics_guide.ru.md | 604 | ``dynamic: int: x` сочетает разрешение динамики с обычным об…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics_guide.ru.md | 991 | `В CODE `@: add5 makeAdder(5)` явно вызывает фабрику и сохра…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:LMX_semantics_guide.ru.md | 1016 | `@: product Product` | А | нет | pointer record |
| S:LMX_semantics_guide.ru.md | 1071 | `конфликтов и маркер отсутствующей ячейки задаёт выбранный п…` | Г |  | без указательного контекста: универсальн |
| S:LMX_semantics_guide.ru.md | 1224 | `ссылку без скрытого дополнительного разыменования. Логическ…` | В |  | словесное описание без записи |
| S:LMX_semantics_guide.ru.md | 1278 | `@: ptr SomeStructure` | А | нет | pointer record |
| S:LMX_semantics_guide.ru.md | 1361 | ``trampoline` также возвращает типизированную ссылку на запи…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:MONADIC_OPERATIONS.md | 73 | `@: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| S:MONADIC_OPERATIONS.md | 74 | `@: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| S:MONADIC_OPERATIONS.md | 75 | `@: inputs FxKernel\signatureData(` | А | да | pointer record |
| S:MONADIC_OPERATIONS.md | 82 | `@: resultType FxKernel\normalizeType(FxTypeTokens\reference…` | А | да | pointer record |
| S:MONADIC_OPERATIONS.md | 83 | `@: failures FxCaptureFailures\names()` | А | да | pointer record |
| S:MONADIC_OPERATIONS.md | 87 | `@: shape FxKernel\signature(constructor)` | А | да | pointer record |
| S:MONADIC_OPERATIONS.md | 91 | `@: outputs FxKernel\signatureData((); resultType; ())` | А | да | pointer record |
| S:MONADIC_OPERATIONS.md | 105 | `@: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| S:MONADIC_OPERATIONS.md | 223 | `Публичный одиночный alias `bind` заменить публикацией семей…` | Г |  | без указательного контекста: универсальн |
| S:MONADIC_OPERATIONS.md | 266 | `@: result FxSeqBind\bind(items := input; next := next)` | А | нет | pointer record |
| S:MONADIC_OPERATIONS.md | 270 | `const: @: bind FxAsOperand\asOperand(FxListBind\bind; sys\p…` | А | нет | pointer record |
| S:NAMING_2026-11-22.md | 81 | `The exact word `replaceRange` occurs in [Kotlin's text API]…` | Г |  | без указательного контекста: void |
| S:NAMING_2026-11-22.md | 143 | `Apply the approved map once to current LMX declarations, re…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:OPERATION_FORMS.md | 16 | `6. Сохранить фактические типы, named actuals, динамическое …` | Г |  | без указательного контекста: универсальн |
| S:OPERATION_FORMS.md | 125 | `/ Callable → operand / `FxAsOperand` в [coreStandardLisp.lm…` | Г |  | без указательного контекста: void |
| S:OPERATION_FORMS.md | 165 | `/ Обычные callable, библиотека, math/provider methods / VAL…` | Г |  | без указательного контекста: void |
| S:OPERATION_FORMS.md | 176 | `/ `return` / DATA: TYPE результата. CODE: VALUE/void и выхо…` | Г |  | без указательного контекста: void |
| S:OPERATION_FORMS.md | 227 | `/ VALUE / Настоящий тип, без универсального разыменования. /` | Г |  | без указательного контекста: универсальн |
| S:OPERATION_FORMS.md | 228 | `/ Void / Отсутствие значения, без подставленного нуля/конте…` | Г |  | без указательного контекста: void |
| S:OPERATION_FORMS.md | 357 | `При таком построении сохраняются точный R/void, defaults, `…` | Г |  | без указательного контекста: void |
| S:OPERATION_FORMS.md | 387 | `/ Результат / Точное R/void/FIELD STREAM/transfer/suspensio…` | Г |  | без указательного контекста: void |
| S:OPERATOR_DEPTH.en.md | 53 | `@: myOperator DepthProbe\read` | А | нет | pointer record |
| S:OPERATOR_DEPTH.en.md | 89 | `@: cells A * B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.en.md | 91 | `@: sameCells A .(0)* B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.en.md | 93 | `@: explicitCells A .(2)* B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.en.md | 95 | `@: rows A .(1)[*] B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.en.md | 97 | `@: product A [*] B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.en.md | 123 | `Ready Array targets retain count, shape and identity. Ordin…` | Г |  | без указательного контекста: void |
| S:OPERATOR_DEPTH.ru.md | 35 | `Это DATA-фрагмент транспорта, не полный шаблон операнда. От…` | Г |  | без указательного контекста: универсальн |
| S:OPERATOR_DEPTH.ru.md | 53 | `@: myOperator DepthProbe\read` | А | нет | pointer record |
| S:OPERATOR_DEPTH.ru.md | 89 | `@: cells A * B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.ru.md | 91 | `@: sameCells A .(0)* B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.ru.md | 93 | `@: explicitCells A .(2)* B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.ru.md | 95 | `@: rows A .(1)[*] B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.ru.md | 97 | `@: product A [*] B` | А | нет | pointer record |
| S:OPERATOR_DEPTH.ru.md | 123 | `Готовый Array назначения сохраняет длину, форму и идентично…` | Г |  | без указательного контекста: void |
| S:README.md | 58 | `**Pointer and Array declarations.** `@: ptr myModel` declar…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:RESTORATION_2026-11-23.md | 40 | `В частности, один внутренний цикл сравнения единиц обслужив…` | Г |  | без указательного контекста: универсальн |
| S:REVISION_2026-11-22.md | 12 | `- Current declarations use composed postfix heads: `type[]:…` | Б | нет | pointer record |
| S:SIGNATURE_EXPRESSION_REVIEW.md | 93 | ``PASS_ARGS_AS_IS 1` — отдельный договор передачи исходных в…` | Г |  | без указательного контекста: универсальн |
| S:TENSOR_EXPRESSIONS.md | 190 | `Общий транспорт передаёт объявленный `int: depth`. **Описан…` | Г |  | без указательного контекста: универсальн |
| S:TENSOR_EXPRESSIONS.md | 201 | `@: components A * B` | А | нет | pointer record |
| S:TENSOR_EXPRESSIONS.md | 202 | `@: sameComponents A .(0)* B` | А | нет | pointer record |
| S:TENSOR_EXPRESSIONS.md | 203 | `@: explicitComponents A .(2)* B` | А | нет | pointer record |
| S:TENSOR_EXPRESSIONS.md | 204 | `@: rowDots A .(1)[*] B` | А | нет | pointer record |
| S:TENSOR_EXPRESSIONS.md | 205 | `@: matrixProduct A [*] B` | А | нет | pointer record |
| S:TENSOR_EXPRESSIONS.md | 290 | `@: reduce min` | А | нет | pointer record, второе слово строчное |
| S:TENSOR_EXPRESSIONS.md | 461 | ``[op ()] A` не является универсальной identity для любого o…` | Г |  | без указательного контекста: универсальн |
| S:TENSOR_EXPRESSIONS.md | 967 | `Для `0×0` результат — допустимая единица. Проверка `det(A)=…` | Г |  | без указательного контекста: универсальн |
| S:TENSOR_EXPRESSIONS.md | 1496 | `Системный `parent` Array содержит полный требуемый instance…` | В |  | словесное описание без записи |
| S:TENSOR_EXPRESSIONS.md | 1584 | `Шаблон показывает читающий контекст. Writable-профиль добав…` | В |  | словесное описание без записи |
| S:TENSOR_EXPRESSIONS.md | 2051 | `@: booleanProduct A [& 1:0; reduce := `/`] B` | А | нет | pointer record |
| S:TENSOR_EXPRESSIONS.md | 2053 | `@: gf2Product A [& 1:0; reduce := `^`] B` | А | нет | pointer record |
| S:TENSOR_EXPRESSIONS.md | 2066 | ``1 & 2 = 0`, хотя оба числа ненулевые. Поэтому первая форма…` | Г |  | без указательного контекста: универсальн |
| S:TENSOR_EXPRESSIONS.md | 2109 | `@: sameAddress P [= ()] Q` | А | да | pointer record |
| S:TENSOR_EXPRESSIONS.md | 2245 | ``[]@` не следует путать с произвольным неописанным C `void*…` | Г |  | void в значении C (функция или тип) |
| S:TENSOR_EXPRESSIONS.md | 2251 | `Для всех таблиц стандартных Map-профилей действуют единые п…` | Г |  | без указательного контекста: универсальн |
| S:TENSOR_EXPRESSIONS.md | 2539 | `/ OP183 / `format`, `parse` / D / 1 + base/profile/argument…` | В |  | словесное описание без записи |
| S:TENSOR_EXPRESSIONS.md | 2700 | `/ R016 / Пересечение множеств / Явный универсум либо первая…` | Г |  | без указательного контекста: универсальн |
| S:TENSOR_EXPRESSIONS.md | 2904 | `/ ALG041 / Все пары удовлетворяют предикату / `predicate(a,…` | Г |  | без указательного контекста: универсальн |
| S:TYPE_DECLARATION_FORMS.md | 167 | `## 3. Universal references are still ordinary value declara…` | В |  | словесное описание без записи |
| S:TYPE_DECLARATION_FORMS.md | 170 | `@: model Model` | А | нет | pointer record |
| S:TYPE_DECLARATION_FORMS.md | 171 | `@: resource Resource` | А | нет | pointer record |
| S:TYPE_DECLARATION_FORMS.md | 174 | `Both declarations create void pointers. `Model` and `Resour…` | Б | да | словесная форма рядом с записью |
| S:TYPE_DECLARATION_FORMS.md | 175 | `For another example, let `myModel` denote a Structure satis…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:TYPE_DECLARATION_FORMS.md | 176 | ``ptr` is a void pointer to that Structure. In `@Model: ptr …` | Б | да | словесная форма рядом с записью |
| S:TYPE_DECLARATION_FORMS.md | 179 | ``@: Model p`: `Model` names the void-pointer place and `p` …` | Б | да | pointer record в предложении (обратные кавычки) |
| S:TYPE_DECLARATION_FORMS.md | 195 | `/ Value initializers / Genuine `@: model Model` and `@: res…` | Б | нет | pointer record |
| S:TYPE_REFERENCES.md | 18 | `запись арены, а поле `type` этой записи хранит ссылку на от…` | В |  | словесное описание без записи |
| S:TYPE_REFERENCES.md | 137 | `универсальное обозначение числового адреса его payload. Уже…` | Г |  | без указательного контекста: универсальн |
| S:examples/array_expressions/README.md | 62 | `Во всех трёх вызовах scale=2 и bias=1 передаются явными арг…` | В |  | словесное описание без записи |
| S:examples/array_storage/004_ordinary_structure_paths.lm3 | 6 | `@: field Values` | А | нет | pointer record |
| S:examples/array_storage/004_ordinary_structure_paths.lm3 | 9 | `@: struct2 Branch` | А | нет | pointer record |
| S:examples/array_storage/README.md | 185 | `@: field Values` | А | нет | pointer record |
| S:examples/array_storage/README.md | 188 | `@: struct2 Branch` | А | нет | pointer record |
| S:examples/array_storage/doc_examples/src/array_storage__004_ordinary_structure_paths.lm3 | 6 | `@: field Values` | А | нет | pointer record |
| S:examples/array_storage/doc_examples/src/array_storage__004_ordinary_structure_paths.lm3 | 9 | `@: struct2 Branch` | А | нет | pointer record |
| S:examples/assignment_forms/002_reference_rebinding.lm3 | 7 | `@: selected source` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/002_reference_rebinding.lm3 | 8 | `@: original selected` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/003_element_assignment_identity.lm3 | 7 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/017_nested_places.lm3 | 9 | `@: selected first` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/021_flat_row_places.lm3 | 6 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/022_flat_fused_places.lm3 | 6 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/README.md | 94 | `@: selected source` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/README.md | 95 | `@: original selected` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/README.md | 116 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/README.md | 293 | `Минимальный fuse создаёт один свежий финальный Array без вн…` | В |  | словесное описание без записи |
| S:examples/assignment_forms/README.md | 345 | `@: selected first` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/README.md | 384 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/README.md | 405 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__002_reference_rebinding.lm3 | 7 | `@: selected source` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__002_reference_rebinding.lm3 | 8 | `@: original selected` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__003_element_assignment_identity.lm3 | 7 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__017_nested_places.lm3 | 9 | `@: selected first` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__021_flat_row_places.lm3 | 6 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:examples/assignment_forms/doc_examples/src/assignment_forms__022_flat_fused_places.lm3 | 6 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:implementation-notes.en.md | 56 | `/ User operands / Ordinary method with left/depth/right and…` | В |  | словесное описание без записи |
| S:implementation-notes.en.md | 511 | `ordinary physical5/6/9 native in M14 and arbitrary models/v…` | Г |  | без указательного контекста: void |
| S:implementation-notes.en.md | 545 | `common `void **` graph-slot access, and full inter-arena co…` | Г |  | void в значении C (функция или тип) |
| S:implementation-notes.en.md | 655 | `(`pack: merge(...)`) and for a formal or field whose intend…` | Б | да | pointer record |
| S:implementation-notes.en.md | 897 | `None/void have no cells, FILE remains opaque without a gues…` | Г |  | без указательного контекста: void |
| S:implementation-notes.en.md | 1305 | `give `@: g f1` and `@: h f1`, the target's name does not ch…` | А | да | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.en.md | 1344 | `builds: the name receives the result; a copy of one operand…` | А | да | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.en.md | 1381 | `and 18 such forms. The text did not confirm 76 sites (762 r…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.en.md | 1412 | `translates are named by a `bootstrap` run with `L2_COLON_WR…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.en.md | 1444 | `themselves were rewritten by hand into the forms of the sam…` | А | нет | pointer record |
| S:implementation-notes.en.md | 1445 | ``@: Other Answers`; 15 more writes stand behind the point o…` | А | нет | pointer record |
| S:implementation-notes.en.md | 1450 | `and pointer variables declared by `@: ptr T` are assigned -…` | А | нет | pointer record |
| S:implementation-notes.en.md | 1478 | `with an unknown head declares a Structure with its tail ins…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.en.md | 1749 | ``Name: merge(...)` still declares the holder of the result …` | А | нет | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.en.md | 1804 | `(`int: arg default`, `@: arg Template`). A launch form of a…` | А | нет | pointer record |
| S:implementation-notes.en.md | 1809 | `not executed there; a pointer variable holds the result, `@…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.ru.md | 5 | `**Текущее расширение:** [типы, универсальные последовательн…` | Г |  | без указательного контекста: универсальн |
| S:implementation-notes.ru.md | 50 | `/ Пользовательские операнды / Обычный метод с left/depth/ri…` | В |  | словесное описание без записи |
| S:implementation-notes.ru.md | 52 | `/ Хранение и native / Типизированные записи, общие Array пе…` | В |  | словесное описание без записи |
| S:implementation-notes.ru.md | 242 | `исполнителя, ранний проход значений по умолчанию или новая …` | Г |  | без указательного контекста: универсальн |
| S:implementation-notes.ru.md | 465 | `models/void/depth/Array в M13 остаются OPEN. Свидетельство …` | Г |  | без указательного контекста: void |
| S:implementation-notes.ru.md | 496 | `открытыми. В частности, типизированные ячейки машинного ука…` | Г |  | void в значении C (функция или тип) |
| S:implementation-notes.ru.md | 603 | `записывается `(int: a 5)`. То же относится к имени, которое…` | Б | да | pointer record |
| S:implementation-notes.ru.md | 786 | `(§3.2): None/void не имеют ячеек; FILE остаётся непрозрачны…` | Г |  | без указательного контекста: void |
| S:implementation-notes.ru.md | 1188 | ``@: g f1` и `@: h f1`, имя цели не меняется (`h(2)` = 21, о…` | А | да | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.ru.md | 1226 | `названа и удерживается через `@: name merge(...)`. Голова, …` | А | да | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.ru.md | 1261 | `76 мест (762 строки): 61 — это форма ресивера `@: place val…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.ru.md | 1288 | `только сборка поколения, называются прогоном `bootstrap` с …` | А | нет | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.ru.md | 1317 | `место, переписаны вручную в формы той же нормы — `var := D\…` | А | нет | pointer record |
| S:implementation-notes.ru.md | 1322 | `объявленные `@: ptr T`, присваиваются, — и особое имя `var`…` | А | нет | pointer record |
| S:implementation-notes.ru.md | 1346 | `неизвестной головой объявляет Structure с хвостом внутри, с…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.ru.md | 1594 | `держателя результата структурной формой (перевод в `@: R me…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:implementation-notes.ru.md | 1649 | `именованный аргумент, а формальные аргументы объявляются ре…` | А | нет | pointer record |
| S:implementation-notes.ru.md | 1654 | `исполняется; результат держит переменная-указатель, `@: nam…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:kernel-implementation.en.md | 231 | `/ Array of T / The same Lmx descriptor; its TypeRef supplie…` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.en.md | 333 | `header start, preceded by the record's TypeRef. Structure a…` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.en.md | 336 | `a block of `void *` slots cannot be reinterpreted as an arb…` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.en.md | 338 | `An L2 slot/element address is `void **`/`T *` and remains v…` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.en.md | 349 | ``Lmx **` for parent, `size_t *` for length, and `void **` f…` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.en.md | 453 | `source requirements. None/void has no cell; an opaque FILE …` | Г |  | без указательного контекста: void |
| S:kernel-implementation.en.md | 463 | `semantic conversion. Ordinary graph slots remain `void *`; …` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.en.md | 538 | ``@: ptr Struct` stores an ordinary reference; `@Struct` in …` | Б | нет | pointer record |
| S:kernel-implementation.en.md | 623 | `template do not overlay parent(C). A two-argument `@: p Mod…` | А | да | pointer record |
| S:kernel-implementation.en.md | 1154 | `/ Operand registration, old single args-array operand ABI, …` | В |  | словесное описание без записи |
| S:kernel-implementation.en.md | 1286 | `nested type requirements, semantic order and exact result/v…` | Г |  | без указательного контекста: void |
| S:kernel-implementation.en.md | 1350 | `includes mixed payload types, arbitrary finite arity, void,…` | Г |  | без указательного контекста: void |
| S:kernel-implementation.ru.md | 13 | `**Текущее расширение:** [типы, универсальные последовательн…` | Г |  | без указательного контекста: универсальн |
| S:kernel-implementation.ru.md | 154 | `и не универсально sizeof(size_t). Адрес p выравнивается для…` | В |  | словесное описание без записи |
| S:kernel-implementation.ru.md | 212 | `/ Array of T / Тот же дескриптор Lmx; TypeRef задаёт полное…` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.ru.md | 311 | `стоит TypeRef записи. Structure и Array<@> хранят элементы …` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.ru.md | 313 | `Числовой Array<T> хранит T плотно; блок элементов `void *` …` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.ru.md | 316 | `Адрес элемента в L2 — `void **`/`T *`; он остаётся действит…` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.ru.md | 325 | `для length и `void **` для storage. Без явного S выбирается…` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.ru.md | 422 | `None/void не имеет ячейки; непрозрачному FILE не назначаетс…` | Г |  | без указательного контекста: void |
| S:kernel-implementation.ru.md | 432 | `остаются `void *`; доступ к ним через `Lmx **` не меняет фа…` | Г |  | void в значении C (функция или тип) |
| S:kernel-implementation.ru.md | 472 | `Нет ни регистрации `sys\operand`, ни отдельного реестра имё…` | В |  | словесное описание без записи |
| S:kernel-implementation.ru.md | 488 | `копии аргументов или универсальные обёртки значений. Обычны…` | В |  | словесное описание без записи |
| S:kernel-implementation.ru.md | 489 | `— одинаково для обычных и операторных вызовов. Выражение не…` | В |  | словесное описание без записи |
| S:kernel-implementation.ru.md | 501 | ``@: ptr Struct` сохраняет обычную ссылку; `@Struct` в адрес…` | Б | нет | pointer record |
| S:kernel-implementation.ru.md | 567 | `накладываются на parent(C). Двухаргументная форма `@: p Mod…` | А | да | pointer record |
| S:kernel-implementation.ru.md | 606 | ``dynamic: int: x` сочетает разрешение динамики с обычным об…` | Г |  | без указательного контекста: универсальн |
| S:kernel-implementation.ru.md | 696 | `строковые значения — это обычные char Array и не интернирую…` | В |  | словесное описание без записи |
| S:kernel-implementation.ru.md | 977 | `аргументами места и контекста. Ему не нужно упаковывать гра…` | Г |  | без указательного контекста: универсальн |
| S:kernel-implementation.ru.md | 978 | `call или использовать универсальный трамплин. Динамический …` | Г |  | без указательного контекста: универсальн |
| S:kernel-implementation.ru.md | 1048 | `/ Регистрация операндов, прежний ABI операндов с одним масс…` | В |  | словесное описание без записи |
| S:kernel-implementation.ru.md | 1164 | `вложенные требования типов, смысловой порядок и точный резу…` | Г |  | без указательного контекста: void |
| S:kernel-implementation.ru.md | 1194 | `стать настоящим нативным методом без обязательного универса…` | В |  | словесное описание без записи |
| S:kernel-implementation.ru.md | 1196 | `Порождённые входы адаптера следуют целевому контракту из ра…` | Г |  | без указательного контекста: универсальн |
| S:kernel-implementation.ru.md | 1198 | `Универсальные API записей раскрывают FxCallFailure с исходн…` | Г |  | без указательного контекста: универсальн |
| S:kernel-implementation.ru.md | 1210 | `произвольную конечную арность, void, нульарные функции, пол…` | Г |  | без указательного контекста: void |
| S:patterns/01_iterator_comparison.md | 17 | `Структура задаёт общий DATA связанных методов. Метод обраща…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/01_iterator_comparison.md | 134 | `static void iterate(IntSupplier iteration, IntConsumer body…` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_iterator_comparison.md | 175 | `void iterate(std::function<int()> iteration, std::function<…` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_iterator_comparison.md | 216 | `static void Iterate(Func<int> iteration, Action<int> body) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_iterator_comparison.md | 255 | `function iterate(iteration: () => number, body: (item: numb…` | Г |  | без указательного контекста: void |
| S:patterns/01_ui_and_navigation/001_mvc_comparision.md | 22 | `@: model Model` | А | нет | pointer record |
| S:patterns/01_ui_and_navigation/001_mvc_comparision.md | 28 | `@: model Model` | А | нет | pointer record |
| S:patterns/01_ui_and_navigation/001_mvc_comparision.md | 73 | `public void Increment() { Count++; }` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_ui_and_navigation/001_mvc_comparision.md | 83 | `public void Click() { model.Increment(); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_ui_and_navigation/002_mvp_comparision.md | 26 | `@: model Model` | А | нет | pointer record |
| S:patterns/01_ui_and_navigation/002_mvp_comparision.md | 27 | `@: view Screen` | А | нет | pointer record |
| S:patterns/01_ui_and_navigation/002_mvp_comparision.md | 48 | `interface View { show(value: number): void; }` | Г |  | без указательного контекста: void |
| S:patterns/01_ui_and_navigation/002_mvp_comparision.md | 75 | `interface IView { void Show(int value); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_ui_and_navigation/002_mvp_comparision.md | 79 | `public void Show(int value) { Shown = value; }` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_ui_and_navigation/002_mvp_comparision.md | 84 | `public void Click(int delta) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_ui_and_navigation/003_mvvm_comparision.md | 25 | `@: changed Screen\show` | А | нет | pointer record |
| S:patterns/01_ui_and_navigation/003_mvvm_comparision.md | 46 | `changed: (value: number) => void = () => {};` | Г |  | без указательного контекста: void |
| S:patterns/01_ui_and_navigation/003_mvvm_comparision.md | 75 | `public void Set(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_ui_and_navigation/004_flux_redux_comparision.md | 74 | `public void Dispatch(Add action) { State = Reduce(State, ac…` | Г |  | void в значении C (функция или тип) |
| S:patterns/01_ui_and_navigation/examples/lmx/001_mvc.lm3 | 7 | `@: model Model` | А | нет | pointer record |
| S:patterns/01_ui_and_navigation/examples/lmx/001_mvc.lm3 | 13 | `@: model Model` | А | нет | pointer record |
| S:patterns/01_ui_and_navigation/examples/lmx/002_mvp.lm3 | 11 | `@: model Model` | А | нет | pointer record |
| S:patterns/01_ui_and_navigation/examples/lmx/002_mvp.lm3 | 12 | `@: view Screen` | А | нет | pointer record |
| S:patterns/01_ui_and_navigation/examples/lmx/003_mvvm.lm3 | 10 | `@: changed Screen\show` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/008_onion_architecture_comparision.md | 49 | `interface Repository { void save(Order order); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/02_architecture_and_boundaries/008_onion_architecture_comparision.md | 52 | `public void save(Order order) { last = order; }` | Г |  | void в значении C (функция или тип) |
| S:patterns/02_architecture_and_boundaries/010_event_driven_architecture_comparision.md | 40 | `interface Delivery { void send(String destination, int quan…` | Г |  | void в значении C (функция или тип) |
| S:patterns/02_architecture_and_boundaries/010_event_driven_architecture_comparision.md | 41 | `static void publish(int quantity, Delivery delivery) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/02_architecture_and_boundaries/010_event_driven_architecture_comparision.md | 47 | `void receiveEvent(int quantity) { total += quantity; }` | Г |  | void в значении C (функция или тип) |
| S:patterns/02_architecture_and_boundaries/014_blackboard_comparision.md | 22 | `@: board Board` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/015_microkernel_comparision.md | 25 | `@: extension Plugins\twice` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/015_microkernel_comparision.md | 52 | `void install(IntUnaryOperator implementation) { extension =…` | Г |  | void в значении C (функция или тип) |
| S:patterns/02_architecture_and_boundaries/093_pipe_implementation_comparision.md | 28 | `@: current value` | А | нет | pointer record, второе слово строчное |
| S:patterns/02_architecture_and_boundaries/093_pipe_implementation_comparision.md | 32 | `@: shape FxKernel\signature(stage)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/examples/lmx/014_blackboard.lm3 | 7 | `@: board Board` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/examples/lmx/015_microkernel.lm3 | 10 | `@: extension Plugins\twice` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/examples/lmx/093_pipe_implementation.lm3 | 9 | `@: current value` | А | нет | pointer record, второе слово строчное |
| S:patterns/02_architecture_and_boundaries/examples/lmx/093_pipe_implementation.lm3 | 13 | `@: shape FxKernel\signature(stage)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/093_pipe_implementation_generalized_comparision.md | 26 | `@: middle FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/093_pipe_implementation_generalized_comparision.md | 35 | `@: a FxKernel\signature(subject := outer)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/093_pipe_implementation_generalized_comparision.md | 36 | `@: b FxKernel\signature(subject := inner)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/093_pipe_implementation_generalized_comparision.md | 39 | `@: contract FxSignatures\make(b\inputTypes; a\resultType)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/093_pipe_implementation_generalized_comparision.md | 43 | `@: failures FxFailures\union(a\throws; b\throws)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/source/lmx/093_pipe_implementation_generalized.lm3 | 11 | `@: middle FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/source/lmx/093_pipe_implementation_generalized.lm3 | 20 | `@: a FxKernel\signature(subject := outer)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/source/lmx/093_pipe_implementation_generalized.lm3 | 21 | `@: b FxKernel\signature(subject := inner)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/source/lmx/093_pipe_implementation_generalized.lm3 | 24 | `@: contract FxSignatures\make(b\inputTypes; a\resultType)` | А | нет | pointer record |
| S:patterns/02_architecture_and_boundaries/extended_comparisons/source/lmx/093_pipe_implementation_generalized.lm3 | 28 | `@: failures FxFailures\union(a\throws; b\throws)` | А | нет | pointer record |
| S:patterns/02_strategy_comparison.md | 17 | `Структура задаёт общий DATA связанных методов. Метод обраща…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/02_strategy_comparison.md | 45 | `@: operation twice` | А | нет | pointer record, второе слово строчное |
| S:patterns/02_strategy_comparison.md | 54 | `@: selected twice` | А | нет | pointer record, второе слово строчное |
| S:patterns/03_domain_and_persistence/017_unit_of_work_comparision.md | 66 | `void Upsert(int id, int cents);` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/017_unit_of_work_comparision.md | 67 | `void Atomic(Action body);` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/017_unit_of_work_comparision.md | 71 | `public void Mark(int id, int cents) => dirty[id] = cents;` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/017_unit_of_work_comparision.md | 72 | `public void Flush() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/018_data_mapper_comparision.md | 68 | `void Write(int id, int cents);` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/019_active_record_comparision.md | 55 | `public interface IDb { void Upsert(int id,int cents); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/019_active_record_comparision.md | 58 | `public void Debit(int amount) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/019_active_record_comparision.md | 62 | `public void Save() => db.Upsert(id,Cents);` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/025_transaction_script_comparision.md | 61 | `void Write(int id,int value);` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/025_transaction_script_comparision.md | 62 | `void Atomic(Action body);` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/025_transaction_script_comparision.md | 65 | `public static void Transfer(IDb db,int fromId,int toId,int …` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/027_service_layer_comparision.md | 53 | `public interface IAccount { void Debit(int amount); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/027_service_layer_comparision.md | 56 | `void Save(IAccount account);` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/027_service_layer_comparision.md | 58 | `public interface IDb { void Atomic(Action body); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/027_service_layer_comparision.md | 60 | `public static void Execute(IDb db,IRepository repository,in…` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/030_query_object_comparision.md | 11 | `**Граница сравнения:** Ядро сценария. Задана только граммат…` | Г |  | без указательного контекста: универсальн |
| S:patterns/03_domain_and_persistence/030_query_object_comparision.md | 45 | `Задана только грамматика диапазона одной колонки; это не ун…` | Г |  | без указательного контекста: универсальн |
| S:patterns/03_domain_and_persistence/030_query_object_comparision.md | 62 | `Задана только грамматика диапазона одной колонки; это не ун…` | Г |  | без указательного контекста: универсальн |
| S:patterns/03_domain_and_persistence/032_value_object_comparision.md | 35 | `@: money MoneyLibrary\immutable\Money` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/033_optimistic_offline_lock_comparision.md | 49 | `public static void Save(IDb db,int id,int version,int cents…` | Г |  | void в значении C (функция или тип) |
| S:patterns/03_domain_and_persistence/094_find_by_id_implementation_comparision.md | 31 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/094_find_by_id_implementation_comparision.md | 32 | `@: accepted FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md | 36 | `@: flag FxApplyPlaces\apply(predicate; frame)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md | 49 | `@: values FxSeqRecords\make(source := predicates)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md | 50 | `@: selected contract` | А | нет | pointer record, второе слово строчное |
| S:patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md | 51 | `@: integerType FxKernel\normalizeType(FxAllOfTypeToken\inte…` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md | 57 | `@: info FxKernel\signature(first)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md | 62 | `@: shape FxKernel\signature(selected)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md | 71 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/096_money_value_equality_implementation_comparision.md | 29 | `@: a FxProjectValue\get(first; projection)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/096_money_value_equality_implementation_comparision.md | 30 | `@: b FxProjectValue\get(second; projection)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/032_value_object.lm3 | 16 | `@: money MoneyLibrary\immutable\Money` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/094_find_by_id_implementation.lm3 | 12 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/094_find_by_id_implementation.lm3 | 13 | `@: accepted FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3 | 17 | `@: flag FxApplyPlaces\apply(predicate; frame)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3 | 30 | `@: values FxSeqRecords\make(source := predicates)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3 | 31 | `@: selected contract` | А | нет | pointer record, второе слово строчное |
| S:patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3 | 32 | `@: integerType FxKernel\normalizeType(FxAllOfTypeToken\inte…` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3 | 38 | `@: info FxKernel\signature(first)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3 | 43 | `@: shape FxKernel\signature(selected)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/095_specification_combinator_implementation.lm3 | 52 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/096_money_value_equality_implementation.lm3 | 10 | `@: a FxProjectValue\get(first; projection)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/examples/lmx/096_money_value_equality_implementation.lm3 | 11 | `@: b FxProjectValue\get(second; projection)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/094_find_by_id_implementation_generalized_comparision.md | 27 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/094_find_by_id_implementation_generalized_comparision.md | 28 | `@: accepted FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md | 32 | `@: flag FxApplyPlaces\apply(predicate; frame)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md | 45 | `@: values FxSeqRecords\make(source := predicates)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md | 46 | `@: selected contract` | А | нет | pointer record, второе слово строчное |
| S:patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md | 47 | `@: integerType FxKernel\normalizeType(FxAllOfTypeToken\inte…` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md | 53 | `@: info FxKernel\signature(first)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md | 58 | `@: shape FxKernel\signature(selected)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md | 67 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/094_find_by_id_implementation_generalized.lm3 | 12 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/094_find_by_id_implementation_generalized.lm3 | 13 | `@: accepted FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3 | 17 | `@: flag FxApplyPlaces\apply(predicate; frame)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3 | 30 | `@: values FxSeqRecords\make(source := predicates)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3 | 31 | `@: selected contract` | А | нет | pointer record, второе слово строчное |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3 | 32 | `@: integerType FxKernel\normalizeType(FxAllOfTypeToken\inte…` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3 | 38 | `@: info FxKernel\signature(first)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3 | 43 | `@: shape FxKernel\signature(selected)` | А | нет | pointer record |
| S:patterns/03_domain_and_persistence/extended_comparisons/source/lmx/095_specification_combinator_implementation_generalized.lm3 | 52 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/03_factory_method_node_prototype_comparison.md | 17 | `Структура задаёт общий DATA связанных методов. Метод обраща…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/03_factory_method_node_prototype_comparison.md | 58 | `@: product Product` | А | нет | pointer record |
| S:patterns/04_adapter_comparison.md | 17 | `Структура задаёт общий DATA связанных методов. Метод обраща…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/04_events_and_consistency/011_cqrs_comparision.md | 50 | `void add(int amount) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/041_saga_comparision.md | 56 | `void handle(int kind,boolean ok) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/048_transactional_outbox_comparision.md | 51 | `void atomic(Runnable body);` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/048_transactional_outbox_comparision.md | 52 | `void updateAccount(int id,int cents);` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/048_transactional_outbox_comparision.md | 53 | `void insertOutbox(int eventId,int accountId,int cents);` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/048_transactional_outbox_comparision.md | 55 | `void markSent(int eventId);` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/048_transactional_outbox_comparision.md | 57 | `interface Publisher { void publish(Event event); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/048_transactional_outbox_comparision.md | 59 | `static void execute(OutboxDb db,int id,int cents,int eventI…` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/048_transactional_outbox_comparision.md | 62 | `static void relay(OutboxDb db,Publisher publisher) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/055_leader_election_comparision.md | 39 | `void release(int id,int token);` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/057_claim_check_comparision.md | 54 | `static void send(Blobs blobs,Consumer<Ticket> publish,Strin…` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/057_claim_check_comparision.md | 58 | `static void receive(Blobs blobs,Consumer<String> consume,Ti…` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.md | 40 | `void atomic(Runnable body);` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.md | 42 | `void addBalance(int delta);` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.md | 44 | `interface Broker { void ack(int eventId); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.md | 46 | `static void receive(InboxDb db,Broker broker,int subscriber…` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_cloud_and_resilience/039_retry_comparision.md | 48 | `request(): int — одна завершённая синхронная HTTP попытка и…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/039_retry_comparision.md | 61 | `request(): int — одна завершённая синхронная HTTP попытка и…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/039_retry_comparision.md | 108 | `- **Go:** request(): int is one completed synchronous HTTP …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/039_retry_comparision.md | 109 | `- **C#:** request(): int is one completed synchronous HTTP …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 31 | `LMX: структура с суффиксом Message — шаблон отдельного испо…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 44 | `sink.write(int): void — поставленный append-only sink. send…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 51 | `static void App(int record, System.Action<int> sendLocal) =…` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 52 | `static void Sidecar(System.Collections.Generic.IEnumerable<…` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 58 | `sink.write(int): void — поставленный append-only sink. send…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 64 | `LMX: структура с суффиксом Message — шаблон отдельного испо…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 94 | `**LMX.** LMX: a structure suffixed Message is a template fo…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 104 | `- **LMX:** LMX: a structure suffixed Message is a template …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 105 | `- **Go:** sink.write(int): void is a supplied append-only s…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/044_sidecar_comparision.md | 106 | `- **C#:** sink.write(int): void is a supplied append-only s…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 33 | `LMX: структура с суффиксом Message — шаблон отдельного испо…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 49 | `store.read(): int / write(int): void — предоставленное хран…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 56 | `interface IStore { int Read(); void Write(int value); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 67 | `store.read(): int / write(int): void — предоставленное хран…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 73 | `LMX: структура с суффиксом Message — шаблон отдельного испо…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 103 | `**LMX.** LMX: a structure suffixed Message is a template fo…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 113 | `- **LMX:** LMX: a structure suffixed Message is a template …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 114 | `- **Go:** store.read(): int / write(int): void is a supplie…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/049_cache_aside_comparision.md | 115 | `- **C#:** store.read(): int / write(int): void is a supplie…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 28 | `LMX: структура с суффиксом Message — шаблон отдельного испо…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 43 | `queue.push(int), size():int, pop():int — поставленная owner…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 52 | `public void Accept(int job) => jobs.Enqueue(job);` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 53 | `public void Tick(System.Action<int> process) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 59 | `queue.push(int), size():int, pop():int — поставленная owner…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 65 | `LMX: структура с суффиксом Message — шаблон отдельного испо…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 95 | `**LMX.** LMX: a structure suffixed Message is a template fo…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 105 | `- **LMX:** LMX: a structure suffixed Message is a template …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 106 | `- **Go:** queue.push(int), size():int, pop():int is a suppl…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md | 107 | `- **C#:** queue.push(int), size():int, pop():int is a suppl…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md | 43 | `queue.size/pop — FIFO одного JobQueueMessage. Хост создаёт …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md | 61 | `queue.size/pop — FIFO одного JobQueueMessage. Хост создаёт …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md | 81 | `queue.size/pop — FIFO одного JobQueueMessage. Хост создаёт …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md | 87 | `queue.size/pop — FIFO одного JobQueueMessage. Хост создаёт …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md | 121 | `**LMX.** queue.size/pop is a FIFO of one JobQueueMessage. T…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md | 131 | `- **LMX:** queue.size/pop is a FIFO of one JobQueueMessage.…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md | 132 | `- **Go:** queue.size/pop is a FIFO of one JobQueueMessage. …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md | 133 | `- **C#:** queue.size/pop is a FIFO of one JobQueueMessage. …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/087_backpressure_comparision.md | 35 | `LMX: структура с суффиксом Message — шаблон отдельного испо…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/087_backpressure_comparision.md | 50 | `grant — запрос потребителя после освобождения одного места,…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/087_backpressure_comparision.md | 67 | `grant — запрос потребителя после освобождения одного места,…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/087_backpressure_comparision.md | 73 | `LMX: структура с суффиксом Message — шаблон отдельного испо…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/087_backpressure_comparision.md | 103 | `**LMX.** LMX: a structure suffixed Message is a template fo…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/087_backpressure_comparision.md | 113 | `- **LMX:** LMX: a structure suffixed Message is a template …` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/087_backpressure_comparision.md | 114 | `- **Go:** grant is sent by the consumer after freeing one s…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/087_backpressure_comparision.md | 115 | `- **C#:** grant is sent by the consumer after freeing one s…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/097_retry_library_implementation_comparision.md | 34 | `@: result FxApply\apply(operation; arguments)` | А | нет | pointer record |
| S:patterns/05_cloud_and_resilience/097_retry_library_implementation_comparision.md | 37 | `@: retryArgs FxTwo\make(result; (attempt FxRecordOperands\r…` | А | нет | pointer record |
| S:patterns/05_cloud_and_resilience/097_retry_library_implementation_comparision.md | 75 | `Полностью реализована собственная библиотечная политика: до…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/097_retry_library_implementation_comparision.md | 104 | `Полностью реализована собственная библиотечная политика: до…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/097_retry_library_implementation_comparision.md | 151 | `- **Go:** The application-library policy is fully implement…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/097_retry_library_implementation_comparision.md | 152 | `- **C#:** The application-library policy is fully implement…` | Г |  | без указательного контекста: void |
| S:patterns/05_cloud_and_resilience/examples/lmx/097_retry_library_implementation.lm3 | 15 | `@: result FxApply\apply(operation; arguments)` | А | нет | pointer record |
| S:patterns/05_cloud_and_resilience/examples/lmx/097_retry_library_implementation.lm3 | 18 | `@: retryArgs FxTwo\make(result; (attempt FxRecordOperands\r…` | А | нет | pointer record |
| S:patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md | 133 | `@: accepted FxApply\apply(job\retryOn; FxOne\make(FxRecords…` | А | нет | pointer record |
| S:patterns/05_cloud_and_resilience/extended_comparisons/097_retry_library_implementation_generalized_comparision.md | 379 | `public void Cancel() => cancellation.Cancel();` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_cloud_and_resilience/extended_comparisons/source/lmx/097_retry_library_implementation_generalized.lm3 | 118 | `@: accepted FxApply\apply(job\retryOn; FxOne\make(FxRecords…` | А | нет | pointer record |
| S:patterns/05_observer_comparison.md | 17 | `Структура задаёт общий DATA связанных методов. Метод обраща…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/05_observer_comparison.md | 47 | `@: first remember` | А | нет | pointer record, второе слово строчное |
| S:patterns/05_observer_comparison.md | 48 | `@: second accumulate` | А | нет | pointer record, второе слово строчное |
| S:patterns/05_observer_comparison.md | 114 | `void remember(int observed) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_observer_comparison.md | 118 | `void accumulate(int amount) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_observer_comparison.md | 132 | `void notify(int event) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_observer_comparison.md | 158 | `void remember(int observed) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_observer_comparison.md | 162 | `void accumulate(int amount) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_observer_comparison.md | 168 | `std::function<void(int)> first;` | Г |  | без указательного контекста: void |
| S:patterns/05_observer_comparison.md | 169 | `std::function<void(int)> second;` | Г |  | без указательного контекста: void |
| S:patterns/05_observer_comparison.md | 171 | `void notify(int event) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_observer_comparison.md | 202 | `public void Remember(int observed)` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_observer_comparison.md | 207 | `public void Accumulate(int amount)` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_observer_comparison.md | 224 | `public void Notify(int value)` | Г |  | void в значении C (функция или тип) |
| S:patterns/05_observer_comparison.md | 246 | `type Listener = (value: number) => void;` | Г |  | без указательного контекста: void |
| S:patterns/05_observer_comparison.md | 252 | `remember = (observed: number): void => {` | Г |  | без указательного контекста: void |
| S:patterns/05_observer_comparison.md | 256 | `accumulate = (amount: number): void => {` | Г |  | без указательного контекста: void |
| S:patterns/05_observer_comparison.md | 270 | `notify(event: number): void {` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 22 | `@: selected worker0` | А | нет | pointer record, второе слово строчное |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 39 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 59 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 82 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 88 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 118 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 128 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 129 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/058_thread_pool_comparision.md | 130 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/059_producer_consumer_comparision.md | 36 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/059_producer_consumer_comparision.md | 52 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/059_producer_consumer_comparision.md | 72 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/059_producer_consumer_comparision.md | 78 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/059_producer_consumer_comparision.md | 108 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/059_producer_consumer_comparision.md | 118 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/059_producer_consumer_comparision.md | 119 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/059_producer_consumer_comparision.md | 120 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/061_active_object_comparision.md | 33 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/061_active_object_comparision.md | 53 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/061_active_object_comparision.md | 71 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/061_active_object_comparision.md | 77 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/061_active_object_comparision.md | 107 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/061_active_object_comparision.md | 117 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/061_active_object_comparision.md | 118 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/061_active_object_comparision.md | 119 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/062_reactor_comparision.md | 28 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/062_reactor_comparision.md | 45 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/062_reactor_comparision.md | 62 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/062_reactor_comparision.md | 68 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/062_reactor_comparision.md | 98 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/062_reactor_comparision.md | 108 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/062_reactor_comparision.md | 109 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/062_reactor_comparision.md | 110 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/063_proactor_comparision.md | 29 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/063_proactor_comparision.md | 46 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/063_proactor_comparision.md | 58 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/063_proactor_comparision.md | 64 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/063_proactor_comparision.md | 94 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/063_proactor_comparision.md | 104 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/063_proactor_comparision.md | 105 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/063_proactor_comparision.md | 106 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/064_future_promise_comparision.md | 39 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/064_future_promise_comparision.md | 55 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/064_future_promise_comparision.md | 75 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/064_future_promise_comparision.md | 81 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/064_future_promise_comparision.md | 115 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/064_future_promise_comparision.md | 125 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/064_future_promise_comparision.md | 126 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/064_future_promise_comparision.md | 127 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/071_half_sync_half_async_comparision.md | 34 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/071_half_sync_half_async_comparision.md | 53 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/071_half_sync_half_async_comparision.md | 72 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/071_half_sync_half_async_comparision.md | 78 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/071_half_sync_half_async_comparision.md | 108 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/071_half_sync_half_async_comparision.md | 118 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/071_half_sync_half_async_comparision.md | 119 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/071_half_sync_half_async_comparision.md | 120 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/088_structured_concurrency_comparision.md | 40 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/088_structured_concurrency_comparision.md | 69 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/088_structured_concurrency_comparision.md | 96 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/088_structured_concurrency_comparision.md | 102 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/088_structured_concurrency_comparision.md | 132 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/088_structured_concurrency_comparision.md | 142 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/088_structured_concurrency_comparision.md | 143 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/088_structured_concurrency_comparision.md | 144 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/089_supervision_tree_comparision.md | 32 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/089_supervision_tree_comparision.md | 51 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/089_supervision_tree_comparision.md | 66 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/089_supervision_tree_comparision.md | 72 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/089_supervision_tree_comparision.md | 102 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/089_supervision_tree_comparision.md | 112 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/089_supervision_tree_comparision.md | 113 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/089_supervision_tree_comparision.md | 114 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 22 | `@: reducer even` | А | нет | pointer record, второе слово строчное |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 41 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 66 | `Фрагмент Go; import перечислен там, где нужен; package/harn…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 82 | `Функции Erlang для одного модуля; -module/-export и запуска…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 88 | `LMX использует отдельные исполняемые Message с собственной …` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 122 | `**LMX.** LMX uses separate executable Messages with their o…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 132 | `- **LMX:** LMX uses separate executable Messages with their…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 133 | `- **Go:** Go fragment; imports are included where needed; p…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/090_map_reduce_comparision.md | 134 | `- **Erlang:** Erlang functions for one module; -module/-exp…` | Г |  | без указательного контекста: void |
| S:patterns/06_async_and_messages/examples/lmx/058_thread_pool.lm3 | 7 | `@: selected worker0` | А | нет | pointer record, второе слово строчное |
| S:patterns/06_async_and_messages/examples/lmx/090_map_reduce.lm3 | 7 | `@: reducer even` | А | нет | pointer record, второе слово строчное |
| S:patterns/06_decorator_comparison.md | 17 | `Структура задаёт общий DATA связанных методов. Метод обраща…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/07_command_comparison.md | 17 | `Структура задаёт общий DATA связанных методов. Метод обраща…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/07_command_comparison.md | 48 | `@: command add_two` | А | нет | pointer record, второе слово строчное |
| S:patterns/07_command_comparison.md | 98 | `void addTwoCommand() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/07_command_comparison.md | 102 | `void doubleCommand() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/07_command_comparison.md | 106 | `void invoke(Runnable command) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/07_command_comparison.md | 110 | `void invoke() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/07_command_comparison.md | 138 | `auto invoke = [&](std::function<void()> command = {}) {` | Г |  | без указательного контекста: void |
| S:patterns/07_command_comparison.md | 157 | `void AddTwoCommand() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/07_command_comparison.md | 160 | `void DoubleCommand() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/07_command_comparison.md | 163 | `void Invoke(Action command = null) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/07_command_comparison.md | 186 | `function invoke(command: () => void = addTwoCommand): void {` | Г |  | без указательного контекста: void |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 37 | `LMX реализует координацию через отдельный Message-владелец;…` | Г |  | без указательного контекста: void |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 51 | `synchronized void publish(int next) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 57 | `Фрагмент для Java 21; запускающий harness не включён. waite…` | Г |  | без указательного контекста: void |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 80 | `Фрагмент Rust использует std; запускающий harness не включё…` | Г |  | без указательного контекста: void |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 86 | `LMX реализует координацию через отдельный Message-владелец;…` | Г |  | без указательного контекста: void |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 120 | `**LMX.** LMX coordinates through a separate owner Message; …` | Г |  | без указательного контекста: void |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 130 | `- **LMX:** LMX coordinates through a separate owner Message…` | Г |  | без указательного контекста: void |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 131 | `- **Java:** Java 21 fragment; the launching harness is not …` | Г |  | без указательного контекста: void |
| S:patterns/07_state_coordination/067_guarded_suspension_comparision.md | 132 | `- **Rust:** Rust fragment using std; the launching harness …` | Г |  | без указательного контекста: void |
| S:patterns/07_state_coordination/069_thread_local_storage_comparision.md | 36 | `static void clear() { count.remove(); }` | Г |  | void в значении C (функция или тип) |
| S:patterns/08_objects_and_composition/073_service_locator_comparision.md | 32 | `@: locator Locator` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/074_null_object_comparision.md | 23 | `@: log Silent\write` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/075_object_pool_comparision.md | 20 | `@: free Resource` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/075_object_pool_comparision.md | 35 | `@: first Pool\take()` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/075_object_pool_comparision.md | 36 | `@: busy Pool\take()` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/075_object_pool_comparision.md | 38 | `@: again Pool\take()` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/075_object_pool_comparision.md | 54 | `void give(Resource item) { free = item; }` | Г |  | void в значении C (функция или тип) |
| S:patterns/08_objects_and_composition/076_simple_factory_comparision.md | 33 | `@: a Factory\create(kind := 0)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/076_simple_factory_comparision.md | 34 | `@: b Factory\create(kind := 1)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/077_multiton_comparision.md | 35 | `@: a Registry\get(key := 0)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/077_multiton_comparision.md | 36 | `@: b Registry\get(key := 0)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/077_multiton_comparision.md | 37 | `@: c Registry\get(key := 1)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/080_type_object_comparision.md | 20 | `@: kind TypeData` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/080_type_object_comparision.md | 23 | `@: kind TypeData` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/081_extension_object_comparision.md | 28 | `@: target Host` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/081_extension_object_comparision.md | 37 | `@: report Host\query()` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/081_extension_object_comparision.md | 51 | `void install(Report addon) { extension = addon; }` | Г |  | void в значении C (функция или тип) |
| S:patterns/08_objects_and_composition/examples/lmx/073_service_locator.lm3 | 17 | `@: locator Locator` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/074_null_object.lm3 | 8 | `@: log Silent\write` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/075_object_pool.lm3 | 5 | `@: free Resource` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/075_object_pool.lm3 | 20 | `@: first Pool\take()` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/075_object_pool.lm3 | 21 | `@: busy Pool\take()` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/075_object_pool.lm3 | 23 | `@: again Pool\take()` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/076_simple_factory.lm3 | 18 | `@: a Factory\create(kind := 0)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/076_simple_factory.lm3 | 19 | `@: b Factory\create(kind := 1)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/077_multiton.lm3 | 20 | `@: a Registry\get(key := 0)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/077_multiton.lm3 | 21 | `@: b Registry\get(key := 0)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/077_multiton.lm3 | 22 | `@: c Registry\get(key := 1)` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/080_type_object.lm3 | 5 | `@: kind TypeData` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/080_type_object.lm3 | 8 | `@: kind TypeData` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/081_extension_object.lm3 | 13 | `@: target Host` | А | нет | pointer record |
| S:patterns/08_objects_and_composition/examples/lmx/081_extension_object.lm3 | 22 | `@: report Host\query()` | А | нет | pointer record |
| S:patterns/08_template_method_comparison.md | 17 | `Структура задаёт общий DATA связанных методов. Метод обраща…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/09_functional_computation/085_currying_comparision.md | 50 | `@: add5 Curry\capture(Addition\apply; 5)` | А | нет | pointer record |
| S:patterns/09_functional_computation/085_currying_comparision.md | 51 | `@: add100 Curry\capture(Addition\apply; 100)` | А | нет | pointer record |
| S:patterns/09_functional_computation/091_maybe_container_and_bind_implementation_comparision.md | 3 | `Обобщённый Maybe: наличие отделено от нуля, null, void и фи…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/091_maybe_container_and_bind_implementation_comparision.md | 44 | `@: record FxApply\apply(next; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/09_functional_computation/091_maybe_container_and_bind_implementation_comparision.md | 111 | `Maybe не исполняет uninit-полезное значение автоматически: …` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/091_maybe_container_and_bind_implementation_comparision.md | 117 | `Generic Maybe separates presence from zero, null, void and …` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/091_maybe_container_and_bind_implementation_comparision.md | 123 | `**Limits.** Maybe does not automatically execute or initial…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/092_trampoline_container_and_runner_implementation_comparision.md | 36 | `@: shape FxKernel\signature(subject := thunk)` | А | нет | pointer record |
| S:patterns/09_functional_computation/092_trampoline_container_and_runner_implementation_comparision.md | 50 | `@: record FxApply\apply(current\next; empty)` | А | да | pointer record |
| S:patterns/09_functional_computation/098_execute_around_implementation_comparision.md | 7 | `Полностью реализовать контракт bracket для одного ресурса: …` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/098_execute_around_implementation_comparision.md | 125 | `**Scenario.** Implement the complete single-resource bracke…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.md | 22 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.md | 27 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| S:patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.md | 28 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| S:patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.md | 29 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| S:patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.md | 30 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| S:patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.md | 100 | `Все три реализации допускают пустой/полный префикс, разноро…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.md | 112 | `**Limits.** All three implementations cover empty/full pref…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/CURRY_ADAPTER_VARIANT.md | 40 | `@: value FxFrameRead\read(frame; 0)` | А | нет | pointer record |
| S:patterns/09_functional_computation/CURRY_ADAPTER_VARIANT.md | 41 | `@: captured FxCaptureOne\capture(state\info\inputTypes[k]; …` | А | нет | pointer record |
| S:patterns/09_functional_computation/CURRY_ADAPTER_VARIANT.md | 42 | `@: next FxAppend\append(state\prefix; FxOne\make(captured))` | А | нет | pointer record |
| S:patterns/09_functional_computation/CURRY_ADAPTER_VARIANT.md | 66 | `@: ownInputs FxSlice\slice(inputs; k; count)` | А | нет | pointer record |
| S:patterns/09_functional_computation/CURRY_ADAPTER_VARIANT.md | 68 | `@: engine FxForwardEngine\run` | А | нет | pointer record |
| S:patterns/09_functional_computation/CURRY_ADAPTER_VARIANT.md | 74 | `@: contract FxSignatures\make(ownInputs; ownResult)` | А | нет | pointer record |
| S:patterns/09_functional_computation/CURRY_ADAPTER_VARIANT.md | 80 | `@: policy FxSourcePolicy\make(operation; FxIndices\make(k; …` | А | нет | pointer record |
| S:patterns/09_functional_computation/CURRY_ADAPTER_VARIANT.md | 94 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/09_functional_computation/FAILURE_BOUNDARIES.md | 37 | `The scope is one acquired resource, one action and one rele…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/FAILURE_BOUNDARIES.md | 75 | `[Prepared acceptance cases](acceptance_cases.json) cover pa…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/IMPLEMENTATION_DEPENDENCIES.md | 21 | `В099 все реализации поддерживают произвольный типизированны…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/LMX_Comparison_09_functional_computation.md | 26 | `Haskell даёт естественный контроль для Maybe/Monad и каррир…` | Г |  | без указательного контекста: универсальн |
| S:patterns/09_functional_computation/LMX_Design_Patterns.en.md | 19 | `Generic Maybe separates presence from zero, null, void and …` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/LMX_Design_Patterns.en.md | 53 | `Implement the complete single-resource bracket contract: ac…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/LMX_Design_Patterns.ru.md | 3 | `Haskell даёт естественный контроль для Maybe/Monad и каррир…` | Г |  | без указательного контекста: универсальн |
| S:patterns/09_functional_computation/LMX_Design_Patterns.ru.md | 19 | `Обобщённый Maybe: наличие отделено от нуля, null, void и фи…` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/LMX_Design_Patterns.ru.md | 53 | `Полностью реализовать контракт bracket для одного ресурса: …` | Г |  | без указательного контекста: void |
| S:patterns/09_functional_computation/examples/lmx/091_maybe_container_and_bind_implementation.lm3 | 29 | `@: record FxApply\apply(next; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/09_functional_computation/examples/lmx/092_trampoline_container_and_runner_implementation.lm3 | 21 | `@: shape FxKernel\signature(subject := thunk)` | А | нет | pointer record |
| S:patterns/09_functional_computation/examples/lmx/092_trampoline_container_and_runner_implementation.lm3 | 35 | `@: record FxApply\apply(current\next; empty)` | А | да | pointer record |
| S:patterns/09_functional_computation/examples/lmx/099_integer_partial_application_implementation.lm3 | 7 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/09_functional_computation/examples/lmx/099_integer_partial_application_implementation.lm3 | 12 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| S:patterns/09_functional_computation/examples/lmx/099_integer_partial_application_implementation.lm3 | 13 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| S:patterns/09_functional_computation/examples/lmx/099_integer_partial_application_implementation.lm3 | 14 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| S:patterns/09_functional_computation/examples/lmx/099_integer_partial_application_implementation.lm3 | 15 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| S:patterns/09_functional_computation/examples/lmx/procedural/085_currying.lm3 | 31 | `@: add5 Curry\capture(Addition\apply; 5)` | А | нет | pointer record |
| S:patterns/09_functional_computation/examples/lmx/procedural/085_currying.lm3 | 32 | `@: add100 Curry\capture(Addition\apply; 100)` | А | нет | pointer record |
| S:patterns/09_visitor_comparison.md | 19 | `Структура задаёт общий DATA связанных методов. Метод обраща…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/10_algorithms/100_lower_bound_comparision.md | 52 | `@: item FxSeqRead\read(items; middle)` | А | нет | pointer record |
| S:patterns/10_algorithms/100_lower_bound_comparision.md | 53 | `@: flag FxApply\apply(less; FxTwo\make(item; needle))` | А | нет | pointer record |
| S:patterns/10_algorithms/100_lower_bound_comparision.md | 79 | `@: item FxSeqRead\read(items; middle)` | А | нет | pointer record |
| S:patterns/10_algorithms/100_lower_bound_comparision.md | 80 | `@: flag FxApply\apply(less; FxTwo\make(item; needle))` | А | нет | pointer record |
| S:patterns/10_algorithms/104_edit_distance_comparision.md | 66 | `@: first FxSeqRead\read(state\left; state\i - 1)` | А | нет | pointer record |
| S:patterns/10_algorithms/104_edit_distance_comparision.md | 67 | `@: second FxSeqRead\read(state\right; j - 1)` | А | нет | pointer record |
| S:patterns/10_algorithms/104_edit_distance_comparision.md | 68 | `@: flag FxApply\apply(state\same; FxTwo\make(first; second))` | А | нет | pointer record |
| S:patterns/10_algorithms/104_edit_distance_comparision.md | 92 | `@: state EditPrepare\make(left; right; same)` | А | нет | pointer record |
| S:patterns/10_algorithms/104_edit_distance_comparision.md | 148 | `@: state EditPrepare\make(left; right; same)` | А | нет | pointer record |
| S:patterns/10_algorithms/README.md | 36 | `@: out FxSeqAllocate\make(arrayType; size)` | А | нет | pointer record |
| S:patterns/10_algorithms/examples/lmx/100_lower_bound.lm3 | 13 | `@: item FxSeqRead\read(items; middle)` | А | нет | pointer record |
| S:patterns/10_algorithms/examples/lmx/100_lower_bound.lm3 | 14 | `@: flag FxApply\apply(less; FxTwo\make(item; needle))` | А | нет | pointer record |
| S:patterns/10_algorithms/examples/lmx/104_edit_distance.lm3 | 32 | `@: state EditPrepare\make(left; right; same)` | А | нет | pointer record |
| S:patterns/10_algorithms/examples/lmx/common/104_edit_distance.lm3 | 28 | `@: first FxSeqRead\read(state\left; state\i - 1)` | А | нет | pointer record |
| S:patterns/10_algorithms/examples/lmx/common/104_edit_distance.lm3 | 29 | `@: second FxSeqRead\read(state\right; j - 1)` | А | нет | pointer record |
| S:patterns/10_algorithms/examples/lmx/common/104_edit_distance.lm3 | 30 | `@: flag FxApply\apply(state\same; FxTwo\make(first; second))` | А | нет | pointer record |
| S:patterns/10_algorithms/examples/lmx/common/array.lm3 | 8 | `@: out FxSeqAllocate\make(arrayType; size)` | А | нет | pointer record |
| S:patterns/10_algorithms/examples/lmx/procedural/100_lower_bound.lm3 | 4 | `@: lowerBound FxLowerBound\lowerBound` | А | нет | pointer record |
| S:patterns/10_algorithms/examples/lmx/procedural/104_edit_distance.lm3 | 8 | `@: state EditPrepare\make(left; right; same)` | А | нет | pointer record |
| S:patterns/11_chain_of_responsibility_comparison.md | 43 | `@: first negative` | А | нет | pointer record, второе слово строчное |
| S:patterns/11_chain_of_responsibility_comparison.md | 44 | `@: second even` | А | нет | pointer record, второе слово строчное |
| S:patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.md | 86 | `@: state BufferMake\make(cells; steps)` | А | нет | pointer record |
| S:patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.md | 126 | `@: initial BufferMake\make(cells; steps)` | А | нет | pointer record |
| S:patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.md | 116 | `Операционные вызовы: `@: cache CacheMake\make([3 1 5])`, за…` | А | нет | pointer record |
| S:patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.md | 131 | `void reset(const std::vector<int>& input) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.md | 135 | `void set(int index, int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.md | 79 | `@: state SimulationMake\make(step; deltas)` | А | нет | pointer record |
| S:patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.md | 121 | `@: initial SimulationMake\make(step; deltas)` | А | нет | pointer record |
| S:patterns/11_state_and_simulation_patterns/examples/lmx/106_double_buffer.lm3 | 24 | `@: initial BufferMake\make(cells; steps)` | А | нет | pointer record |
| S:patterns/11_state_and_simulation_patterns/examples/lmx/108_fixed_timestep.lm3 | 25 | `@: initial SimulationMake\make(step; deltas)` | А | нет | pointer record |
| S:patterns/11_state_and_simulation_patterns/examples/lmx/procedural/106_double_buffer.lm3 | 7 | `@: state BufferMake\make(cells; steps)` | А | нет | pointer record |
| S:patterns/11_state_and_simulation_patterns/examples/lmx/procedural/108_fixed_timestep.lm3 | 7 | `@: state SimulationMake\make(step; deltas)` | А | нет | pointer record |
| S:patterns/13_proxy_comparison.md | 51 | `@: request proxy` | А | нет | pointer record, второе слово строчное |
| S:patterns/15_builder_comparison.md | 123 | `void setWidth(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/15_builder_comparison.md | 127 | `void setHeight(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/15_builder_comparison.md | 167 | `void set_width(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/15_builder_comparison.md | 171 | `void set_height(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/15_builder_comparison.md | 212 | `public void SetWidth(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/15_builder_comparison.md | 216 | `public void SetHeight(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/15_builder_comparison.md | 254 | `setWidth(value: number): void {` | Г |  | без указательного контекста: void |
| S:patterns/15_builder_comparison.md | 258 | `setHeight(value: number): void {` | Г |  | без указательного контекста: void |
| S:patterns/17_memento_comparison.md | 114 | `void set(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/17_memento_comparison.md | 128 | `void restore(Editor snapshot) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/17_memento_comparison.md | 155 | `void set(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/17_memento_comparison.md | 167 | `void restore(const Editor& snapshot) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/17_memento_comparison.md | 194 | `public void Set(int value) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/17_memento_comparison.md | 206 | `public void Restore(Editor snapshot) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/17_memento_comparison.md | 233 | `set(value: number): void {` | Г |  | без указательного контекста: void |
| S:patterns/17_memento_comparison.md | 245 | `restore(snapshot: Editor): void {` | Г |  | без указательного контекста: void |
| S:patterns/18_bridge_comparison.md | 55 | `@: control basic` | А | нет | pointer record, второе слово строчное |
| S:patterns/18_bridge_comparison.md | 56 | `@: output radio` | А | нет | pointer record, второе слово строчное |
| S:patterns/19_singleton_comparison.md | 50 | `@: first Settings\get()` | А | нет | pointer record |
| S:patterns/19_singleton_comparison.md | 51 | `@: second Settings\get()` | А | нет | pointer record |
| S:patterns/22_mediator_comparison.md | 121 | `void toggle() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/22_mediator_comparison.md | 129 | `void stop() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/22_mediator_comparison.md | 138 | `void changed(int event) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/22_mediator_comparison.md | 161 | `std::function<void(int)> notify;` | Г |  | без указательного контекста: void |
| S:patterns/22_mediator_comparison.md | 162 | `void toggle() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/22_mediator_comparison.md | 170 | `std::function<void(int)> notify;` | Г |  | без указательного контекста: void |
| S:patterns/22_mediator_comparison.md | 171 | `void stop() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/22_mediator_comparison.md | 180 | `void notify(int event) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/22_mediator_comparison.md | 205 | `public void Toggle() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/22_mediator_comparison.md | 215 | `public void Stop() {` | Г |  | void в значении C (функция или тип) |
| S:patterns/22_mediator_comparison.md | 228 | `void Notify(int e) {` | Г |  | void в значении C (функция или тип) |
| S:patterns/22_mediator_comparison.md | 263 | `notify(event: number): void {` | Г |  | без указательного контекста: void |
| S:patterns/23_interpreter_comparison.md | 11 | `В LMX структура выражения записана в `calculate` и хранится…` | В |  | словесное описание без записи |
| S:patterns/APPLICATION_REVIEW.md | 18 | `/ Универсальные последовательности / [Документ](../CORE_SEQ…` | В |  | словесное описание без записи |
| S:patterns/APPLICATION_REVIEW.md | 35 | `- Алгоритмы сохранённых вариантов не удалены; их объявления…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:patterns/CORE_COMPARISONS_2026-11-23.md | 82 | `/ `asOperand(operation; priority)` / Construct one ordinary…` | Г |  | без указательного контекста: void |
| S:patterns/CORE_RECEIVERS_REVIEW.md | 62 | `Общие алгоритмы переносят ссылки на типизированные записи и…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Design_Patterns.en.md | 29 | `**References are ordinary values.** `@: selected twice` ini…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/LMX_Design_Patterns.en.md | 92 | `@: operation twice` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns.en.md | 101 | `@: selected twice` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns.en.md | 110 | ``@: selected twice` initializes the driver's reference. `ap…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/LMX_Design_Patterns.en.md | 138 | `@: product Product` | А | нет | pointer record |
| S:patterns/LMX_Design_Patterns.en.md | 201 | `@: first remember` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns.en.md | 202 | `@: second accumulate` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns.en.md | 269 | `@: command add_two` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns.ru.md | 31 | `**Обычная ссылка на метод.** `@: selected twice` сохраняет …` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/LMX_Design_Patterns.ru.md | 98 | `@: operation twice` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns.ru.md | 107 | `@: selected twice` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns.ru.md | 144 | `@: product Product` | А | нет | pointer record |
| S:patterns/LMX_Design_Patterns.ru.md | 207 | `@: first remember` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns.ru.md | 208 | `@: second accumulate` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns.ru.md | 275 | `@: command add_two` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.en.md | 11 | `Each example is an independent program. A callable's DATA i…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/LMX_Design_Patterns10-18.en.md | 84 | `@: first negative` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.en.md | 85 | `@: second even` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.en.md | 193 | `@: request proxy` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.en.md | 389 | `@: control basic` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.en.md | 390 | `@: output radio` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.ru.md | 11 | `Каждый пример — самостоятельная программа. DATA вызываемого…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/LMX_Design_Patterns10-18.ru.md | 84 | `@: first negative` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.ru.md | 85 | `@: second even` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.ru.md | 193 | `@: request proxy` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.ru.md | 391 | `@: control basic` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns10-18.ru.md | 392 | `@: output radio` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Design_Patterns19-23.en.md | 11 | `Each example is an independent program. A callable's DATA i…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/LMX_Design_Patterns19-23.en.md | 54 | `@: first Settings\get()` | А | нет | pointer record |
| S:patterns/LMX_Design_Patterns19-23.en.md | 55 | `@: second Settings\get()` | А | нет | pointer record |
| S:patterns/LMX_Design_Patterns19-23.ru.md | 11 | `Каждый пример — самостоятельная программа. DATA вызываемого…` | А | нет | pointer record в предложении (обратные кавычки) |
| S:patterns/LMX_Design_Patterns19-23.ru.md | 54 | `@: first Settings\get()` | А | нет | pointer record |
| S:patterns/LMX_Design_Patterns19-23.ru.md | 55 | `@: second Settings\get()` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/ADAPTER_IMPLEMENTATION.md | 107 | `The explicit outer contract determines N and final R, not d…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/ADAPTER_IMPLEMENTATION.md | 145 | `[PUBLICATION_CONTRACT.md](PUBLICATION_CONTRACT.md) specifie…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/API.md | 79 | `универсальный числовой box. Чтение выполняется обычным разы…` | В |  | словесное описание без записи |
| S:patterns/LMX_Fn_Receivers/API.md | 88 | `Для процедуры `apply` возвращает явную запись `void` без pa…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/API.md | 110 | `Плотные `[]int`, `[]double` и строки также принимаются унив…` | В |  | словесное описание без записи |
| S:patterns/LMX_Fn_Receivers/API.md | 145 | ``trace` передаёт `event.args` как обычную Structure наблюде…` | В |  | словесное описание без записи |
| S:patterns/LMX_Fn_Receivers/API.md | 157 | `сигнатура, пустой список даёт `FxArity`, `void` в позиции р…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/API.md | 163 | `@: procedure `->`(int; void)` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/API.md | 280 | `аргументы. Парсер, транспорт и универсальный binder не выра…` | Г |  | без указательного контекста: универсальн |
| S:patterns/LMX_Fn_Receivers/API.md | 404 | `## Универсальные последовательности: текущий профиль` | Г |  | без указательного контекста: универсальн |
| S:patterns/LMX_Fn_Receivers/API.md | 410 | `массивом `@` из-за передачи в универсальное место. Доступ и…` | В |  | словесное описание без записи |
| S:patterns/LMX_Fn_Receivers/CATALOG.md | 234 | `- **apply** — arbitrary actual record vector; result record…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CATALOG.md | 275 | `- **trace** — arbitrary signature, events retain typed args…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CATALOG.md | 276 | `- **contract** — same signature, pre(args), post(args,resul…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CATALOG.md | 403 | `- **asOperand** — Construct one ordinary OPERANDS_TEMPLATE-…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CATALOG.md | 445 | `Every variant retains its actual result, void/field-stream/…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CORE_COMPARISON_GROUPS.md | 49 | `/ `delay` / Addressed `duration:int -> acknowledgement:int`…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CORE_COMPARISON_GROUPS.md | 50 | `/ `complete` / Addressed `RetryPostResult -> void`, no addi…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_LISP.md | 67 | `называются универсальной хеш-таблицей. Новые алгоритмы поис…` | Г |  | без указательного контекста: универсальн |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_LISP.md | 98 | `O(nm) в худшем случае; обещания KMP или универсального хеши…` | Г |  | без указательного контекста: универсальн |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_LISP.md | 139 | `парсером, транспортом или универсальным binder перед вызово…` | Г |  | без указательного контекста: универсальн |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_LISP.md | 171 | `строителя, а не новая kernel-функция. Для procedure готовый…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_OBJECTS.md | 38 | ``attempt` is implemented through the existing FxTry bridge.…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_OBJECTS.md | 59 | `/ Java / [Optional.ifPresent / ifPresentOrElse](https://doc…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_OBJECTS_CONTRACT.md | 56 | `3. Check primitive, empty Array, Structure, callable and ex…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_OBJECTS_TZ.md | 57 | `3. Check primitive, empty Array, Structure, callable and ex…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/CORE_STANDARD_TEXT_NUMERIC.md | 84 | `Полный Unicode case folding/нормализация, универсальный obj…` | Г |  | без указательного контекста: универсальн |
| S:patterns/LMX_Fn_Receivers/GENERIC_IMPLEMENTATION.md | 5 | `The implementations derive finite input count and complete …` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/GENERIC_IMPLEMENTATION.md | 68 | `The explicit flat contract supplies N and final R/void. At …` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/INTEGRATION_COVERAGE.md | 28 | `admission, semantic family selection, exact R/void, TYPE/RA…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 219 | `/ `resultType` / Full result requirement, including explici…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 233 | `explicit void retains the absence of a result. Full Structu…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 250 | `Build ordinary DATA declarations from normalized requiremen…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 256 | ``contract` supplies exact public inputs and R/void. `policy…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 276 | `Return `FxOutcome {ok,value,failure,payload}`. Success cont…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 350 | `Enter the previously selected source CODE exactly once usin…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 428 | `/ `base`, `hasResult` / Selected direct base entry, real ow…` | Г |  | void в значении C (функция или тип) |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 438 | `cell shapes and actual types. Source R can itself be Array/…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md | 439 | `allocates Array<void>. The full dependent result and native…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 80 | `# Outcome is {ok,value,failure,payload}; value is the recor…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 372 | `@: info FxKernel\signature(contract)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 395 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 438 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 448 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 510 | `@: out FxPlaceEntry\make(position; frame; sourcePosition)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 532 | `@: slot FxKernel\frameSlot(frame; index; demand := 1)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 547 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 562 | `@: prepared FxKernel\prepare(operation; entries)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 573 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 574 | `@: outcome FxInvokeEntries\attempt(operation; entries; info…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 599 | `@: value FxFrameRead\read(frame; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 627 | `@: slot FxKernel\frameSlot(frame; i; demand := 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 672 | `# в том числе для void. hasResult не заменяет и не кодирует…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 745 | `@: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 825 | `@: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 826 | `@: data FxKernel\signatureData(inputs := inputs; result := …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 839 | `@: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 841 | `@: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 861 | `@: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 862 | `@: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 863 | `@: inputs FxKernel\signatureData(` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 870 | `@: resultType FxKernel\normalizeType(FxTypeTokens\reference…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 871 | `@: failures FxCaptureFailures\names()` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 875 | `@: shape FxKernel\signature(constructor)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 879 | `@: outputs FxKernel\signatureData((); resultType; ())` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 893 | `@: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 921 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 926 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 927 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 928 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 929 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 948 | `@: value FxFrameRead\read(frame; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 949 | `@: captured FxCaptureOne\capture(state\info\inputTypes[k]; …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 950 | `@: next FxAppend\append(state\prefix; FxOne\make(captured))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 968 | `@: ownInputs FxSlice\slice(inputs; k; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 970 | `@: engine FxForwardEngine\run` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 976 | `@: contract FxSignatures\make(ownInputs; ownResult)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 982 | `@: policy FxSourcePolicy\make(operation; FxIndices\make(k; …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 994 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1002 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1006 | `@: positions FxIndices\make(0; n)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1031 | `@: stageInfo FxKernel\signature(current)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1043 | `@: supplied FxKernel\frameSlot(frame; i; demand := 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1047 | `@: outcome FxInvokeEntries\attempt(current; entries; state\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1068 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1075 | `@: flatContract FxSignatures\make(info\inputTypes; info\res…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1082 | `# complete requirements, including uninitialised records an…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1094 | `@: resultType FxKernel\normalizeType(token := left)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1126 | `[]@: inputs FxSeqSlice\slice(tokens; 0; last)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1235 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1246 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1267 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1271 | `[]char: text "@: fx_frame FxKernel\\currentCall(node)\n@: f…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1277 | `@: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1278 | `@: escapingEngine FxFailureFilter\without(engineInfo\throws…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1279 | `@: allFailures FxFailures\union(failures; FxStageFailures\n…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1295 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1366 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1371 | `@: integerType FxKernel\normalizeType(` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1388 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1462 | `@: record FxApply\apply(next; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1502 | `@: record FxApply\apply(next; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1528 | `@: result FxSeqBind\bind(items := input; next := next)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1557 | `@: shape FxKernel\signature(subject := thunk)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1571 | `@: record FxApply\apply(current\next; empty)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1641 | `const: @: bind FxAsOperand\asOperand(FxListBind\bind; sys\p…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1683 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1695 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1747 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1757 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1758 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1775 | `@: out FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1831 | `@: writer FxSeqStore\write` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1841 | `@: value FxApply\apply(cell; FxTwo\make(context; (i record)…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1868 | `@: out FxArrayResultTree\make(context; context\layout)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1877 | `@: reader FxSeqRead\read` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1882 | `@: values FxSeqAllocate\make([]@; length(context\inputs))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1937 | `@: inputs FxArrayInputsAt\at(context; index; reader := cont…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1948 | `@: frame FxApply\apply(operation := context\frame; args := …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1977 | `@: state FxApply\apply(operation := context\start; args := …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1981 | `@: stopped FxApply\apply(context\stop; FxOne\make(state))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 1985 | `@: term FxApply\apply(operation := context\term; args := (c…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2056 | `@: start FxArrayInitialStart\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2062 | `@: start FxArrayFirstStart\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2064 | `@: reduce min` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2068 | `@: start FxArrayInitialStart\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2074 | `@: start FxArrayInitialStart\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2087 | `@: out FxSeqAllocate\make([]@; length(source))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2090 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2108 | `@: captured FxArraySnapshot\capture(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2109 | `@: accepted FxSeqAllocate\make([]@; context\count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2112 | `@: value FxApply\apply(operation := context\readRhs; args :…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2166 | `@: base matrix` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2168 | `@: unit FxApply\apply(operation := context\identity; args :…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2203 | `@: checked FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2206 | `@: value FxSeqRead\read(indices; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2223 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2225 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2228 | `@: value FxSeqRead\read(source; positions[i])` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2240 | `@: positions FxSeqIndices\check(source; indices)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2250 | `@: positions FxSeqIndices\check(source; indices)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2251 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2253 | `@: excluded FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2262 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2267 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2286 | `@: positions FxSeqIndices\check(source; permutation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2287 | `@: seen FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2308 | `@: selected FxSeqSelect\select(source; indices)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2329 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2330 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2333 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2334 | `@: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2361 | `@: out FxSeqAllocate\make([]int; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2377 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2402 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2403 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2406 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2417 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2419 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2422 | `@: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2442 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2443 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2452 | `@: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2453 | `@: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2457 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2464 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2468 | `@: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2482 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2487 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2492 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2498 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2503 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2520 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2521 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2538 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2539 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2556 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2557 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2575 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2576 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2597 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2604 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2611 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2612 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2625 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2634 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2641 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2658 | `@: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2694 | `@: empty FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2726 | `@: item FxSeqRead\read(items; middle)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2727 | `@: flag FxApply\apply(less; FxTwo\make(item; needle))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2751 | `# or the ordinary Structure/[]@. FxSeqRead uses the actual …` | Г |  | void в значении C (функция или тип) |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2766 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2769 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2781 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2783 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2787 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2788 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2808 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2811 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2832 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2855 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2858 | `@: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2859 | `@: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2874 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2875 | `@: info FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2878 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2882 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2897 | `@: result FxSeqAllocate\make([]@; count)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2900 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2901 | `@: record FxApply\apply(next; FxOne\make(item))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2919 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2922 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2927 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2932 | `@: resultInfo FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2937 | `@: column FxSeqAllocate\make([]@; height)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2940 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2961 | `@: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2964 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 2965 | `@: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3221 | `@: middle FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3230 | `@: a FxKernel\signature(subject := outer)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3231 | `@: b FxKernel\signature(subject := inner)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3234 | `@: contract FxSignatures\make(b\inputTypes; a\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3238 | `@: failures FxFailures\union(a\throws; b\throws)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3246 | `@: requirement FxKernel\normalizeType(token := typeToken)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3247 | `@: contract FxSignatures\make(FxOne\make(requirement); requ…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3270 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3271 | `@: reordered RxReorder\reorder(info\inputTypes; permutation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3275 | `@: contract FxSignatures\make(reordered; info\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3277 | `@: policy FxSourcePolicy\make(operation; state\permutation;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3295 | `@: key FxFrameSnapshot\snapshot(frame)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3302 | `@: value FxFrameApply\apply(frame)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3324 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3329 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3332 | `@: equality FxKernel\signature(subject := sameKey)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3355 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3358 | `@: inputs FxSlice\slice(info\inputTypes; 1; length(info\inp…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3359 | `@: contract FxSignatures\make(inputs; info\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3362 | `@: values FxOne\make(FxTypeTokens\reference[0])` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3363 | `@: policy FxSourcePolicy\make(operation; FxIndices\make(1; …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3364 | `@: result FxWrap\make(contract; FxFixEngine\run; state; inf…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3380 | `@: mappedRecord FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3382 | `@: result FxApply\apply(state\operation; mapped)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3383 | `@: info FxKernel\signature(subject := state\operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3400 | `@: a FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3401 | `@: b FxKernel\signature(subject := before)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3402 | `@: c FxKernel\signature(subject := after)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3403 | `@: failures FxFailures\union(a\throws; FxFailures\union(b\t…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3419 | `@: record FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3431 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3432 | `@: booleanType FxKernel\normalizeType(token := FxBooleanTok…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3433 | `@: contract FxSignatures\make(info\inputTypes; booleanType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3450 | `@: flagRecord FxApplyPlaces\apply(state\pre; frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3455 | `@: value FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3457 | `@: info FxKernel\signature(subject := state\operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3458 | `@: postArgs FxFrameEntries\make(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3461 | `@: flagRecord FxApplyEntries\apply(state\post; postArgs)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3475 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3476 | `@: failures FxAppend\append(info\throws; ("FxPredicate"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3478 | `@: preInfo FxKernel\signature(subject := pre)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3481 | `@: postInfo FxKernel\signature(subject := post)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3487 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3512 | `@: flagRecord FxApplyPlaces\apply(test; frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3539 | `@: a FxKernel\signature(subject := candidate)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3540 | `@: b FxKernel\signature(subject := test)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3549 | `# ОБЩИЕ ОБЁРТКИ. ЦЕЛЕВОЙ R, ВКЛЮЧАЯ void, НЕ ЗАМЕНЯЕТСЯ НА …` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3575 | `@: result FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3589 | `@: info FxKernel\signature(subject := operation)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3590 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3593 | `@: failures FxFailures\union(info\throws; ("FxLazyCycle"))` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3602 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3623 | `@: captured FxArguments\capture(operation; args)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3639 | `@: current initial` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3642 | `@: flagRecord FxApply\apply(finished; FxOne\make(current))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3659 | `@: captured FxArguments\capture(operation; args)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3670 | `# action(Resource,T0,...,Tn) -> R, including void; argument…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3708 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3712 | `@: actuals FxTwo\make(failureRecord; outcome\payload)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3727 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3728 | `@: handlerInfo FxKernel\signature(subject := handler)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3729 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3772 | `@: value FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3773 | `@: info FxKernel\signature(subject := state\operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3786 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3787 | `@: sinkInfo FxKernel\signature(subject := sink)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3788 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3789 | `@: failures FxFailures\union(info\throws; sinkInfo\throws)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3820 | `@: a FxProjectValue\get(first; projection)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3821 | `@: b FxProjectValue\get(second; projection)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3832 | `@: current value` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3836 | `@: shape FxKernel\signature(stage)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3854 | `@: slot FxKernel\frameSlot(frame; 0; 1)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3864 | `@: resultType FxKernel\normalizeType(inputType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3869 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3875 | `@: input FxKernel\normalizeType(inputType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3876 | `@: contract FxSignatures\make(FxOne\make(input); resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3895 | `@: result FxApply\apply(operation; arguments)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3898 | `@: retryArgs FxTwo\make(result; (attempt FxRecordOperands\r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3939 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3942 | `@: selected FxKernel\signature(retryOn)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3945 | `@: failures FxFailures\union(shape\throws; selected\throws)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3947 | `@: delayShape FxKernel\signature(delay)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3951 | `@: contract FxSignatures\make((); shape\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3976 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3977 | `@: accepted FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4022 | `@: flag FxApplyPlaces\apply(predicate; frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4041 | `@: values FxSeqRecords\make(source := predicates)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4042 | `@: selected contract` | Б | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4043 | `@: integerType FxKernel\normalizeType(FxAllOfTypeToken\inte…` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4049 | `@: info FxKernel\signature(first)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4054 | `@: shape FxKernel\signature(selected)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4063 | `@: info FxKernel\signature(operation)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4211 | `@: accepted FxApply\apply(job\retryOn; FxOne\make(FxRecords…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4276 | `# delay(ms)->int is the addressed timer worker acknowledgem…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4277 | `# complete(result)->void is an addressed completion consume…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4455 | `@: step FxKernel\attemptAccepted(iteration)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4460 | `@: result FxKernel\attemptAccepted(body)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4482 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4484 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4487 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4507 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4508 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4509 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4523 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4544 | `@: info FxSeqInfo\get(items)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4546 | `@: result FxSeqAllocate\make(info\arrayType; count)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4550 | `@: item FxSeqRead\read(items; i)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4554 | `@: previous FxSeqRead\read(result; j)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4573 | `@: prepare RxTextPrepareSource\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4624 | `const: @: unbounded RxUnbounded` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4667 | `@: cursor captures` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4809 | `@: info FxSeqInfo\get(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4817 | `@: unitInfo FxSeqInfo\get(source := units)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4885 | `@: validated RxTextBuild\make(source := source; profile := …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4896 | `@: prepared RxTextBuild\make(source := source\source; profi…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4941 | `@: prepare RxArrayPrepare\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4989 | `@: prepared RxTextBuild\make(text; profile\profile)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4993 | `@: literalUnits RxArrayLiteralUnits\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4994 | `@: rangeUnit RxArrayRangeUnit\get` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4995 | `@: slice RxArraySourceSlice\copyValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4998 | `@: literalUnits RxTextLiteralUnits\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4999 | `@: rangeUnit RxTextRangeUnit\get` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5000 | `@: slice RxTextSourceSlice\copyValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5022 | `@: text RxPrepare\make(source)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5051 | `@: units RxTextLiteralUnits\make(value; profile)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5134 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5271 | `@: item FxSeqRead\read(source\units; position)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5310 | `@: item FxSeqRead\read(source\units; position)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5339 | `@: item FxSeqRead\read(source\units; position)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5340 | `@: accepted FxApply\apply(payload; FxOne\make(item))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5391 | `@: found RxCaptureLatest\find(captures; payload\name)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5585 | `@: probe RxEmptyProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5598 | `const: @: emptyPattern RxReadyEmptyPattern\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5601 | `@: probe RxNeverProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5614 | `const: @: neverPattern RxReadyNeverPattern\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5617 | `@: probe RxAnyProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5630 | `const: @: anyElement RxReadyAnyElement\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5633 | `@: probe RxLineCharProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5646 | `const: @: lineChar RxReadyLineChar\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5649 | `@: probe RxLineBreakProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5662 | `const: @: lineBreak RxReadyLineBreak\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5665 | `@: probe RxStartProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5678 | `const: @: start RxReadyStart\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5681 | `@: probe RxEndProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5694 | `const: @: end RxReadyEnd\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5697 | `@: probe RxLineStartProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5710 | `const: @: lineStart RxReadyLineStart\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5713 | `@: probe RxLineEndProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5726 | `const: @: lineEnd RxReadyLineEnd\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5729 | `@: probe RxPredicateProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5730 | `@: payload RxAsciiDigit\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5742 | `const: @: asciiDigit RxReadyAsciiDigit\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5745 | `@: probe RxPredicateProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5746 | `@: payload RxAsciiLetter\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5758 | `const: @: asciiLetter RxReadyAsciiLetter\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5761 | `@: probe RxPredicateProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5762 | `@: payload RxAsciiWord\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5774 | `const: @: asciiWord RxReadyAsciiWord\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5777 | `@: probe RxPredicateProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5778 | `@: payload RxAsciiSpace\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5790 | `const: @: asciiSpace RxReadyAsciiSpace\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5793 | `@: probe RxBoundaryProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5794 | `@: payload RxAsciiWord\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5806 | `const: @: wordBoundary RxReadyWordBoundary\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5821 | `@: info FxSeqInfo\get(source := patterns)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5826 | `@: item FxSeqRead\read(patterns; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5840 | `@: config RxPartsPrepare\prepare(patterns := patterns)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5853 | `@: config RxPartsPrepare\prepare(patterns := patterns)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 5962 | `@: maximum unbounded` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6142 | `@: captures RxCaptureAdd\add(candidate\captures; state\name…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6159 | `@: cursor RxOpen\open(payload\pattern; source; position; ca…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6167 | `@: cursor RxOpen\open(payload\pattern; source; start; captu…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6243 | `@: cursor RxOpen\open(pattern; source; position; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6265 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6266 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6276 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6277 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6305 | `@: selected RxSelectAt\select(source := state\source; patte…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6333 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6334 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6335 | `@: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6347 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6359 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6360 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6372 | `@: found RxFind\find(source := source; pattern := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6382 | `@: found RxMatchAt\matchAt(source := source; pattern := pat…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6392 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6393 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6399 | `@: found RxSelectAt\select(source := prepared; pattern := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6414 | `@: found RxWholeMatch\wholeMatch(source := source; pattern …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6459 | `@: latest RxCaptureLatest\find(result\captures; name)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6471 | `@: latest RxLastCapture\lastCapture(result; name)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6475 | `@: text RxSourceSlice\copyValue(span\prepared; span\begin; …` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6484 | `@: spans RxCaptureSpans\captureSpans(result; name)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6490 | `@: text RxSourceSlice\copyValue(span\prepared; span\begin; …` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6503 | `@: admittedReplacement replacement` | А | да | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6504 | `@: prepared RxPrepareSource\make(source := source)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6505 | `@: ready RxNormalize\make(value := pattern)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6506 | `@: state RxFindStateMake\make(prepared; ready)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6507 | `@: selected RxFindNext\step(state := state)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6511 | `@: replacementValue RxReplacementValue\make(admittedReplace…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6512 | `@: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6526 | `@: admittedReplacement replacement` | А | да | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6527 | `@: prepared RxPrepareSource\make(source := source)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6528 | `@: ready RxNormalize\make(value := pattern)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6529 | `@: state RxFindStateMake\make(prepared; ready)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6530 | `@: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6532 | `@: selected RxFindNext\step(state := state)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6535 | `@: replacementValue RxReplacementValue\make(admittedReplace…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6551 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6552 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6553 | `@: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6556 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6559 | `@: text RxSourceSlice\copyValue(prepared; copiedUntil; matc…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6563 | `@: tail RxSourceSlice\copyValue(prepared; copiedUntil; leng…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6605 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6620 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6627 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6634 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6643 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6664 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6740 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6741 | `@: flag FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6769 | `@: yes FxSeqEmpty\make(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6770 | `@: no FxSeqEmpty\make(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6773 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6774 | `@: flag FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6775 | `@: selected no` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6790 | `@: out FxSeqAllocate\make([]@; length(items))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6817 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6826 | `@: part FxSeqSlice\slice(items; at; at + count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6855 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6857 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6863 | `@: ready FxSeqAdmit\admit(out; separator)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6897 | `@: first FxSeqAllocate\make([]@; length(pairs))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6898 | `@: second FxSeqAllocate\make([]@; length(pairs))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6935 | `@: out FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6938 | `@: packed FxApply\apply(transform; FxOne\make(FxSeqRead\rea…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6981 | `@: out FxSeqAllocate\make([]@; count)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6982 | `@: accumulator seed` | А | да | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 6988 | `@: packed FxApply\apply(step; FxTwo\make(accumulator; FxSeq…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7019 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7025 | `@: key FxProjectValue\get(FxSeqRead\read(items; i); keyOf)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7052 | `@: out FxSeqAllocate\make([]@; size)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7069 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7084 | `@: out FxSeqAllocate\make([]@; length(rows))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7087 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7105 | `@: out FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7108 | `@: a fill` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7109 | `@: b fill` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7130 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7132 | `@: outcome FxTry\attempt(next; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7162 | `@: out FxSeqSlice\slice(items; 0; length(items))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7176 | `@: values FxUnique\unique(items; same)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7177 | `@: out FxSeqEmpty\make(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7180 | `@: value FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7213 | `@: missing FxStdSets\difference(first; second; same)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7232 | `@: value FxApply\apply(transform; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7244 | `@: accepted FxApply\apply(accepts; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7283 | `@: record FxApply\apply(fallback; ())` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7297 | `@: mapped FxMapOption\mapOption(input; whenPresent)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7319 | `@: value FxApply\apply(transform; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7331 | `@: reason FxApply\apply(transform; FxOne\make(input\reason))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7345 | `@: record FxApply\apply(fallback; FxOne\make(input\reason))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7369 | `# original failure name, payload and void/result distinctio…` | А | нет | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7378 | `@: outcome FxTry\attempt(operation; args)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7381 | `@: reason FxRecords\reference(outcome)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7412 | `@: labels RxNames\names(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7481 | `@: candidate FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7524 | `@: pairs FxZip\zip(keys; values)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7586 | `@: key FxSeqRead\read(properties; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7675 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7677 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7680 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7698 | `# FxWrap projects the resulting actual R/void; internal @ i…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7713 | `@: slot FxKernel\frameSlot(frame; 0; demand := 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7716 | `@: right FxFrameRead\read(frame; 2)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7717 | `@: args RxLogicalArguments\collect(left := left; right := \…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7718 | `@: depthSlot FxKernel\frameSlot(frame; 1; demand := 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7722 | `@: context FxKernel\operandDepthContext(frame; args)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7732 | `@: source FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7738 | `@: noResult FxKernel\normalizeType(void)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7739 | `@: inputs FxKernel\signatureData(inputTypes; noResult; ("le…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7740 | `@: output FxKernel\signatureData((); source\resultType; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7826 | `@: record FxApply\apply(order; FxTwo\make(first; second))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7853 | `@: a FxSeqInfo\get(first)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7854 | `@: b FxSeqInfo\get(second)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7855 | `@: selected order` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7951 | `@: padding FxStdCycle\cycle(fill; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7952 | `@: tail FxSeqSlice\slice(fill; 0; rest)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7953 | `@: extra FxSeqConcat\concat((padding; tail))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 7991 | `@: out FxSeqSlice\slice(text; 0; length(text))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8060 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8138 | `@: value FxSeqRead\read(items; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8142 | `@: candidate FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8143 | `@: selected FxNumericPair\choose(value; candidate; greatest)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8155 | `@: result FxNumericExtreme\find(items; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8163 | `@: result FxNumericExtreme\find(items; 1)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8171 | `@: result FxNumericExtreme\find(items; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8179 | `@: result FxNumericExtreme\find(items; 1)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8308 | `@: out FxSeqAllocate\make(profile\arrayType; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8309 | `@: current start` | А | да | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8312 | `@: following FxApply\apply(profile\advance; FxTwo\make(curr…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8409 | `@: types FxAsOperand\asOperand(RxTypes\types; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8410 | `@: names FxAsOperand\asOperand(RxNames\names; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8411 | `@: signature FxAsOperand\asOperand(RxSignature\signature; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8412 | `@: curry FxAsOperand\asOperand(FxLambda\lambda; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8413 | `@: apply FxAsOperand\asOperand(FxApply\apply; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8414 | `@: partial FxAsOperand\asOperand(FxPartial\partial; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8415 | `@: flip FxAsOperand\asOperand(FxFlip\flip; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8416 | `@: compose FxAsOperand\asOperand(FxCompose\compose; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8417 | `@: map FxAsOperand\asOperand(FxMap\map; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8418 | `@: filter FxAsOperand\asOperand(FxFilter\filter; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8419 | `@: foldl FxAsOperand\asOperand(FxFold\fold; sys\priority("+…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8420 | `@: zip FxAsOperand\asOperand(FxZip\zip; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8421 | `@: zipWith FxAsOperand\asOperand(FxZipWith\zipWith; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8422 | `@: scanl FxAsOperand\asOperand(FxScan\scan; sys\priority("+…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8423 | `@: traverse FxAsOperand\asOperand(FxTraverse\traverse; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8424 | `@: memoize FxAsOperand\asOperand(FxMemo\memo; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8425 | `@: fix FxAsOperand\asOperand(FxFix\fix; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8426 | `@: select FxAsOperand\asOperand(RxSelect\select; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8427 | `@: omit FxAsOperand\asOperand(RxOmit\omit; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8428 | `@: rename FxAsOperand\asOperand(RxRename\rename; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8429 | `@: reorder FxAsOperand\asOperand(RxReorder\reorder; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8430 | `@: project FxAsOperand\asOperand(RxProject\project; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8431 | `@: defaults FxAsOperand\asOperand(RxDefaults\defaults; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8432 | `@: diff FxAsOperand\asOperand(RxDiff\diff; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8433 | `@: patch FxAsOperand\asOperand(RxPatch\patch; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8434 | `@: bindFields FxAsOperand\asOperand(RxBindFields\bindFields…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8435 | `@: derive FxAsOperand\asOperand(RxDerive\derive; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8436 | `@: transpose FxAsOperand\asOperand(FxTranspose\transpose; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8437 | `@: groupBy FxAsOperand\asOperand(FxGroupBy\groupBy; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8438 | `@: lazy FxAsOperand\asOperand(FxLazy\lazy; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8439 | `@: force FxAsOperand\asOperand(FxForce\force; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8440 | `@: once FxAsOperand\asOperand(FxOnce\once; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8441 | `@: repeat FxAsOperand\asOperand(FxRepeat\repeat; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8442 | `@: runUntil FxAsOperand\asOperand(FxUntil\runUntil; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8443 | `@: retryCall FxAsOperand\asOperand(FxRetry\retryCall; sys\p…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8444 | `@: bracket FxAsOperand\asOperand(FxAround\around; sys\prior…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8445 | `@: recover FxAsOperand\asOperand(FxRecover\recover; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8446 | `@: adapter FxAsOperand\asOperand(FxAdapter\adapter; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8447 | `@: permute FxAsOperand\asOperand(FxPermute\permute; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8448 | `@: overload FxAsOperand\asOperand(FxOverload\overload; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8449 | `@: predicate FxAsOperand\asOperand(FxPredicate\predicate; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8450 | `@: guard FxAsOperand\asOperand(FxGuard\guard; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8451 | `@: trace FxAsOperand\asOperand(FxTrace\trace; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8452 | `@: contract FxAsOperand\asOperand(FxContract\contract; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8453 | `@: composeData FxAsOperand\asOperand(RxComposeData\composeD…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8454 | `@: some FxAsOperand\asOperand(FxSome\some; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8455 | `@: none FxAsOperand\asOperand(FxNone\none; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8456 | `@: ok FxAsOperand\asOperand(FxOk\ok; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8457 | `@: err FxAsOperand\asOperand(FxErr\err; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8458 | `@: list FxAsOperand\asOperand(FxList\list; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8459 | `@: done FxAsOperand\asOperand(FxDone\done; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8460 | `@: more FxAsOperand\asOperand(FxMore\more; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8461 | `@: trampoline FxAsOperand\asOperand(FxTrampoline\trampoline…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8462 | `@: range_default FxAsOperand\asOperand(FxSeqRange\range; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8463 | `@: range_profile FxAsOperand\asOperand(FxProfileRange\range…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8464 | `@: slice FxAsOperand\asOperand(FxSeqSlice\slice; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8465 | `@: reverse FxAsOperand\asOperand(FxSeqReverse\reverse; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8466 | `@: concat FxAsOperand\asOperand(FxSeqConcat\concat; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8467 | `@: compress FxAsOperand\asOperand(FxSeqCompress\compress; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8468 | `@: any FxAsOperand\asOperand(FxSeqAny\any; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8469 | `@: all FxAsOperand\asOperand(FxSeqAll\all; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8470 | `@: index FxAsOperand\asOperand(FxSeqIndex\index; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8471 | `@: count FxAsOperand\asOperand(FxSeqCount\count; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8472 | `@: replaceRange FxAsOperand\asOperand(FxSeqReplaceRange\rep…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8473 | `@: splice FxAsOperand\asOperand(FxSeqSplice\splice; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8474 | `@: append FxAsOperand\asOperand(FxSeqAppend\append; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8475 | `@: insert FxAsOperand\asOperand(FxSeqInsert\insert; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8476 | `@: deleteAt FxAsOperand\asOperand(FxSeqDeleteAt\deleteAt; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8477 | `@: literal FxAsOperand\asOperand(RxLiteral\literal; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8478 | `@: oneOf FxAsOperand\asOperand(RxMembers\oneOf; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8479 | `@: noneOf FxAsOperand\asOperand(RxMembers\noneOf; sys\prior…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8480 | `@: within FxAsOperand\asOperand(RxWithin\within; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8481 | `@: satisfy FxAsOperand\asOperand(RxSatisfy\satisfy; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8482 | `@: boundaryOf FxAsOperand\asOperand(RxBoundaryOf\boundaryOf…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8483 | `@: sameAs FxAsOperand\asOperand(RxSameAs\sameAs; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8484 | `@: choice FxAsOperand\asOperand(RxChoice\choice; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8485 | `@: repeated FxAsOperand\asOperand(RxRepeated\repeated; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8486 | `@: atomic FxAsOperand\asOperand(RxAtomic\atomic; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8487 | `@: capture FxAsOperand\asOperand(RxCapture\capture; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8488 | `@: ahead FxAsOperand\asOperand(RxAhead\ahead; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8489 | `@: notAhead FxAsOperand\asOperand(RxNotAhead\notAhead; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8490 | `@: behind FxAsOperand\asOperand(RxBehind\behind; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8491 | `@: notBehind FxAsOperand\asOperand(RxNotBehind\notBehind; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8492 | `@: utf8Text FxAsOperand\asOperand(RxUtf8Text\utf8Text; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8493 | `@: byteText FxAsOperand\asOperand(RxByteText\byteText; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8494 | `@: matchAt FxAsOperand\asOperand(RxMatchAt\matchAt; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8495 | `@: wholeMatch FxAsOperand\asOperand(RxWholeMatch\wholeMatch…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8496 | `@: find FxAsOperand\asOperand(RxFind\find; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8497 | `@: eachMatch FxAsOperand\asOperand(RxEachMatch\eachMatch; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8498 | `@: contains FxAsOperand\asOperand(RxContains\contains; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8499 | `@: hasPrefix FxAsOperand\asOperand(RxHasPrefix\hasPrefix; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8500 | `@: hasSuffix FxAsOperand\asOperand(RxHasSuffix\hasSuffix; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8501 | `@: matches FxAsOperand\asOperand(RxMatches\matches; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8502 | `@: matchedSpan FxAsOperand\asOperand(RxMatchedSpan\matchedS…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8503 | `@: matchedValue FxAsOperand\asOperand(RxMatchedValue\matche…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8504 | `@: captureSpans FxAsOperand\asOperand(RxCaptureSpans\captur…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8505 | `@: lastCapture FxAsOperand\asOperand(RxLastCapture\lastCapt…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8506 | `@: captureValue FxAsOperand\asOperand(RxCaptureValue\captur…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8507 | `@: captureValues FxAsOperand\asOperand(RxCaptureValues\capt…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8508 | `@: split FxAsOperand\asOperand(RxSplit\split; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8509 | `@: findFirst FxAsOperand\asOperand(FxFindFirst\findFirst; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8510 | `@: allOf FxAsOperand\asOperand(FxAllOf\allOf; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8511 | `@: equalFields FxAsOperand\asOperand(FxEqualFields\equalFie…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8512 | `@: retryPost FxAsOperand\asOperand(FxRetryPost\retryPost; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8513 | `@: sort FxAsOperand\asOperand(FxSort\sort; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8514 | `@: unique FxAsOperand\asOperand(FxUnique\unique; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8515 | `@: take FxAsOperand\asOperand(FxStdCut\take; sys\priority("…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8516 | `@: drop FxAsOperand\asOperand(FxStdCut\drop; sys\priority("…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8517 | `@: splitAt FxAsOperand\asOperand(FxStdCut\splitAt; sys\prio…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8518 | `@: takeWhile FxAsOperand\asOperand(FxStdPrefix\takeWhile; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8519 | `@: dropWhile FxAsOperand\asOperand(FxStdPrefix\dropWhile; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8520 | `@: span FxAsOperand\asOperand(FxStdPrefix\span; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8521 | `@: partition FxAsOperand\asOperand(FxStdPartition\partition…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8522 | `@: enumerate FxAsOperand\asOperand(FxStdEnumerate\enumerate…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8523 | `@: windows FxAsOperand\asOperand(FxStdWindows\windows; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8524 | `@: chunks FxAsOperand\asOperand(FxStdChunks\chunks; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8525 | `@: intersperse FxAsOperand\asOperand(FxStdIntersperse\inter…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8526 | `@: join_Array FxAsOperand\asOperand(FxStdJoin\join; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8527 | `@: join_text FxAsOperand\asOperand(FxTextJoin\join; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8528 | `@: unzip FxAsOperand\asOperand(FxStdUnzip\unzip; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8529 | `@: foldr FxAsOperand\asOperand(FxStdRightFold\foldr; sys\pr…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8530 | `@: scanr FxAsOperand\asOperand(FxStdRightFold\scanr; sys\pr…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8531 | `@: filterMap FxAsOperand\asOperand(FxStdMaybeMap\filterMap;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8532 | `@: mapWhile FxAsOperand\asOperand(FxStdMaybeMap\mapWhile; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8533 | `@: findMap FxAsOperand\asOperand(FxStdMaybeMap\findMap; sys…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8534 | `@: mapAccumL FxAsOperand\asOperand(FxStdMapAccum\mapAccumL;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8535 | `@: mapAccumR FxAsOperand\asOperand(FxStdMapAccum\mapAccumR;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8536 | `@: groupAdjacent FxAsOperand\asOperand(FxStdGroupAdjacent\g…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8537 | `@: replicate FxAsOperand\asOperand(FxStdReplicate\replicate…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8538 | `@: cycle_default FxAsOperand\asOperand(FxStdCycle\cycle; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8539 | `@: cycle_text FxAsOperand\asOperand(FxTextCycle\cycle; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8540 | `@: starmap FxAsOperand\asOperand(FxStdStarMap\starmap; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8541 | `@: zipLongest FxAsOperand\asOperand(FxStdZipLongest\zipLong…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8542 | `@: collect FxAsOperand\asOperand(FxStdCollect\collect; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8543 | `@: includes FxAsOperand\asOperand(FxStdMembership\includes;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8544 | `@: adjoin FxAsOperand\asOperand(FxStdAdjoin\adjoin; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8545 | `@: union FxAsOperand\asOperand(FxStdSets\union; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8546 | `@: intersection FxAsOperand\asOperand(FxStdSets\intersectio…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8547 | `@: difference FxAsOperand\asOperand(FxStdSets\difference; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8548 | `@: symmetricDifference FxAsOperand\asOperand(FxStdSets\symm…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8549 | `@: isSubset FxAsOperand\asOperand(FxStdSubset\isSubset; sys…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8550 | `@: mapOption FxAsOperand\asOperand(FxMapOption\mapOption; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8551 | `@: filterOption FxAsOperand\asOperand(FxFilterOption\filter…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8552 | `@: orElse FxAsOperand\asOperand(FxOrElse\orElse; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8553 | `@: orElseGet FxAsOperand\asOperand(FxOrElseGet\orElseGet; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8554 | `@: orElseOption FxAsOperand\asOperand(FxOrElseOption\orElse…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8555 | `@: foldOption FxAsOperand\asOperand(FxFoldOption\foldOption…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8556 | `@: flattenOption FxAsOperand\asOperand(FxFlattenOption\flat…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8557 | `@: mapResult FxAsOperand\asOperand(FxMapResult\mapResult; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8558 | `@: mapErr FxAsOperand\asOperand(FxMapErr\mapErr; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8559 | `@: orElseResult FxAsOperand\asOperand(FxOrElseResult\orElse…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8560 | `@: foldResult FxAsOperand\asOperand(FxFoldResult\foldResult…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8561 | `@: attempt FxAsOperand\asOperand(FxAttemptResult\attempt; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8562 | `@: tap FxAsOperand\asOperand(FxTap\tap; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8563 | `@: findField FxAsOperand\asOperand(FxFindField\findField; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8564 | `@: hasField FxAsOperand\asOperand(FxHasField\hasField; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8565 | `@: getField FxAsOperand\asOperand(FxGetField\getField; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8566 | `@: assoc FxAsOperand\asOperand(FxAssoc\assoc; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8567 | `@: pairlis FxAsOperand\asOperand(FxPairlis\pairlis; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8568 | `@: getProperty FxAsOperand\asOperand(FxGetProperty\getPrope…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8569 | `@: setProperty FxAsOperand\asOperand(FxSetProperty\setPrope…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8570 | `@: removeProperty FxAsOperand\asOperand(FxRemoveProperty\re…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8571 | `@: getProperties FxAsOperand\asOperand(FxGetProperties\getP…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8572 | `@: asOperand FxAsOperand\asOperand(FxAsOperand\asOperand; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8573 | `@: mismatch FxAsOperand\asOperand(FxMismatch\mismatch; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8574 | `@: searchSequence FxAsOperand\asOperand(FxSearchSequence\se…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8575 | `@: substitute FxAsOperand\asOperand(FxSubstitute\substitute…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8576 | `@: indexOf FxAsOperand\asOperand(FxIndexOf\indexOf; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8577 | `@: lastIndexOf FxAsOperand\asOperand(FxLastIndexOf\lastInde…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8578 | `@: compare FxAsOperand\asOperand(FxCompare\compare; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8579 | `@: trim_default FxAsOperand\asOperand(FxTrim\trim; sys\prio…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8580 | `@: trim_text FxAsOperand\asOperand(FxTextTrim\trim; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8581 | `@: trimStart_default FxAsOperand\asOperand(FxTrimStart\trim…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8582 | `@: trimStart_text FxAsOperand\asOperand(FxTextTrim\trimStar…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8583 | `@: trimEnd_default FxAsOperand\asOperand(FxTrimEnd\trim; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8584 | `@: trimEnd_text FxAsOperand\asOperand(FxTextTrim\trimEnd; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8585 | `@: padLeft_default FxAsOperand\asOperand(FxPadLeft\pad; sys…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8586 | `@: padLeft_text FxAsOperand\asOperand(FxTextPad\padLeft; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8587 | `@: padRight_default FxAsOperand\asOperand(FxPadRight\pad; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8588 | `@: padRight_text FxAsOperand\asOperand(FxTextPad\padRight; …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8589 | `@: translate FxAsOperand\asOperand(FxTranslate\translate; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8590 | `@: format_default FxAsOperand\asOperand(FxFormat\format; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8591 | `@: format_profile FxAsOperand\asOperand(FxProfileFormat\for…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8592 | `@: parse_default FxAsOperand\asOperand(FxParse\parse; sys\p…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8593 | `@: parse_profile FxAsOperand\asOperand(FxProfileParse\parse…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8594 | `@: removePrefix FxAsOperand\asOperand(FxRemovePrefix\remove…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8595 | `@: removeSuffix FxAsOperand\asOperand(FxRemoveSuffix\remove…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8596 | `@: sum FxAsOperand\asOperand(FxSum\sum; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8597 | `@: product FxAsOperand\asOperand(FxProduct\product; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8598 | `@: minimum FxAsOperand\asOperand(FxMinimum\minimum; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8599 | `@: maximum FxAsOperand\asOperand(FxMaximum\maximum; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8600 | `@: argMin FxAsOperand\asOperand(FxArgMin\argMin; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8601 | `@: argMax FxAsOperand\asOperand(FxArgMax\argMax; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8602 | `@: extrema FxAsOperand\asOperand(FxExtrema\extrema; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8603 | `@: min FxAsOperand\asOperand(FxMin\min; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8604 | `@: max FxAsOperand\asOperand(FxMax\max; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8605 | `@: minMax FxAsOperand\asOperand(FxMinMax\minMax; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8606 | `@: clamp FxAsOperand\asOperand(FxClamp\clamp; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8607 | `@: sign FxAsOperand\asOperand(FxSign\sign; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8608 | `@: gcd FxAsOperand\asOperand(FxGcd\gcd; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8609 | `@: lcm FxAsOperand\asOperand(FxLcm\lcm; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8610 | `@: divMod FxAsOperand\asOperand(FxDivMod\divMod; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8611 | `@: arrayView FxAsOperand\asOperand(RxArrayView\arrayView; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8612 | `@: element FxAsOperand\asOperand(RxElement\element; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8613 | `@: equals FxAsOperand\asOperand(FxEquals\equals; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8614 | `@: fill FxAsOperand\asOperand(FxArrayFill\fill; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8615 | `@: lowerBound FxAsOperand\asOperand(FxLowerBound\lowerBound…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8616 | `@: last FxAsOperand\asOperand(FxSeqLast\last; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8626 | `@: call RxTypes\types` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8627 | `@: operand StandardOperands\types` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8631 | `@: call RxNames\names` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8632 | `@: operand StandardOperands\names` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8636 | `@: call RxSignature\signature` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8637 | `@: operand StandardOperands\signature` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8641 | `@: call FxToTokens\`->`` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8642 | `@: operand FxToOperand\`->`` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8646 | `@: call FxLambda\lambda` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8647 | `@: operand StandardOperands\curry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8651 | `@: call FxApply\apply` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8652 | `@: operand StandardOperands\apply` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8656 | `@: call FxPartial\partial` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8657 | `@: operand StandardOperands\partial` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8661 | `@: call FxUncurry\uncurry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8662 | `@: operand FxUncurry\uncurry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8666 | `@: call FxFlip\flip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8667 | `@: operand StandardOperands\flip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8671 | `@: call FxCompose\compose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8672 | `@: operand StandardOperands\compose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8676 | `@: call FxIdentity\identity` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8677 | `@: operand FxIdentity\identity` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8681 | `@: call FxMap\map` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8682 | `@: operand StandardOperands\map` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8686 | `@: call FxFilter\filter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8687 | `@: operand StandardOperands\filter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8691 | `@: call FxFold\fold` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8692 | `@: operand StandardOperands\foldl` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8696 | `@: call FxZip\zip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8697 | `@: operand StandardOperands\zip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8701 | `@: call FxZipWith\zipWith` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8702 | `@: operand StandardOperands\zipWith` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8706 | `@: call FxScan\scan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8707 | `@: operand StandardOperands\scanl` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8711 | `@: call FxBind\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8712 | `@: operand FxMaybeBindOperand\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8714 | `@: call FxBindResult\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8715 | `@: operand FxResultBindOperand\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8717 | `@: call FxListBind\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8718 | `@: operand ArrayBinding\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8722 | `@: call FxTraverse\traverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8723 | `@: operand StandardOperands\traverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8727 | `@: call FxMemo\memo` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8728 | `@: operand StandardOperands\memoize` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8732 | `@: call FxFix\fix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8733 | `@: operand StandardOperands\fix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8737 | `@: call RxSelect\select` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8738 | `@: operand StandardOperands\select` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8742 | `@: call RxOmit\omit` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8743 | `@: operand StandardOperands\omit` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8747 | `@: call RxRename\rename` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8748 | `@: operand StandardOperands\rename` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8752 | `@: call RxReorder\reorder` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8753 | `@: operand StandardOperands\reorder` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8757 | `@: call RxProject\project` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8758 | `@: operand StandardOperands\project` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8762 | `@: call RxDefaults\defaults` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8763 | `@: operand StandardOperands\defaults` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8767 | `@: call RxDiff\diff` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8768 | `@: operand StandardOperands\diff` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8772 | `@: call RxPatch\patch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8773 | `@: operand StandardOperands\patch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8777 | `@: call RxBindFields\bindFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8778 | `@: operand StandardOperands\bindFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8782 | `@: call RxDerive\derive` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8783 | `@: operand StandardOperands\derive` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8787 | `@: call FxTranspose\transpose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8788 | `@: operand StandardOperands\transpose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8792 | `@: call FxGroupBy\groupBy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8793 | `@: operand StandardOperands\groupBy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8797 | `@: call FxLazy\lazy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8798 | `@: operand StandardOperands\lazy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8802 | `@: call FxForce\force` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8803 | `@: operand StandardOperands\force` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8807 | `@: call FxOnce\once` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8808 | `@: operand StandardOperands\once` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8812 | `@: call FxRepeat\repeat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8813 | `@: operand StandardOperands\repeat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8817 | `@: call FxUntil\runUntil` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8818 | `@: operand StandardOperands\runUntil` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8822 | `@: call FxRetry\retryCall` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8823 | `@: operand StandardOperands\retryCall` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8827 | `@: call FxAround\around` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8828 | `@: operand StandardOperands\bracket` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8832 | `@: call FxRecover\recover` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8833 | `@: operand StandardOperands\recover` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8837 | `@: call FxAdapter\adapter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8838 | `@: operand StandardOperands\adapter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8842 | `@: call FxPermute\permute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8843 | `@: operand StandardOperands\permute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8847 | `@: call FxOverload\overload` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8848 | `@: operand StandardOperands\overload` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8852 | `@: call FxPredicate\predicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8853 | `@: operand StandardOperands\predicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8857 | `@: call FxGuard\guard` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8858 | `@: operand StandardOperands\guard` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8862 | `@: call FxTrace\trace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8863 | `@: operand StandardOperands\trace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8867 | `@: call FxContract\contract` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8868 | `@: operand StandardOperands\contract` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8872 | `@: call RxComposeData\composeData` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8873 | `@: operand StandardOperands\composeData` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8877 | `@: call FxRecordOperands\record` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8878 | `@: operand FxRecordOperands\record` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8882 | `@: call FxSome\some` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8883 | `@: operand StandardOperands\some` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8887 | `@: call FxNone\none` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8888 | `@: operand StandardOperands\none` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8892 | `@: call FxOk\ok` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8893 | `@: operand StandardOperands\ok` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8897 | `@: call FxErr\err` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8898 | `@: operand StandardOperands\err` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8902 | `@: call FxList\list` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8903 | `@: operand StandardOperands\list` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8907 | `@: call FxDone\done` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8908 | `@: operand StandardOperands\done` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8912 | `@: call FxMore\more` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8913 | `@: operand StandardOperands\more` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8917 | `@: call FxTrampoline\trampoline` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8918 | `@: operand StandardOperands\trampoline` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8922 | `@: call FxSeqRange\range` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8923 | `@: operand StandardOperands\range_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8925 | `@: call FxProfileRange\range` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8926 | `@: operand StandardOperands\range_profile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8930 | `@: call FxSeqSlice\slice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8931 | `@: operand StandardOperands\slice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8935 | `@: call FxSeqReverse\reverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8936 | `@: operand StandardOperands\reverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8940 | `@: call FxSeqConcat\concat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8941 | `@: operand StandardOperands\concat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8945 | `@: call FxSeqCompress\compress` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8946 | `@: operand StandardOperands\compress` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8950 | `@: call FxSeqAny\any` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8951 | `@: operand StandardOperands\any` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8955 | `@: call FxSeqAll\all` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8956 | `@: operand StandardOperands\all` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8960 | `@: call FxSeqIndex\index` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8961 | `@: operand StandardOperands\index` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8965 | `@: call FxSeqCount\count` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8966 | `@: operand StandardOperands\count` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8970 | `@: call FxSeqReplaceRange\replaceRange` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8971 | `@: operand StandardOperands\replaceRange` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8975 | `@: call FxSeqSplice\splice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8976 | `@: operand StandardOperands\splice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8980 | `@: call FxSeqAppend\append` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8981 | `@: operand StandardOperands\append` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8985 | `@: call FxSeqInsert\insert` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8986 | `@: operand StandardOperands\insert` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8990 | `@: call FxSeqDeleteAt\deleteAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8991 | `@: operand StandardOperands\deleteAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8995 | `@: call RxLiteral\literal` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 8996 | `@: operand StandardOperands\literal` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9000 | `@: call RxMembers\oneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9001 | `@: operand StandardOperands\oneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9005 | `@: call RxMembers\noneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9006 | `@: operand StandardOperands\noneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9010 | `@: call RxWithin\within` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9011 | `@: operand StandardOperands\within` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9015 | `@: call RxSatisfy\satisfy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9016 | `@: operand StandardOperands\satisfy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9020 | `@: call RxBoundaryOf\boundaryOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9021 | `@: operand StandardOperands\boundaryOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9025 | `@: call RxSameAs\sameAs` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9026 | `@: operand StandardOperands\sameAs` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9030 | `@: call RxSequence\then` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9031 | `@: operand RxThenOperand\then` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9035 | `@: call RxChoice\choice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9036 | `@: operand StandardOperands\choice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9040 | `@: call RxRepeated\repeated` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9041 | `@: operand StandardOperands\repeated` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9045 | `@: call RxAtomic\atomic` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9046 | `@: operand StandardOperands\atomic` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9050 | `@: call RxCapture\capture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9051 | `@: operand StandardOperands\capture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9055 | `@: call RxAhead\ahead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9056 | `@: operand StandardOperands\ahead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9060 | `@: call RxNotAhead\notAhead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9061 | `@: operand StandardOperands\notAhead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9065 | `@: call RxBehind\behind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9066 | `@: operand StandardOperands\behind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9070 | `@: call RxNotBehind\notBehind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9071 | `@: operand StandardOperands\notBehind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9075 | `@: call RxUtf8Text\utf8Text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9076 | `@: operand StandardOperands\utf8Text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9080 | `@: call RxByteText\byteText` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9081 | `@: operand StandardOperands\byteText` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9085 | `@: call RxMatchAt\matchAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9086 | `@: operand StandardOperands\matchAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9090 | `@: call RxWholeMatch\wholeMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9091 | `@: operand StandardOperands\wholeMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9095 | `@: call RxFind\find` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9096 | `@: operand StandardOperands\find` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9100 | `@: call RxEachMatch\eachMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9101 | `@: operand StandardOperands\eachMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9105 | `@: call RxContains\contains` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9106 | `@: operand StandardOperands\contains` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9110 | `@: call RxHasPrefix\hasPrefix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9111 | `@: operand StandardOperands\hasPrefix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9115 | `@: call RxHasSuffix\hasSuffix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9116 | `@: operand StandardOperands\hasSuffix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9120 | `@: call RxMatches\matches` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9121 | `@: operand StandardOperands\matches` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9125 | `@: call RxMatchedSpan\matchedSpan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9126 | `@: operand StandardOperands\matchedSpan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9130 | `@: call RxMatchedValue\matchedValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9131 | `@: operand StandardOperands\matchedValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9135 | `@: call RxCaptureSpans\captureSpans` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9136 | `@: operand StandardOperands\captureSpans` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9140 | `@: call RxLastCapture\lastCapture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9141 | `@: operand StandardOperands\lastCapture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9145 | `@: call RxCaptureValue\captureValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9146 | `@: operand StandardOperands\captureValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9150 | `@: call RxCaptureValues\captureValues` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9151 | `@: operand StandardOperands\captureValues` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9155 | `@: call RxReplaceFirst\replaceFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9156 | `@: operand RxReplaceFirst\replaceFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9160 | `@: call RxReplace\replace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9161 | `@: operand RxReplace\replace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9165 | `@: call RxSplit\split` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9166 | `@: operand StandardOperands\split` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9170 | `@: call RxRepeatOperands\times` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9171 | `@: operand RxRepeatOperands\times` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9175 | `@: call RxRepeatOperands\atLeast` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9176 | `@: operand RxRepeatOperands\atLeast` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9180 | `@: call RxRepeatOperands\atMost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9181 | `@: operand RxRepeatOperands\atMost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9185 | `@: call RxRepeatOperands\optional` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9186 | `@: operand RxRepeatOperands\optional` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9190 | `@: call FxFindFirst\findFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9191 | `@: operand StandardOperands\findFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9195 | `@: call FxAllOf\allOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9196 | `@: operand StandardOperands\allOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9200 | `@: call FxEqualFields\equalFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9201 | `@: operand StandardOperands\equalFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9205 | `@: call FxRetryPost\retryPost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9206 | `@: operand StandardOperands\retryPost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9210 | `@: call FxBetween\between` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9211 | `@: operand FxBetween\between` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9215 | `@: call FxIterateUntilStop\iterateUntilStop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9216 | `@: operand FxIterateUntilStop\iterateUntilStop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9220 | `@: call FxSort\sort` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9221 | `@: operand StandardOperands\sort` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9225 | `@: call FxUnique\unique` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9226 | `@: operand StandardOperands\unique` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9230 | `@: call FxStdCut\take` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9231 | `@: operand StandardOperands\take` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9235 | `@: call FxStdCut\drop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9236 | `@: operand StandardOperands\drop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9240 | `@: call FxStdCut\splitAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9241 | `@: operand StandardOperands\splitAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9245 | `@: call FxStdPrefix\takeWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9246 | `@: operand StandardOperands\takeWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9250 | `@: call FxStdPrefix\dropWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9251 | `@: operand StandardOperands\dropWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9255 | `@: call FxStdPrefix\span` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9256 | `@: operand StandardOperands\span` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9260 | `@: call FxStdPartition\partition` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9261 | `@: operand StandardOperands\partition` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9265 | `@: call FxStdEnumerate\enumerate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9266 | `@: operand StandardOperands\enumerate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9270 | `@: call FxStdWindows\windows` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9271 | `@: operand StandardOperands\windows` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9275 | `@: call FxStdChunks\chunks` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9276 | `@: operand StandardOperands\chunks` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9280 | `@: call FxStdIntersperse\intersperse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9281 | `@: operand StandardOperands\intersperse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9285 | `@: call FxStdJoin\join` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9286 | `@: operand StandardOperands\join_Array` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9288 | `@: call FxTextJoin\join` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9289 | `@: operand StandardOperands\join_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9293 | `@: call FxStdUnzip\unzip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9294 | `@: operand StandardOperands\unzip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9298 | `@: call FxStdRightFold\foldr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9299 | `@: operand StandardOperands\foldr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9303 | `@: call FxStdRightFold\scanr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9304 | `@: operand StandardOperands\scanr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9308 | `@: call FxStdMaybeMap\filterMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9309 | `@: operand StandardOperands\filterMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9313 | `@: call FxStdMaybeMap\mapWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9314 | `@: operand StandardOperands\mapWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9318 | `@: call FxStdMaybeMap\findMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9319 | `@: operand StandardOperands\findMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9323 | `@: call FxStdMapAccum\mapAccumL` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9324 | `@: operand StandardOperands\mapAccumL` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9328 | `@: call FxStdMapAccum\mapAccumR` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9329 | `@: operand StandardOperands\mapAccumR` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9333 | `@: call FxStdGroupAdjacent\groupAdjacent` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9334 | `@: operand StandardOperands\groupAdjacent` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9338 | `@: call FxStdReplicate\replicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9339 | `@: operand StandardOperands\replicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9343 | `@: call FxStdCycle\cycle` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9344 | `@: operand StandardOperands\cycle_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9346 | `@: call FxTextCycle\cycle` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9347 | `@: operand StandardOperands\cycle_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9351 | `@: call FxStdStarMap\starmap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9352 | `@: operand StandardOperands\starmap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9356 | `@: call FxStdZipLongest\zipLongest` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9357 | `@: operand StandardOperands\zipLongest` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9361 | `@: call FxStdCollect\collect` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9362 | `@: operand StandardOperands\collect` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9366 | `@: call FxStdMembership\includes` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9367 | `@: operand StandardOperands\includes` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9371 | `@: call FxStdAdjoin\adjoin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9372 | `@: operand StandardOperands\adjoin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9376 | `@: call FxStdSets\union` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9377 | `@: operand StandardOperands\union` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9381 | `@: call FxStdSets\intersection` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9382 | `@: operand StandardOperands\intersection` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9386 | `@: call FxStdSets\difference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9387 | `@: operand StandardOperands\difference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9391 | `@: call FxStdSets\symmetricDifference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9392 | `@: operand StandardOperands\symmetricDifference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9396 | `@: call FxStdSubset\isSubset` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9397 | `@: operand StandardOperands\isSubset` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9401 | `@: call FxMapOption\mapOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9402 | `@: operand StandardOperands\mapOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9406 | `@: call FxFilterOption\filterOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9407 | `@: operand StandardOperands\filterOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9411 | `@: call FxOrElse\orElse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9412 | `@: operand StandardOperands\orElse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9416 | `@: call FxOrElseGet\orElseGet` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9417 | `@: operand StandardOperands\orElseGet` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9421 | `@: call FxOrElseOption\orElseOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9422 | `@: operand StandardOperands\orElseOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9426 | `@: call FxFoldOption\foldOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9427 | `@: operand StandardOperands\foldOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9431 | `@: call FxFlattenOption\flattenOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9432 | `@: operand StandardOperands\flattenOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9436 | `@: call FxMapResult\mapResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9437 | `@: operand StandardOperands\mapResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9441 | `@: call FxMapErr\mapErr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9442 | `@: operand StandardOperands\mapErr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9446 | `@: call FxOrElseResult\orElseResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9447 | `@: operand StandardOperands\orElseResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9451 | `@: call FxFoldResult\foldResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9452 | `@: operand StandardOperands\foldResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9456 | `@: call FxAttemptResult\attempt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9457 | `@: operand StandardOperands\attempt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9461 | `@: call FxTap\tap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9462 | `@: operand StandardOperands\tap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9466 | `@: call FxFindField\findField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9467 | `@: operand StandardOperands\findField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9471 | `@: call FxHasField\hasField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9472 | `@: operand StandardOperands\hasField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9476 | `@: call FxGetField\getField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9477 | `@: operand StandardOperands\getField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9481 | `@: call FxAssoc\assoc` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9482 | `@: operand StandardOperands\assoc` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9486 | `@: call FxPairlis\pairlis` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9487 | `@: operand StandardOperands\pairlis` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9491 | `@: call FxGetProperty\getProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9492 | `@: operand StandardOperands\getProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9496 | `@: call FxSetProperty\setProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9497 | `@: operand StandardOperands\setProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9501 | `@: call FxRemoveProperty\removeProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9502 | `@: operand StandardOperands\removeProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9506 | `@: call FxGetProperties\getProperties` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9507 | `@: operand StandardOperands\getProperties` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9511 | `@: call FxAsOperand\asOperand` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9512 | `@: operand StandardOperands\asOperand` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9516 | `@: call FxMismatch\mismatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9517 | `@: operand StandardOperands\mismatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9521 | `@: call FxSearchSequence\searchSequence` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9522 | `@: operand StandardOperands\searchSequence` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9526 | `@: call FxSubstitute\substitute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9527 | `@: operand StandardOperands\substitute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9531 | `@: call FxIndexOf\indexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9532 | `@: operand StandardOperands\indexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9536 | `@: call FxLastIndexOf\lastIndexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9537 | `@: operand StandardOperands\lastIndexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9541 | `@: call FxCompare\compare` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9542 | `@: operand StandardOperands\compare` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9546 | `@: call FxTrim\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9547 | `@: operand StandardOperands\trim_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9549 | `@: call FxTextTrim\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9550 | `@: operand StandardOperands\trim_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9554 | `@: call FxTrimStart\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9555 | `@: operand StandardOperands\trimStart_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9557 | `@: call FxTextTrim\trimStart` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9558 | `@: operand StandardOperands\trimStart_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9562 | `@: call FxTrimEnd\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9563 | `@: operand StandardOperands\trimEnd_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9565 | `@: call FxTextTrim\trimEnd` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9566 | `@: operand StandardOperands\trimEnd_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9570 | `@: call FxPadLeft\pad` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9571 | `@: operand StandardOperands\padLeft_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9573 | `@: call FxTextPad\padLeft` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9574 | `@: operand StandardOperands\padLeft_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9578 | `@: call FxPadRight\pad` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9579 | `@: operand StandardOperands\padRight_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9581 | `@: call FxTextPad\padRight` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9582 | `@: operand StandardOperands\padRight_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9586 | `@: call FxTranslate\translate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9587 | `@: operand StandardOperands\translate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9591 | `@: call FxFormat\format` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9592 | `@: operand StandardOperands\format_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9594 | `@: call FxProfileFormat\format` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9595 | `@: operand StandardOperands\format_profile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9599 | `@: call FxParse\parse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9600 | `@: operand StandardOperands\parse_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9602 | `@: call FxProfileParse\parse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9603 | `@: operand StandardOperands\parse_profile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9607 | `@: call FxRemovePrefix\remove` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9608 | `@: operand StandardOperands\removePrefix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9612 | `@: call FxRemoveSuffix\remove` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9613 | `@: operand StandardOperands\removeSuffix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9617 | `@: call FxSum\sum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9618 | `@: operand StandardOperands\sum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9622 | `@: call FxProduct\product` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9623 | `@: operand StandardOperands\product` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9627 | `@: call FxMinimum\minimum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9628 | `@: operand StandardOperands\minimum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9632 | `@: call FxMaximum\maximum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9633 | `@: operand StandardOperands\maximum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9637 | `@: call FxArgMin\argMin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9638 | `@: operand StandardOperands\argMin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9642 | `@: call FxArgMax\argMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9643 | `@: operand StandardOperands\argMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9647 | `@: call FxExtrema\extrema` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9648 | `@: operand StandardOperands\extrema` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9652 | `@: call FxMin\min` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9653 | `@: operand StandardOperands\min` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9657 | `@: call FxMax\max` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9658 | `@: operand StandardOperands\max` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9662 | `@: call FxMinMax\minMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9663 | `@: operand StandardOperands\minMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9667 | `@: call FxClamp\clamp` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9668 | `@: operand StandardOperands\clamp` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9672 | `@: call FxSign\sign` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9673 | `@: operand StandardOperands\sign` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9677 | `@: call FxGcd\gcd` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9678 | `@: operand StandardOperands\gcd` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9682 | `@: call FxLcm\lcm` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9683 | `@: operand StandardOperands\lcm` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9687 | `@: call FxDivMod\divMod` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9688 | `@: operand StandardOperands\divMod` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9692 | `@: call FxValueType\type` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9693 | `@: operand FxTypeOperand\type` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9697 | `@: call RxArrayView\arrayView` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9698 | `@: operand StandardOperands\arrayView` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9702 | `@: call RxElement\element` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9703 | `@: operand StandardOperands\element` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9707 | `@: call FxEquals\equals` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9708 | `@: operand StandardOperands\equals` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9712 | `@: call FxPipe\pipe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9713 | `@: operand FxPipeBuild\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9717 | `@: call FxRetryValue\retry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9718 | `@: operand FxRetryBuild\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9722 | `@: call FxArrayFill\fill` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9723 | `@: operand StandardOperands\fill` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9727 | `@: call FxLowerBound\lowerBound` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9728 | `@: operand StandardOperands\lowerBound` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9732 | `@: call FxSeqLast\last` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9733 | `@: operand StandardOperands\last` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9741 | `@: types RxTypes\types` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9742 | `@: names RxNames\names` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9743 | `@: signature RxSignature\signature` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9745 | `@: curry FxLambda\lambda` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9746 | `@: apply FxApply\apply` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9747 | `@: partial FxPartial\partial` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9748 | `@: uncurry FxUncurry\uncurry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9749 | `@: flip FxFlip\flip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9750 | `@: compose FxCompose\compose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9751 | `@: identity FxIdentity\identity` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9752 | `@: map FxMap\map` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9753 | `@: filter FxFilter\filter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9754 | `@: foldl FxFold\fold` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9755 | `@: zip FxZip\zip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9756 | `@: zipWith FxZipWith\zipWith` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9757 | `@: scanl FxScan\scan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9758 | `@: bind FxBind\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9759 | `@: traverse FxTraverse\traverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9760 | `@: memoize FxMemo\memo` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9761 | `@: fix FxFix\fix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9762 | `@: select RxSelect\select` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9763 | `@: omit RxOmit\omit` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9764 | `@: rename RxRename\rename` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9765 | `@: reorder RxReorder\reorder` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9766 | `@: project RxProject\project` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9767 | `@: defaults RxDefaults\defaults` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9768 | `@: diff RxDiff\diff` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9769 | `@: patch RxPatch\patch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9770 | `@: bindFields RxBindFields\bindFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9771 | `@: derive RxDerive\derive` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9772 | `@: transpose FxTranspose\transpose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9773 | `@: groupBy FxGroupBy\groupBy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9774 | `@: lazy FxLazy\lazy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9775 | `@: force FxForce\force` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9776 | `@: once FxOnce\once` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9777 | `@: repeat FxRepeat\repeat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9778 | `@: runUntil FxUntil\runUntil` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9779 | `@: retryCall FxRetry\retryCall` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9780 | `@: bracket FxAround\around` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9781 | `@: recover FxRecover\recover` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9782 | `@: adapter FxAdapter\adapter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9783 | `@: permute FxPermute\permute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9784 | `@: overload FxOverload\overload` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9785 | `@: predicate FxPredicate\predicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9786 | `@: guard FxGuard\guard` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9787 | `@: trace FxTrace\trace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9788 | `@: contract FxContract\contract` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9789 | `@: composeData RxComposeData\composeData` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9790 | `@: record FxRecordOperands\record` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9791 | `@: some FxSome\some` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9792 | `@: none FxNone\none` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9793 | `@: ok FxOk\ok` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9794 | `@: err FxErr\err` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9795 | `@: list FxList\list` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9796 | `@: done FxDone\done` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9797 | `@: more FxMore\more` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9798 | `@: trampoline FxTrampoline\trampoline` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9799 | `@: range FxSeqRange\range` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9800 | `@: slice FxSeqSlice\slice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9801 | `@: reverse FxSeqReverse\reverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9802 | `@: concat FxSeqConcat\concat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9803 | `@: compress FxSeqCompress\compress` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9804 | `@: any FxSeqAny\any` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9805 | `@: all FxSeqAll\all` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9806 | `@: index FxSeqIndex\index` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9807 | `@: count FxSeqCount\count` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9808 | `@: replaceRange FxSeqReplaceRange\replaceRange` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9809 | `@: splice FxSeqSplice\splice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9810 | `@: append FxSeqAppend\append` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9811 | `@: insert FxSeqInsert\insert` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9812 | `@: deleteAt FxSeqDeleteAt\deleteAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9813 | `@: literal RxLiteral\literal` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9814 | `@: oneOf RxMembers\oneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9815 | `@: noneOf RxMembers\noneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9816 | `@: within RxWithin\within` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9817 | `@: satisfy RxSatisfy\satisfy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9818 | `@: boundaryOf RxBoundaryOf\boundaryOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9819 | `@: sameAs RxSameAs\sameAs` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9820 | `@: then RxSequence\then` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9821 | `@: choice RxChoice\choice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9822 | `@: repeated RxRepeated\repeated` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9823 | `@: atomic RxAtomic\atomic` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9824 | `@: capture RxCapture\capture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9825 | `@: ahead RxAhead\ahead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9826 | `@: notAhead RxNotAhead\notAhead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9827 | `@: behind RxBehind\behind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9828 | `@: notBehind RxNotBehind\notBehind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9829 | `@: utf8Text RxUtf8Text\utf8Text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9830 | `@: byteText RxByteText\byteText` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9831 | `@: matchAt RxMatchAt\matchAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9832 | `@: wholeMatch RxWholeMatch\wholeMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9833 | `@: find RxFind\find` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9834 | `@: eachMatch RxEachMatch\eachMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9835 | `@: contains RxContains\contains` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9836 | `@: hasPrefix RxHasPrefix\hasPrefix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9837 | `@: hasSuffix RxHasSuffix\hasSuffix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9838 | `@: matches RxMatches\matches` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9839 | `@: matchedSpan RxMatchedSpan\matchedSpan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9840 | `@: matchedValue RxMatchedValue\matchedValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9841 | `@: captureSpans RxCaptureSpans\captureSpans` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9842 | `@: lastCapture RxLastCapture\lastCapture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9843 | `@: captureValue RxCaptureValue\captureValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9844 | `@: captureValues RxCaptureValues\captureValues` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9845 | `@: replaceFirst RxReplaceFirst\replaceFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9846 | `@: replace RxReplace\replace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9847 | `@: split RxSplit\split` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9848 | `@: times RxRepeatOperands\times` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9849 | `@: atLeast RxRepeatOperands\atLeast` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9850 | `@: atMost RxRepeatOperands\atMost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9851 | `@: optional RxRepeatOperands\optional` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9852 | `@: findFirst FxFindFirst\findFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9853 | `@: allOf FxAllOf\allOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9854 | `@: equalFields FxEqualFields\equalFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9855 | `@: retryPost FxRetryPost\retryPost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9856 | `@: between FxBetween\between` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9857 | `@: iterateUntilStop FxIterateUntilStop\iterateUntilStop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9858 | `@: sort FxSort\sort` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9859 | `@: unique FxUnique\unique` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9860 | `@: take FxStdCut\take` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9861 | `@: drop FxStdCut\drop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9862 | `@: splitAt FxStdCut\splitAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9863 | `@: takeWhile FxStdPrefix\takeWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9864 | `@: dropWhile FxStdPrefix\dropWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9865 | `@: span FxStdPrefix\span` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9866 | `@: partition FxStdPartition\partition` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9867 | `@: enumerate FxStdEnumerate\enumerate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9868 | `@: windows FxStdWindows\windows` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9869 | `@: chunks FxStdChunks\chunks` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9870 | `@: intersperse FxStdIntersperse\intersperse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9871 | `@: join FxStdJoin\join` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9872 | `@: unzip FxStdUnzip\unzip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9873 | `@: foldr FxStdRightFold\foldr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9874 | `@: scanr FxStdRightFold\scanr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9875 | `@: filterMap FxStdMaybeMap\filterMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9876 | `@: mapWhile FxStdMaybeMap\mapWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9877 | `@: findMap FxStdMaybeMap\findMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9878 | `@: mapAccumL FxStdMapAccum\mapAccumL` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9879 | `@: mapAccumR FxStdMapAccum\mapAccumR` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9880 | `@: groupAdjacent FxStdGroupAdjacent\groupAdjacent` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9881 | `@: replicate FxStdReplicate\replicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9882 | `@: cycle FxStdCycle\cycle` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9883 | `@: starmap FxStdStarMap\starmap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9884 | `@: zipLongest FxStdZipLongest\zipLongest` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9885 | `@: collect FxStdCollect\collect` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9886 | `@: includes FxStdMembership\includes` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9887 | `@: adjoin FxStdAdjoin\adjoin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9888 | `@: union FxStdSets\union` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9889 | `@: intersection FxStdSets\intersection` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9890 | `@: difference FxStdSets\difference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9891 | `@: symmetricDifference FxStdSets\symmetricDifference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9892 | `@: isSubset FxStdSubset\isSubset` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9893 | `@: mapOption FxMapOption\mapOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9894 | `@: filterOption FxFilterOption\filterOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9895 | `@: orElse FxOrElse\orElse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9896 | `@: orElseGet FxOrElseGet\orElseGet` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9897 | `@: orElseOption FxOrElseOption\orElseOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9898 | `@: foldOption FxFoldOption\foldOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9899 | `@: flattenOption FxFlattenOption\flattenOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9900 | `@: mapResult FxMapResult\mapResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9901 | `@: mapErr FxMapErr\mapErr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9902 | `@: orElseResult FxOrElseResult\orElseResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9903 | `@: foldResult FxFoldResult\foldResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9904 | `@: attempt FxAttemptResult\attempt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9905 | `@: tap FxTap\tap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9906 | `@: findField FxFindField\findField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9907 | `@: hasField FxHasField\hasField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9908 | `@: getField FxGetField\getField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9909 | `@: assoc FxAssoc\assoc` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9910 | `@: pairlis FxPairlis\pairlis` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9911 | `@: getProperty FxGetProperty\getProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9912 | `@: setProperty FxSetProperty\setProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9913 | `@: removeProperty FxRemoveProperty\removeProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9914 | `@: getProperties FxGetProperties\getProperties` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9915 | `@: asOperand FxAsOperand\asOperand` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9916 | `@: mismatch FxMismatch\mismatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9917 | `@: searchSequence FxSearchSequence\searchSequence` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9918 | `@: substitute FxSubstitute\substitute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9919 | `@: indexOf FxIndexOf\indexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9920 | `@: lastIndexOf FxLastIndexOf\lastIndexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9921 | `@: compare FxCompare\compare` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9922 | `@: trim FxTrim\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9923 | `@: trimStart FxTrimStart\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9924 | `@: trimEnd FxTrimEnd\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9925 | `@: padLeft FxPadLeft\pad` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9926 | `@: padRight FxPadRight\pad` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9927 | `@: translate FxTranslate\translate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9928 | `@: format FxFormat\format` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9929 | `@: parse FxParse\parse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9930 | `@: removePrefix FxRemovePrefix\remove` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9931 | `@: removeSuffix FxRemoveSuffix\remove` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9932 | `@: sum FxSum\sum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9933 | `@: product FxProduct\product` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9934 | `@: minimum FxMinimum\minimum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9935 | `@: maximum FxMaximum\maximum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9936 | `@: argMin FxArgMin\argMin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9937 | `@: argMax FxArgMax\argMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9938 | `@: extrema FxExtrema\extrema` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9939 | `@: min FxMin\min` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9940 | `@: max FxMax\max` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9941 | `@: minMax FxMinMax\minMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9942 | `@: clamp FxClamp\clamp` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9943 | `@: sign FxSign\sign` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9944 | `@: gcd FxGcd\gcd` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9945 | `@: lcm FxLcm\lcm` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9946 | `@: divMod FxDivMod\divMod` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9947 | `@: type FxValueType\type` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9948 | `@: arrayView RxArrayView\arrayView` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9949 | `@: element RxElement\element` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9950 | `@: equals FxEquals\equals` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9951 | `@: pipe FxPipe\pipe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9952 | `@: retry FxRetryValue\retry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9953 | `@: fill FxArrayFill\fill` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9954 | `@: lowerBound FxLowerBound\lowerBound` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 9955 | `@: last FxSeqLast\last` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10038 | `@: mixed FxLambda\lambda(operation := FxMixedTarget\evaluat…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10051 | `@: bound FxPartial\partial(FxMixedTarget\evaluate; prefix)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10053 | `@: flipped FxFlip\flip(operation := FxMixedTarget\evaluate)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10055 | `@: mixedInfo FxKernel\signature(subject := FxMixedTarget\ev…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10056 | `@: mixedContract FxSignatures\make(mixedInfo\inputTypes; mi…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10057 | `@: flattened FxUncurry\uncurry(mixed; mixedContract; FxStag…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10060 | `@: same FxPartial\partial(FxMixedTarget\evaluate; empty)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10067 | `@: thunk FxPartial\partial(FxMixedTarget\evaluate; all)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10071 | `@: noArgs FxLambda\lambda(operation := FxNullaryTarget\valu…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10073 | `@: pair FxLambda\lambda(operation := FxPairTarget\create)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10081 | `@: procedure FxLambda\lambda(operation := FxProcedureTarget…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10086 | `@: returnsCallable FxLambda\lambda(operation := FxCallableR…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10124 | `@: picked RxSelect\select(RxStructureSample; (2;0;2))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10128 | `@: kept RxOmit\omit(RxStructureSample; (1;1))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10132 | `@: swapped RxReorder\reorder(RxStructureSample; (2;1;0))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10133 | `@: change RxDiff\diff(RxStructureSample; swapped)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10134 | `@: replay RxPatch\patch(RxStructureSample; change)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10140 | `@: toEmpty RxDiff\diff(RxStructureSample; empty)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10141 | `@: cleared RxPatch\patch(RxStructureSample; toEmpty)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10143 | `@: fromEmpty RxDiff\diff(empty; RxStructureSample)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10144 | `@: restored RxPatch\patch(empty; fromEmpty)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10147 | `@: copied RxProject\project(RxStructureSample; (2;0;2))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10151 | `@: filled RxDefaults\defaults((int: x 0); (int: x 7; int: y…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10153 | `@: extended RxDerive\derive((int: x 1); (int: y 2))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10155 | `@: add5 RxBindFields\bindFields(RxAdditionSample\add; (int:…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10212 | `@: info FxKernel\signature(subject := made)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10237 | `@: made FxToTypes\`->`(inputs := tokens; result := FxFnUnin…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10238 | `@: info FxKernel\signature(subject := made)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10258 | `# 3. Полное описание void берётся из согласованного результ…` | А | да | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10259 | `# Мы не выдумываем недокументированный литерал void, void: …` | А | да | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10266 | `@: original FxKernel\signature(subject := FxFnProcedureTarg…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10269 | `@: made FxToTypes\`->`(inputs := tokens; result := original…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10270 | `@: info FxKernel\signature(subject := made)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10311 | `@: s FxAssignmentSource` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10342 | `# - для void отдельно отличать отсутствие результата от пус…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10362 | `@: originalInfo FxKernel\signature(subject := FxMixedTarget…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10363 | `@: tokenContract FxToTypes\`->`(inputs := originalInfo\inpu…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10368 | `@: generated FxPartial\partial(FxMixedTarget\evaluate; pref…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10372 | `@: legacyInfo FxKernel\signature(subject := FxLegacyMixedCo…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10373 | `@: tokenInfo FxKernel\signature(subject := tokenContract)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10378 | `# void остаётся отсутствием return, не @0, int0 или пустой …` | А | да | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10379 | `@: procedureInfo FxKernel\signature(subject := FxProcedureT…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10380 | `@: procedureType FxToTypes\`->`(inputs := procedureInfo\inp…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10382 | `@: generatedProcedure FxPartial\partial(FxProcedureTarget\r…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10388 | `# Нулевая арность не подменяется одним фиктивным void-парам…` | А | да | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10389 | `@: nullaryInfo FxKernel\signature(subject := FxNullaryTarge…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10390 | `@: nullaryType FxToTypes\`->`(inputs := empty; result := nu…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10392 | `@: generatedNullary FxPartial\partial(FxNullaryTarget\value…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10447 | `@: textSizes FxMap\map(items := ("a"; "abcd"); transform :=…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10449 | `@: doubles FxMap\map(items := (1.5; 2.5); transform := FxDo…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10451 | `@: maybe FxSome\some(value := ("abc" FxRecordOperands\recor…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10452 | `@: bound FxBind\bind(maybe; FxStringMaybe\accept)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10455 | `@: absent FxBind\bind(FxNone\none(); FxStringMaybe\accept)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10457 | `@: terminal FxDone\done(value := ("answer" FxRecordOperands…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10458 | `@: terminalRecord FxTrampoline\trampoline(current := termin…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10461 | `@: lazyValue FxLazy\lazy(operation := FxNullaryTarget\value)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10467 | `@: selected RxSelect\select(mixed; (2; 0))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10558 | `@: mapped FxMap\map(input; FxSeqProbeScale\run)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10561 | `@: filtered FxFilter\filter(input; FxSeqProbeOdd\run)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10564 | `@: total FxFold\fold(input; (10 FxRecordOperands\record); F…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10566 | `@: states FxScan\scan(input; (10 FxRecordOperands\record); …` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10568 | `@: positions FxSeqRange\range(1; 7; 2)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10578 | `@: denseConcat FxSeqConcat\concat(parts := (input; ([]int: …` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10581 | `@: mixedConcat FxSeqConcat\concat(parts := (input; (4; 5)))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10584 | `@: listed FxSeqList\list(input)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10587 | `@: flattened FxSeqBind\bind((1; 2); FxSeqProbeDuplicate\run)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10589 | `@: zipped FxZip\zip(first := (1; 2; 3); second := (10; 20))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10593 | `@: traversed FxTraverse\traverse((1; 2); FxSeqProbeSome\run)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10596 | `@: groups FxGroupBy\groupBy((1; 2; 3; 4); FxSeqProbeKey\run…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10600 | `@: columns FxTranspose\transpose(rows := (([]int: [1 2]); (…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10625 | `@: found FxSeqIndex\index(input; FxSeqProbeOdd\run)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10635 | `@: missing FxSeqIndex\index(empty; FxSeqProbeOdd\run)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10638 | `@: zeroIndex FxSeqIndex\index((1); FxSeqProbeOdd\run)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10647 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10648 | `@: replaced FxSeqReplaceRange\replaceRange(values; 1; 3; (9…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10653 | `@: appended FxSeqAppend\append(values; values)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10666 | `@: selected FxSeqSelect\select(source; (1; 0; 1))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10673 | `@: copied FxSeqProject\project(source; (0; 1))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10683 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10684 | `@: removed FxSeqSplice\splice(values; 1; 3; (9; 8; 7))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10697 | `@: oldMiddle FxSeqSplice\splice(overlap; 1; 3; overlap)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10701 | `@: textAlias text` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10721 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10722 | `@: removed FxSeqSplice\splice(values; 1; 2; (third; first))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10735 | `@: oldMiddle FxSeqSplice\splice(overlap; 1; 2; overlap)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10769 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10770 | `@: emptyCut FxSeqSplice\splice(values; 1; 1; (7))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10778 | `@: entire FxSeqSplice\splice(values; 0; length(values); ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10781 | `@: emptyAgain FxSeqSplice\splice(values; 0; 0; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10792 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10811 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11065 | `@: same FxPartial\partial(FxAdapterOwnDefault\value; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11071 | `@: unused FxPartial\partial(FxAdapterUnused\skip; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11072 | `@: description RxSignature\signature(unused)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11076 | `@: demanded FxPartial\partial(FxAdapterUnused\use; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11088 | `@: lexicalInput FxPartial\partial(FxAdapterLexical\value; (…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11092 | `@: dependent FxPartial\partial(FxAdapterDependent\value; (5…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11098 | `@: onceValue FxOnce\once(FxAdapterUnused\skip)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11106 | `@: guarded FxGuard\guard(FxAdapterGuarded\value; FxAdapterP…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11110 | `@: traced FxTrace\trace(FxAdapterGuarded\value; FxAdapterPa…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11122 | `@: flattened FxUncurry\uncurry(FxAdapterExactChain\next; Fx…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11132 | `@: nullary FxUncurry\uncurry(FxAdapterFinal\value; FxAdapte…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 11136 | `@: stopAtCallable FxUncurry\uncurry(FxAdapterCallableResult…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/PUBLICATION_CONTRACT.md | 207 | `/ `hasResult` / Source value/void contract; no Array<void> …` | Г |  | void в значении C (функция или тип) |
| S:patterns/LMX_Fn_Receivers/PUBLICATION_CONTRACT.md | 319 | `for one input and a non-void result before publishing the p…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/PUBLICATION_CONTRACT.md | 427 | `- all input roles, full result/void and field-stream/contro…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/README.md | 34 | `Каждая Structure уже является `[]@`. Универсальный @ приним…` | В |  | словесное описание без записи |
| S:patterns/LMX_Fn_Receivers/REGEX_IMPLEMENTATION.md | 53 | `Typed requirements use the prefix type heads. For example, …` | Б | да | pointer record |
| S:patterns/LMX_Fn_Receivers/SEQUENCES_IMPLEMENTATION.md | 155 | `Preserve reference targets, uninit state where representabl…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/SEQUENCES_IMPLEMENTATION.md | 186 | `T, without treating the storage as `void**`. Descriptor ide…` | Г |  | void в значении C (функция или тип) |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 51 | `@: info FxKernel\signature(subject := made)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 76 | `@: made FxToTypes\`->`(inputs := tokens; result := FxFnUnin…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 77 | `@: info FxKernel\signature(subject := made)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 97 | `# 3. Полное описание void берётся из согласованного результ…` | А | да | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 98 | `# Мы не выдумываем недокументированный литерал void, void: …` | А | да | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 105 | `@: original FxKernel\signature(subject := FxFnProcedureTarg…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 108 | `@: made FxToTypes\`->`(inputs := tokens; result := original…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 109 | `@: info FxKernel\signature(subject := made)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 150 | `@: s FxAssignmentSource` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx | 181 | `# - для void отдельно отличать отсутствие результата от пус…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 18 | `@: originalInfo FxKernel\signature(subject := FxMixedTarget…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 19 | `@: tokenContract FxToTypes\`->`(inputs := originalInfo\inpu…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 24 | `@: generated FxPartial\partial(FxMixedTarget\evaluate; pref…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 28 | `@: legacyInfo FxKernel\signature(subject := FxLegacyMixedCo…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 29 | `@: tokenInfo FxKernel\signature(subject := tokenContract)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 34 | `# void остаётся отсутствием return, не @0, int0 или пустой …` | А | да | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 35 | `@: procedureInfo FxKernel\signature(subject := FxProcedureT…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 36 | `@: procedureType FxToTypes\`->`(inputs := procedureInfo\inp…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 38 | `@: generatedProcedure FxPartial\partial(FxProcedureTarget\r…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 44 | `# Нулевая арность не подменяется одним фиктивным void-парам…` | А | да | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 45 | `@: nullaryInfo FxKernel\signature(subject := FxNullaryTarge…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 46 | `@: nullaryType FxToTypes\`->`(inputs := empty; result := nu…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx | 48 | `@: generatedNullary FxPartial\partial(FxNullaryTarget\value…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 81 | `@: mixed FxLambda\lambda(operation := FxMixedTarget\evaluat…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 94 | `@: bound FxPartial\partial(FxMixedTarget\evaluate; prefix)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 96 | `@: flipped FxFlip\flip(operation := FxMixedTarget\evaluate)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 98 | `@: mixedInfo FxKernel\signature(subject := FxMixedTarget\ev…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 99 | `@: mixedContract FxSignatures\make(mixedInfo\inputTypes; mi…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 100 | `@: flattened FxUncurry\uncurry(mixed; mixedContract; FxStag…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 103 | `@: same FxPartial\partial(FxMixedTarget\evaluate; empty)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 110 | `@: thunk FxPartial\partial(FxMixedTarget\evaluate; all)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 114 | `@: noArgs FxLambda\lambda(operation := FxNullaryTarget\valu…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 116 | `@: pair FxLambda\lambda(operation := FxPairTarget\create)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 124 | `@: procedure FxLambda\lambda(operation := FxProcedureTarget…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/generic_callable_examples.lmx | 129 | `@: returnsCallable FxLambda\lambda(operation := FxCallableR…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 87 | `@: mapped FxMap\map(input; FxSeqProbeScale\run)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 90 | `@: filtered FxFilter\filter(input; FxSeqProbeOdd\run)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 93 | `@: total FxFold\fold(input; (10 FxRecordOperands\record); F…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 95 | `@: states FxScan\scan(input; (10 FxRecordOperands\record); …` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 97 | `@: positions FxSeqRange\range(1; 7; 2)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 107 | `@: denseConcat FxSeqConcat\concat(parts := (input; ([]int: …` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 110 | `@: mixedConcat FxSeqConcat\concat(parts := (input; (4; 5)))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 113 | `@: listed FxSeqList\list(input)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 116 | `@: flattened FxSeqBind\bind((1; 2); FxSeqProbeDuplicate\run)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 118 | `@: zipped FxZip\zip(first := (1; 2; 3); second := (10; 20))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 122 | `@: traversed FxTraverse\traverse((1; 2); FxSeqProbeSome\run)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 125 | `@: groups FxGroupBy\groupBy((1; 2; 3; 4); FxSeqProbeKey\run…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 129 | `@: columns FxTranspose\transpose(rows := (([]int: [1 2]); (…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 154 | `@: found FxSeqIndex\index(input; FxSeqProbeOdd\run)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 164 | `@: missing FxSeqIndex\index(empty; FxSeqProbeOdd\run)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 167 | `@: zeroIndex FxSeqIndex\index((1); FxSeqProbeOdd\run)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 176 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 177 | `@: replaced FxSeqReplaceRange\replaceRange(values; 1; 3; (9…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 182 | `@: appended FxSeqAppend\append(values; values)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 195 | `@: selected FxSeqSelect\select(source; (1; 0; 1))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 202 | `@: copied FxSeqProject\project(source; (0; 1))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 212 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 213 | `@: removed FxSeqSplice\splice(values; 1; 3; (9; 8; 7))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 226 | `@: oldMiddle FxSeqSplice\splice(overlap; 1; 3; overlap)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 230 | `@: textAlias text` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 250 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 251 | `@: removed FxSeqSplice\splice(values; 1; 2; (third; first))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 264 | `@: oldMiddle FxSeqSplice\splice(overlap; 1; 2; overlap)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 298 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 299 | `@: emptyCut FxSeqSplice\splice(values; 1; 1; (7))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 307 | `@: entire FxSeqSplice\splice(values; 0; length(values); ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 310 | `@: emptyAgain FxSeqSplice\splice(values; 0; 0; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 321 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/examples/sequence_examples.lmx | 340 | `@: alias values` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 31 | `@: picked RxSelect\select(RxStructureSample; (2;0;2))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 35 | `@: kept RxOmit\omit(RxStructureSample; (1;1))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 39 | `@: swapped RxReorder\reorder(RxStructureSample; (2;1;0))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 40 | `@: change RxDiff\diff(RxStructureSample; swapped)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 41 | `@: replay RxPatch\patch(RxStructureSample; change)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 47 | `@: toEmpty RxDiff\diff(RxStructureSample; empty)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 48 | `@: cleared RxPatch\patch(RxStructureSample; toEmpty)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 50 | `@: fromEmpty RxDiff\diff(empty; RxStructureSample)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 51 | `@: restored RxPatch\patch(empty; fromEmpty)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 54 | `@: copied RxProject\project(RxStructureSample; (2;0;2))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 58 | `@: filled RxDefaults\defaults((int: x 0); (int: x 7; int: y…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 60 | `@: extended RxDerive\derive((int: x 1); (int: y 2))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 62 | `@: add5 RxBindFields\bindFields(RxAdditionSample\add; (int:…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 40 | `@: textSizes FxMap\map(items := ("a"; "abcd"); transform :=…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 42 | `@: doubles FxMap\map(items := (1.5; 2.5); transform := FxDo…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 44 | `@: maybe FxSome\some(value := ("abc" FxRecordOperands\recor…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 45 | `@: bound FxBind\bind(maybe; FxStringMaybe\accept)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 48 | `@: absent FxBind\bind(FxNone\none(); FxStringMaybe\accept)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 50 | `@: terminal FxDone\done(value := ("answer" FxRecordOperands…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 51 | `@: terminalRecord FxTrampoline\trampoline(current := termin…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 54 | `@: lazyValue FxLazy\lazy(operation := FxNullaryTarget\value)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/examples/value_generic_examples.lmx | 60 | `@: selected RxSelect\select(mixed; (2; 0))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 39 | `@: info FxKernel\signature(contract)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 62 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 105 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 115 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 177 | `@: out FxPlaceEntry\make(position; frame; sourcePosition)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 199 | `@: slot FxKernel\frameSlot(frame; index; demand := 1)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 214 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 229 | `@: prepared FxKernel\prepare(operation; entries)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 240 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 241 | `@: outcome FxInvokeEntries\attempt(operation; entries; info…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 266 | `@: value FxFrameRead\read(frame; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 294 | `@: slot FxKernel\frameSlot(frame; i; demand := 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 24 | `@: writer FxSeqStore\write` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 34 | `@: value FxApply\apply(cell; FxTwo\make(context; (i record)…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 61 | `@: out FxArrayResultTree\make(context; context\layout)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 70 | `@: reader FxSeqRead\read` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 75 | `@: values FxSeqAllocate\make([]@; length(context\inputs))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 130 | `@: inputs FxArrayInputsAt\at(context; index; reader := cont…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 141 | `@: frame FxApply\apply(operation := context\frame; args := …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 170 | `@: state FxApply\apply(operation := context\start; args := …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 174 | `@: stopped FxApply\apply(context\stop; FxOne\make(state))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 178 | `@: term FxApply\apply(operation := context\term; args := (c…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 249 | `@: start FxArrayInitialStart\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 255 | `@: start FxArrayFirstStart\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 257 | `@: reduce min` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 261 | `@: start FxArrayInitialStart\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 267 | `@: start FxArrayInitialStart\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 280 | `@: out FxSeqAllocate\make([]@; length(source))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 283 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 301 | `@: captured FxArraySnapshot\capture(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 302 | `@: accepted FxSeqAllocate\make([]@; context\count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 305 | `@: value FxApply\apply(operation := context\readRhs; args :…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 359 | `@: base matrix` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 361 | `@: unit FxApply\apply(operation := context\identity; args :…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 3 | `# or the ordinary Structure/[]@. FxSeqRead uses the actual …` | Г |  | void в значении C (функция или тип) |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 18 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 21 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 33 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 35 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 39 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 40 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 60 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 63 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 84 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 107 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 110 | `@: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 111 | `@: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 126 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 127 | `@: info FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 130 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 134 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 149 | `@: result FxSeqAllocate\make([]@; count)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 152 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 153 | `@: record FxApply\apply(next; FxOne\make(item))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 171 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 174 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 179 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 184 | `@: resultInfo FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 189 | `@: column FxSeqAllocate\make([]@; height)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 192 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 213 | `@: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 216 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/collections.lmx | 217 | `@: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/containers.lmx | 34 | `@: record FxApply\apply(next; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/containers.lmx | 74 | `@: record FxApply\apply(next; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/containers.lmx | 100 | `@: result FxSeqBind\bind(items := input; next := next)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/containers.lmx | 129 | `@: shape FxKernel\signature(subject := thunk)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/containers.lmx | 143 | `@: record FxApply\apply(current\next; empty)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 28 | `@: step FxKernel\attemptAccepted(iteration)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 33 | `@: result FxKernel\attemptAccepted(body)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 16 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 17 | `@: accepted FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 62 | `@: flag FxApplyPlaces\apply(predicate; frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 81 | `@: values FxSeqRecords\make(source := predicates)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 82 | `@: selected contract` | Б | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 83 | `@: integerType FxKernel\normalizeType(FxAllOfTypeToken\inte…` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 89 | `@: info FxKernel\signature(first)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 94 | `@: shape FxKernel\signature(selected)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 103 | `@: info FxKernel\signature(operation)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 251 | `@: accepted FxApply\apply(job\retryOn; FxOne\make(FxRecords…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 316 | `# delay(ms)->int is the addressed timer worker acknowledgem…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 317 | `# complete(result)->void is an addressed completion consume…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 25 | `@: a FxProjectValue\get(first; projection)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 26 | `@: b FxProjectValue\get(second; projection)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 37 | `@: current value` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 41 | `@: shape FxKernel\signature(stage)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 59 | `@: slot FxKernel\frameSlot(frame; 0; 1)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 69 | `@: resultType FxKernel\normalizeType(inputType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 74 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 80 | `@: input FxKernel\normalizeType(inputType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 81 | `@: contract FxSignatures\make(FxOne\make(input); resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 100 | `@: result FxApply\apply(operation; arguments)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 103 | `@: retryArgs FxTwo\make(result; (attempt FxRecordOperands\r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 144 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 147 | `@: selected FxKernel\signature(retryOn)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 150 | `@: failures FxFailures\union(shape\throws; selected\throws)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 152 | `@: delayShape FxKernel\signature(delay)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 156 | `@: contract FxSignatures\make((); shape\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 18 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 20 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 23 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 43 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 44 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 45 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 59 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 80 | `@: info FxSeqInfo\get(items)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 82 | `@: result FxSeqAllocate\make(info\arrayType; count)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 86 | `@: item FxSeqRead\read(items; i)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 90 | `@: previous FxSeqRead\read(result; j)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 60 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 61 | `@: flag FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 89 | `@: yes FxSeqEmpty\make(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 90 | `@: no FxSeqEmpty\make(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 93 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 94 | `@: flag FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 95 | `@: selected no` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 110 | `@: out FxSeqAllocate\make([]@; length(items))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 137 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 146 | `@: part FxSeqSlice\slice(items; at; at + count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 175 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 177 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 183 | `@: ready FxSeqAdmit\admit(out; separator)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 217 | `@: first FxSeqAllocate\make([]@; length(pairs))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 218 | `@: second FxSeqAllocate\make([]@; length(pairs))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 255 | `@: out FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 258 | `@: packed FxApply\apply(transform; FxOne\make(FxSeqRead\rea…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 301 | `@: out FxSeqAllocate\make([]@; count)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 302 | `@: accumulator seed` | А | да | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 308 | `@: packed FxApply\apply(step; FxTwo\make(accumulator; FxSeq…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 339 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 345 | `@: key FxProjectValue\get(FxSeqRead\read(items; i); keyOf)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 372 | `@: out FxSeqAllocate\make([]@; size)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 389 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 404 | `@: out FxSeqAllocate\make([]@; length(rows))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 407 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 425 | `@: out FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 428 | `@: a fill` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 429 | `@: b fill` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 450 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 452 | `@: outcome FxTry\attempt(next; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 482 | `@: out FxSeqSlice\slice(items; 0; length(items))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 496 | `@: values FxUnique\unique(items; same)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 497 | `@: out FxSeqEmpty\make(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 500 | `@: value FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 533 | `@: missing FxStdSets\difference(first; second; same)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 37 | `@: candidate FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 80 | `@: pairs FxZip\zip(keys; values)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 142 | `@: key FxSeqRead\read(properties; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 231 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 233 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 236 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 254 | `# FxWrap projects the resulting actual R/void; internal @ i…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 269 | `@: slot FxKernel\frameSlot(frame; 0; demand := 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 272 | `@: right FxFrameRead\read(frame; 2)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 273 | `@: args RxLogicalArguments\collect(left := left; right := \…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 274 | `@: depthSlot FxKernel\frameSlot(frame; 1; demand := 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 278 | `@: context FxKernel\operandDepthContext(frame; args)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 288 | `@: source FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 294 | `@: noResult FxKernel\normalizeType(void)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 295 | `@: inputs FxKernel\signatureData(inputTypes; noResult; ("le…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 296 | `@: output FxKernel\signatureData((); source\resultType; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 34 | `@: value FxSeqRead\read(items; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 38 | `@: candidate FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 39 | `@: selected FxNumericPair\choose(value; candidate; greatest)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 51 | `@: result FxNumericExtreme\find(items; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 59 | `@: result FxNumericExtreme\find(items; 1)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 67 | `@: result FxNumericExtreme\find(items; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 75 | `@: result FxNumericExtreme\find(items; 1)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 16 | `@: value FxApply\apply(transform; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 28 | `@: accepted FxApply\apply(accepts; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 67 | `@: record FxApply\apply(fallback; ())` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 81 | `@: mapped FxMapOption\mapOption(input; whenPresent)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 103 | `@: value FxApply\apply(transform; FxOne\make(input\value))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 115 | `@: reason FxApply\apply(transform; FxOne\make(input\reason))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 129 | `@: record FxApply\apply(fallback; FxOne\make(input\reason))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 153 | `# original failure name, payload and void/result distinctio…` | А | нет | словесная форма рядом с записью |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 162 | `@: outcome FxTry\attempt(operation; args)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 165 | `@: reason FxRecords\reference(outcome)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 196 | `@: labels RxNames\names(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 73 | `@: record FxApply\apply(order; FxTwo\make(first; second))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 100 | `@: a FxSeqInfo\get(first)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 101 | `@: b FxSeqInfo\get(second)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 102 | `@: selected order` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 198 | `@: padding FxStdCycle\cycle(fill; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 199 | `@: tail FxSeqSlice\slice(fill; 0; rest)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 200 | `@: extra FxSeqConcat\concat((padding; tail))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 238 | `@: out FxSeqSlice\slice(text; 0; length(text))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 307 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 4 | `# complete requirements, including uninitialised records an…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 16 | `@: resultType FxKernel\normalizeType(token := left)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 48 | `[]@: inputs FxSeqSlice\slice(tokens; 0; last)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 15 | `@: middle FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 24 | `@: a FxKernel\signature(subject := outer)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 25 | `@: b FxKernel\signature(subject := inner)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 28 | `@: contract FxSignatures\make(b\inputTypes; a\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 32 | `@: failures FxFailures\union(a\throws; b\throws)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 40 | `@: requirement FxKernel\normalizeType(token := typeToken)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 41 | `@: contract FxSignatures\make(FxOne\make(requirement); requ…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 64 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 65 | `@: reordered RxReorder\reorder(info\inputTypes; permutation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 69 | `@: contract FxSignatures\make(reordered; info\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 71 | `@: policy FxSourcePolicy\make(operation; state\permutation;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 89 | `@: key FxFrameSnapshot\snapshot(frame)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 96 | `@: value FxFrameApply\apply(frame)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 118 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 123 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 126 | `@: equality FxKernel\signature(subject := sameKey)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 149 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 152 | `@: inputs FxSlice\slice(info\inputTypes; 1; length(info\inp…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 153 | `@: contract FxSignatures\make(inputs; info\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 156 | `@: values FxOne\make(FxTypeTokens\reference[0])` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 157 | `@: policy FxSourcePolicy\make(operation; FxIndices\make(1; …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 158 | `@: result FxWrap\make(contract; FxFixEngine\run; state; inf…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 174 | `@: mappedRecord FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 176 | `@: result FxApply\apply(state\operation; mapped)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 177 | `@: info FxKernel\signature(subject := state\operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 194 | `@: a FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 195 | `@: b FxKernel\signature(subject := before)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 196 | `@: c FxKernel\signature(subject := after)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 197 | `@: failures FxFailures\union(a\throws; FxFailures\union(b\t…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 213 | `@: record FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 225 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 226 | `@: booleanType FxKernel\normalizeType(token := FxBooleanTok…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 227 | `@: contract FxSignatures\make(info\inputTypes; booleanType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 244 | `@: flagRecord FxApplyPlaces\apply(state\pre; frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 249 | `@: value FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 251 | `@: info FxKernel\signature(subject := state\operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 252 | `@: postArgs FxFrameEntries\make(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 255 | `@: flagRecord FxApplyEntries\apply(state\post; postArgs)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 269 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 270 | `@: failures FxAppend\append(info\throws; ("FxPredicate"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 272 | `@: preInfo FxKernel\signature(subject := pre)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 275 | `@: postInfo FxKernel\signature(subject := post)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 281 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 306 | `@: flagRecord FxApplyPlaces\apply(test; frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 333 | `@: a FxKernel\signature(subject := candidate)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 334 | `@: b FxKernel\signature(subject := test)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 21 | `# в том числе для void. hasResult не заменяет и не кодирует…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 94 | `@: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 174 | `@: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 175 | `@: data FxKernel\signatureData(inputs := inputs; result := …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 188 | `@: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 190 | `@: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 210 | `@: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 211 | `@: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 212 | `@: inputs FxKernel\signatureData(` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 219 | `@: resultType FxKernel\normalizeType(FxTypeTokens\reference…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 220 | `@: failures FxCaptureFailures\names()` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 224 | `@: shape FxKernel\signature(constructor)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 228 | `@: outputs FxKernel\signatureData((); resultType; ())` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 242 | `@: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 270 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 275 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 276 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 277 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 278 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 297 | `@: value FxFrameRead\read(frame; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 298 | `@: captured FxCaptureOne\capture(state\info\inputTypes[k]; …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 299 | `@: next FxAppend\append(state\prefix; FxOne\make(captured))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 317 | `@: ownInputs FxSlice\slice(inputs; k; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 319 | `@: engine FxForwardEngine\run` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 325 | `@: contract FxSignatures\make(ownInputs; ownResult)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 331 | `@: policy FxSourcePolicy\make(operation; FxIndices\make(k; …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 343 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 351 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 355 | `@: positions FxIndices\make(0; n)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 380 | `@: stageInfo FxKernel\signature(current)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 392 | `@: supplied FxKernel\frameSlot(frame; i; demand := 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 396 | `@: outcome FxInvokeEntries\attempt(current; entries; state\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 417 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 424 | `@: flatContract FxSignatures\make(info\inputTypes; info\res…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 57 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 68 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 89 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 93 | `[]char: text "@: fx_frame FxKernel\\currentCall(node)\n@: f…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 99 | `@: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 100 | `@: escapingEngine FxFailureFilter\without(engineInfo\throws…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 101 | `@: allFailures FxFailures\union(failures; FxStageFailures\n…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 117 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 188 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 193 | `@: integerType FxKernel\normalizeType(` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 1 | `# ОБЩИЕ ОБЁРТКИ. ЦЕЛЕВОЙ R, ВКЛЮЧАЯ void, НЕ ЗАМЕНЯЕТСЯ НА …` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 27 | `@: result FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 41 | `@: info FxKernel\signature(subject := operation)` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 42 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 45 | `@: failures FxFailures\union(info\throws; ("FxLazyCycle"))` | Б | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 54 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 75 | `@: captured FxArguments\capture(operation; args)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 91 | `@: current initial` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 94 | `@: flagRecord FxApply\apply(finished; FxOne\make(current))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 111 | `@: captured FxArguments\capture(operation; args)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 122 | `# action(Resource,T0,...,Tn) -> R, including void; argument…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 160 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 164 | `@: actuals FxTwo\make(failureRecord; outcome\payload)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 179 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 180 | `@: handlerInfo FxKernel\signature(subject := handler)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 181 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 224 | `@: value FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 225 | `@: info FxKernel\signature(subject := state\operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 238 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 239 | `@: sinkInfo FxKernel\signature(subject := sink)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 240 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 241 | `@: failures FxFailures\union(info\throws; sinkInfo\throws)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/kernel_contracts.lmx | 69 | `# Outcome is {ok,value,failure,payload}; value is the recor…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 14 | `@: item FxSeqRead\read(items; middle)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 15 | `@: flag FxApply\apply(less; FxTwo\make(item; needle))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 66 | `const: @: bind FxAsOperand\asOperand(FxListBind\bind; sys\p…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 6 | `@: types RxTypes\types` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 7 | `@: names RxNames\names` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 8 | `@: signature RxSignature\signature` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 10 | `@: curry FxLambda\lambda` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 11 | `@: apply FxApply\apply` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 12 | `@: partial FxPartial\partial` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 13 | `@: uncurry FxUncurry\uncurry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 14 | `@: flip FxFlip\flip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 15 | `@: compose FxCompose\compose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 16 | `@: identity FxIdentity\identity` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 17 | `@: map FxMap\map` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 18 | `@: filter FxFilter\filter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 19 | `@: foldl FxFold\fold` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 20 | `@: zip FxZip\zip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 21 | `@: zipWith FxZipWith\zipWith` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 22 | `@: scanl FxScan\scan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 23 | `@: bind FxBind\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 24 | `@: traverse FxTraverse\traverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 25 | `@: memoize FxMemo\memo` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 26 | `@: fix FxFix\fix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 27 | `@: select RxSelect\select` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 28 | `@: omit RxOmit\omit` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 29 | `@: rename RxRename\rename` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 30 | `@: reorder RxReorder\reorder` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 31 | `@: project RxProject\project` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 32 | `@: defaults RxDefaults\defaults` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 33 | `@: diff RxDiff\diff` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 34 | `@: patch RxPatch\patch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 35 | `@: bindFields RxBindFields\bindFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 36 | `@: derive RxDerive\derive` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 37 | `@: transpose FxTranspose\transpose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 38 | `@: groupBy FxGroupBy\groupBy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 39 | `@: lazy FxLazy\lazy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 40 | `@: force FxForce\force` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 41 | `@: once FxOnce\once` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 42 | `@: repeat FxRepeat\repeat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 43 | `@: runUntil FxUntil\runUntil` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 44 | `@: retryCall FxRetry\retryCall` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 45 | `@: bracket FxAround\around` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 46 | `@: recover FxRecover\recover` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 47 | `@: adapter FxAdapter\adapter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 48 | `@: permute FxPermute\permute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 49 | `@: overload FxOverload\overload` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 50 | `@: predicate FxPredicate\predicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 51 | `@: guard FxGuard\guard` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 52 | `@: trace FxTrace\trace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 53 | `@: contract FxContract\contract` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 54 | `@: composeData RxComposeData\composeData` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 55 | `@: record FxRecordOperands\record` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 56 | `@: some FxSome\some` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 57 | `@: none FxNone\none` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 58 | `@: ok FxOk\ok` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 59 | `@: err FxErr\err` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 60 | `@: list FxList\list` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 61 | `@: done FxDone\done` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 62 | `@: more FxMore\more` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 63 | `@: trampoline FxTrampoline\trampoline` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 64 | `@: range FxSeqRange\range` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 65 | `@: slice FxSeqSlice\slice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 66 | `@: reverse FxSeqReverse\reverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 67 | `@: concat FxSeqConcat\concat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 68 | `@: compress FxSeqCompress\compress` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 69 | `@: any FxSeqAny\any` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 70 | `@: all FxSeqAll\all` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 71 | `@: index FxSeqIndex\index` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 72 | `@: count FxSeqCount\count` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 73 | `@: replaceRange FxSeqReplaceRange\replaceRange` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 74 | `@: splice FxSeqSplice\splice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 75 | `@: append FxSeqAppend\append` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 76 | `@: insert FxSeqInsert\insert` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 77 | `@: deleteAt FxSeqDeleteAt\deleteAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 78 | `@: literal RxLiteral\literal` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 79 | `@: oneOf RxMembers\oneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 80 | `@: noneOf RxMembers\noneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 81 | `@: within RxWithin\within` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 82 | `@: satisfy RxSatisfy\satisfy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 83 | `@: boundaryOf RxBoundaryOf\boundaryOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 84 | `@: sameAs RxSameAs\sameAs` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 85 | `@: then RxSequence\then` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 86 | `@: choice RxChoice\choice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 87 | `@: repeated RxRepeated\repeated` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 88 | `@: atomic RxAtomic\atomic` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 89 | `@: capture RxCapture\capture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 90 | `@: ahead RxAhead\ahead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 91 | `@: notAhead RxNotAhead\notAhead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 92 | `@: behind RxBehind\behind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 93 | `@: notBehind RxNotBehind\notBehind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 94 | `@: utf8Text RxUtf8Text\utf8Text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 95 | `@: byteText RxByteText\byteText` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 96 | `@: matchAt RxMatchAt\matchAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 97 | `@: wholeMatch RxWholeMatch\wholeMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 98 | `@: find RxFind\find` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 99 | `@: eachMatch RxEachMatch\eachMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 100 | `@: contains RxContains\contains` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 101 | `@: hasPrefix RxHasPrefix\hasPrefix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 102 | `@: hasSuffix RxHasSuffix\hasSuffix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 103 | `@: matches RxMatches\matches` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 104 | `@: matchedSpan RxMatchedSpan\matchedSpan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 105 | `@: matchedValue RxMatchedValue\matchedValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 106 | `@: captureSpans RxCaptureSpans\captureSpans` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 107 | `@: lastCapture RxLastCapture\lastCapture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 108 | `@: captureValue RxCaptureValue\captureValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 109 | `@: captureValues RxCaptureValues\captureValues` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 110 | `@: replaceFirst RxReplaceFirst\replaceFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 111 | `@: replace RxReplace\replace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 112 | `@: split RxSplit\split` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 113 | `@: times RxRepeatOperands\times` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 114 | `@: atLeast RxRepeatOperands\atLeast` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 115 | `@: atMost RxRepeatOperands\atMost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 116 | `@: optional RxRepeatOperands\optional` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 117 | `@: findFirst FxFindFirst\findFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 118 | `@: allOf FxAllOf\allOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 119 | `@: equalFields FxEqualFields\equalFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 120 | `@: retryPost FxRetryPost\retryPost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 121 | `@: between FxBetween\between` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 122 | `@: iterateUntilStop FxIterateUntilStop\iterateUntilStop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 123 | `@: sort FxSort\sort` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 124 | `@: unique FxUnique\unique` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 125 | `@: take FxStdCut\take` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 126 | `@: drop FxStdCut\drop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 127 | `@: splitAt FxStdCut\splitAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 128 | `@: takeWhile FxStdPrefix\takeWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 129 | `@: dropWhile FxStdPrefix\dropWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 130 | `@: span FxStdPrefix\span` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 131 | `@: partition FxStdPartition\partition` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 132 | `@: enumerate FxStdEnumerate\enumerate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 133 | `@: windows FxStdWindows\windows` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 134 | `@: chunks FxStdChunks\chunks` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 135 | `@: intersperse FxStdIntersperse\intersperse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 136 | `@: join FxStdJoin\join` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 137 | `@: unzip FxStdUnzip\unzip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 138 | `@: foldr FxStdRightFold\foldr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 139 | `@: scanr FxStdRightFold\scanr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 140 | `@: filterMap FxStdMaybeMap\filterMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 141 | `@: mapWhile FxStdMaybeMap\mapWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 142 | `@: findMap FxStdMaybeMap\findMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 143 | `@: mapAccumL FxStdMapAccum\mapAccumL` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 144 | `@: mapAccumR FxStdMapAccum\mapAccumR` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 145 | `@: groupAdjacent FxStdGroupAdjacent\groupAdjacent` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 146 | `@: replicate FxStdReplicate\replicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 147 | `@: cycle FxStdCycle\cycle` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 148 | `@: starmap FxStdStarMap\starmap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 149 | `@: zipLongest FxStdZipLongest\zipLongest` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 150 | `@: collect FxStdCollect\collect` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 151 | `@: includes FxStdMembership\includes` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 152 | `@: adjoin FxStdAdjoin\adjoin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 153 | `@: union FxStdSets\union` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 154 | `@: intersection FxStdSets\intersection` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 155 | `@: difference FxStdSets\difference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 156 | `@: symmetricDifference FxStdSets\symmetricDifference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 157 | `@: isSubset FxStdSubset\isSubset` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 158 | `@: mapOption FxMapOption\mapOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 159 | `@: filterOption FxFilterOption\filterOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 160 | `@: orElse FxOrElse\orElse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 161 | `@: orElseGet FxOrElseGet\orElseGet` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 162 | `@: orElseOption FxOrElseOption\orElseOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 163 | `@: foldOption FxFoldOption\foldOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 164 | `@: flattenOption FxFlattenOption\flattenOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 165 | `@: mapResult FxMapResult\mapResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 166 | `@: mapErr FxMapErr\mapErr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 167 | `@: orElseResult FxOrElseResult\orElseResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 168 | `@: foldResult FxFoldResult\foldResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 169 | `@: attempt FxAttemptResult\attempt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 170 | `@: tap FxTap\tap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 171 | `@: findField FxFindField\findField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 172 | `@: hasField FxHasField\hasField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 173 | `@: getField FxGetField\getField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 174 | `@: assoc FxAssoc\assoc` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 175 | `@: pairlis FxPairlis\pairlis` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 176 | `@: getProperty FxGetProperty\getProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 177 | `@: setProperty FxSetProperty\setProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 178 | `@: removeProperty FxRemoveProperty\removeProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 179 | `@: getProperties FxGetProperties\getProperties` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 180 | `@: asOperand FxAsOperand\asOperand` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 181 | `@: mismatch FxMismatch\mismatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 182 | `@: searchSequence FxSearchSequence\searchSequence` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 183 | `@: substitute FxSubstitute\substitute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 184 | `@: indexOf FxIndexOf\indexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 185 | `@: lastIndexOf FxLastIndexOf\lastIndexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 186 | `@: compare FxCompare\compare` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 187 | `@: trim FxTrim\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 188 | `@: trimStart FxTrimStart\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 189 | `@: trimEnd FxTrimEnd\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 190 | `@: padLeft FxPadLeft\pad` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 191 | `@: padRight FxPadRight\pad` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 192 | `@: translate FxTranslate\translate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 193 | `@: format FxFormat\format` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 194 | `@: parse FxParse\parse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 195 | `@: removePrefix FxRemovePrefix\remove` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 196 | `@: removeSuffix FxRemoveSuffix\remove` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 197 | `@: sum FxSum\sum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 198 | `@: product FxProduct\product` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 199 | `@: minimum FxMinimum\minimum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 200 | `@: maximum FxMaximum\maximum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 201 | `@: argMin FxArgMin\argMin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 202 | `@: argMax FxArgMax\argMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 203 | `@: extrema FxExtrema\extrema` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 204 | `@: min FxMin\min` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 205 | `@: max FxMax\max` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 206 | `@: minMax FxMinMax\minMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 207 | `@: clamp FxClamp\clamp` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 208 | `@: sign FxSign\sign` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 209 | `@: gcd FxGcd\gcd` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 210 | `@: lcm FxLcm\lcm` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 211 | `@: divMod FxDivMod\divMod` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 212 | `@: type FxValueType\type` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 213 | `@: arrayView RxArrayView\arrayView` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 214 | `@: element RxElement\element` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 215 | `@: equals FxEquals\equals` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 216 | `@: pipe FxPipe\pipe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 217 | `@: retry FxRetryValue\retry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 218 | `@: fill FxArrayFill\fill` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 219 | `@: lowerBound FxLowerBound\lowerBound` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public.lmx | 220 | `@: last FxSeqLast\last` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 8 | `@: call RxTypes\types` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 9 | `@: operand StandardOperands\types` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 13 | `@: call RxNames\names` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 14 | `@: operand StandardOperands\names` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 18 | `@: call RxSignature\signature` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 19 | `@: operand StandardOperands\signature` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 23 | `@: call FxToTokens\`->`` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 24 | `@: operand FxToOperand\`->`` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 28 | `@: call FxLambda\lambda` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 29 | `@: operand StandardOperands\curry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 33 | `@: call FxApply\apply` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 34 | `@: operand StandardOperands\apply` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 38 | `@: call FxPartial\partial` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 39 | `@: operand StandardOperands\partial` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 43 | `@: call FxUncurry\uncurry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 44 | `@: operand FxUncurry\uncurry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 48 | `@: call FxFlip\flip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 49 | `@: operand StandardOperands\flip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 53 | `@: call FxCompose\compose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 54 | `@: operand StandardOperands\compose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 58 | `@: call FxIdentity\identity` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 59 | `@: operand FxIdentity\identity` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 63 | `@: call FxMap\map` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 64 | `@: operand StandardOperands\map` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 68 | `@: call FxFilter\filter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 69 | `@: operand StandardOperands\filter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 73 | `@: call FxFold\fold` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 74 | `@: operand StandardOperands\foldl` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 78 | `@: call FxZip\zip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 79 | `@: operand StandardOperands\zip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 83 | `@: call FxZipWith\zipWith` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 84 | `@: operand StandardOperands\zipWith` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 88 | `@: call FxScan\scan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 89 | `@: operand StandardOperands\scanl` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 93 | `@: call FxBind\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 94 | `@: operand FxMaybeBindOperand\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 96 | `@: call FxBindResult\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 97 | `@: operand FxResultBindOperand\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 99 | `@: call FxListBind\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 100 | `@: operand ArrayBinding\bind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 104 | `@: call FxTraverse\traverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 105 | `@: operand StandardOperands\traverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 109 | `@: call FxMemo\memo` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 110 | `@: operand StandardOperands\memoize` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 114 | `@: call FxFix\fix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 115 | `@: operand StandardOperands\fix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 119 | `@: call RxSelect\select` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 120 | `@: operand StandardOperands\select` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 124 | `@: call RxOmit\omit` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 125 | `@: operand StandardOperands\omit` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 129 | `@: call RxRename\rename` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 130 | `@: operand StandardOperands\rename` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 134 | `@: call RxReorder\reorder` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 135 | `@: operand StandardOperands\reorder` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 139 | `@: call RxProject\project` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 140 | `@: operand StandardOperands\project` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 144 | `@: call RxDefaults\defaults` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 145 | `@: operand StandardOperands\defaults` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 149 | `@: call RxDiff\diff` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 150 | `@: operand StandardOperands\diff` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 154 | `@: call RxPatch\patch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 155 | `@: operand StandardOperands\patch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 159 | `@: call RxBindFields\bindFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 160 | `@: operand StandardOperands\bindFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 164 | `@: call RxDerive\derive` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 165 | `@: operand StandardOperands\derive` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 169 | `@: call FxTranspose\transpose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 170 | `@: operand StandardOperands\transpose` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 174 | `@: call FxGroupBy\groupBy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 175 | `@: operand StandardOperands\groupBy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 179 | `@: call FxLazy\lazy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 180 | `@: operand StandardOperands\lazy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 184 | `@: call FxForce\force` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 185 | `@: operand StandardOperands\force` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 189 | `@: call FxOnce\once` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 190 | `@: operand StandardOperands\once` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 194 | `@: call FxRepeat\repeat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 195 | `@: operand StandardOperands\repeat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 199 | `@: call FxUntil\runUntil` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 200 | `@: operand StandardOperands\runUntil` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 204 | `@: call FxRetry\retryCall` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 205 | `@: operand StandardOperands\retryCall` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 209 | `@: call FxAround\around` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 210 | `@: operand StandardOperands\bracket` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 214 | `@: call FxRecover\recover` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 215 | `@: operand StandardOperands\recover` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 219 | `@: call FxAdapter\adapter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 220 | `@: operand StandardOperands\adapter` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 224 | `@: call FxPermute\permute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 225 | `@: operand StandardOperands\permute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 229 | `@: call FxOverload\overload` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 230 | `@: operand StandardOperands\overload` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 234 | `@: call FxPredicate\predicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 235 | `@: operand StandardOperands\predicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 239 | `@: call FxGuard\guard` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 240 | `@: operand StandardOperands\guard` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 244 | `@: call FxTrace\trace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 245 | `@: operand StandardOperands\trace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 249 | `@: call FxContract\contract` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 250 | `@: operand StandardOperands\contract` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 254 | `@: call RxComposeData\composeData` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 255 | `@: operand StandardOperands\composeData` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 259 | `@: call FxRecordOperands\record` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 260 | `@: operand FxRecordOperands\record` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 264 | `@: call FxSome\some` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 265 | `@: operand StandardOperands\some` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 269 | `@: call FxNone\none` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 270 | `@: operand StandardOperands\none` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 274 | `@: call FxOk\ok` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 275 | `@: operand StandardOperands\ok` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 279 | `@: call FxErr\err` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 280 | `@: operand StandardOperands\err` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 284 | `@: call FxList\list` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 285 | `@: operand StandardOperands\list` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 289 | `@: call FxDone\done` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 290 | `@: operand StandardOperands\done` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 294 | `@: call FxMore\more` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 295 | `@: operand StandardOperands\more` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 299 | `@: call FxTrampoline\trampoline` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 300 | `@: operand StandardOperands\trampoline` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 304 | `@: call FxSeqRange\range` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 305 | `@: operand StandardOperands\range_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 307 | `@: call FxProfileRange\range` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 308 | `@: operand StandardOperands\range_profile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 312 | `@: call FxSeqSlice\slice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 313 | `@: operand StandardOperands\slice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 317 | `@: call FxSeqReverse\reverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 318 | `@: operand StandardOperands\reverse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 322 | `@: call FxSeqConcat\concat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 323 | `@: operand StandardOperands\concat` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 327 | `@: call FxSeqCompress\compress` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 328 | `@: operand StandardOperands\compress` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 332 | `@: call FxSeqAny\any` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 333 | `@: operand StandardOperands\any` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 337 | `@: call FxSeqAll\all` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 338 | `@: operand StandardOperands\all` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 342 | `@: call FxSeqIndex\index` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 343 | `@: operand StandardOperands\index` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 347 | `@: call FxSeqCount\count` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 348 | `@: operand StandardOperands\count` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 352 | `@: call FxSeqReplaceRange\replaceRange` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 353 | `@: operand StandardOperands\replaceRange` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 357 | `@: call FxSeqSplice\splice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 358 | `@: operand StandardOperands\splice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 362 | `@: call FxSeqAppend\append` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 363 | `@: operand StandardOperands\append` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 367 | `@: call FxSeqInsert\insert` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 368 | `@: operand StandardOperands\insert` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 372 | `@: call FxSeqDeleteAt\deleteAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 373 | `@: operand StandardOperands\deleteAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 377 | `@: call RxLiteral\literal` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 378 | `@: operand StandardOperands\literal` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 382 | `@: call RxMembers\oneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 383 | `@: operand StandardOperands\oneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 387 | `@: call RxMembers\noneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 388 | `@: operand StandardOperands\noneOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 392 | `@: call RxWithin\within` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 393 | `@: operand StandardOperands\within` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 397 | `@: call RxSatisfy\satisfy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 398 | `@: operand StandardOperands\satisfy` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 402 | `@: call RxBoundaryOf\boundaryOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 403 | `@: operand StandardOperands\boundaryOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 407 | `@: call RxSameAs\sameAs` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 408 | `@: operand StandardOperands\sameAs` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 412 | `@: call RxSequence\then` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 413 | `@: operand RxThenOperand\then` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 417 | `@: call RxChoice\choice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 418 | `@: operand StandardOperands\choice` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 422 | `@: call RxRepeated\repeated` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 423 | `@: operand StandardOperands\repeated` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 427 | `@: call RxAtomic\atomic` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 428 | `@: operand StandardOperands\atomic` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 432 | `@: call RxCapture\capture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 433 | `@: operand StandardOperands\capture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 437 | `@: call RxAhead\ahead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 438 | `@: operand StandardOperands\ahead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 442 | `@: call RxNotAhead\notAhead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 443 | `@: operand StandardOperands\notAhead` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 447 | `@: call RxBehind\behind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 448 | `@: operand StandardOperands\behind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 452 | `@: call RxNotBehind\notBehind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 453 | `@: operand StandardOperands\notBehind` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 457 | `@: call RxUtf8Text\utf8Text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 458 | `@: operand StandardOperands\utf8Text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 462 | `@: call RxByteText\byteText` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 463 | `@: operand StandardOperands\byteText` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 467 | `@: call RxMatchAt\matchAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 468 | `@: operand StandardOperands\matchAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 472 | `@: call RxWholeMatch\wholeMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 473 | `@: operand StandardOperands\wholeMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 477 | `@: call RxFind\find` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 478 | `@: operand StandardOperands\find` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 482 | `@: call RxEachMatch\eachMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 483 | `@: operand StandardOperands\eachMatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 487 | `@: call RxContains\contains` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 488 | `@: operand StandardOperands\contains` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 492 | `@: call RxHasPrefix\hasPrefix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 493 | `@: operand StandardOperands\hasPrefix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 497 | `@: call RxHasSuffix\hasSuffix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 498 | `@: operand StandardOperands\hasSuffix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 502 | `@: call RxMatches\matches` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 503 | `@: operand StandardOperands\matches` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 507 | `@: call RxMatchedSpan\matchedSpan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 508 | `@: operand StandardOperands\matchedSpan` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 512 | `@: call RxMatchedValue\matchedValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 513 | `@: operand StandardOperands\matchedValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 517 | `@: call RxCaptureSpans\captureSpans` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 518 | `@: operand StandardOperands\captureSpans` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 522 | `@: call RxLastCapture\lastCapture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 523 | `@: operand StandardOperands\lastCapture` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 527 | `@: call RxCaptureValue\captureValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 528 | `@: operand StandardOperands\captureValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 532 | `@: call RxCaptureValues\captureValues` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 533 | `@: operand StandardOperands\captureValues` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 537 | `@: call RxReplaceFirst\replaceFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 538 | `@: operand RxReplaceFirst\replaceFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 542 | `@: call RxReplace\replace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 543 | `@: operand RxReplace\replace` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 547 | `@: call RxSplit\split` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 548 | `@: operand StandardOperands\split` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 552 | `@: call RxRepeatOperands\times` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 553 | `@: operand RxRepeatOperands\times` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 557 | `@: call RxRepeatOperands\atLeast` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 558 | `@: operand RxRepeatOperands\atLeast` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 562 | `@: call RxRepeatOperands\atMost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 563 | `@: operand RxRepeatOperands\atMost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 567 | `@: call RxRepeatOperands\optional` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 568 | `@: operand RxRepeatOperands\optional` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 572 | `@: call FxFindFirst\findFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 573 | `@: operand StandardOperands\findFirst` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 577 | `@: call FxAllOf\allOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 578 | `@: operand StandardOperands\allOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 582 | `@: call FxEqualFields\equalFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 583 | `@: operand StandardOperands\equalFields` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 587 | `@: call FxRetryPost\retryPost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 588 | `@: operand StandardOperands\retryPost` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 592 | `@: call FxBetween\between` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 593 | `@: operand FxBetween\between` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 597 | `@: call FxIterateUntilStop\iterateUntilStop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 598 | `@: operand FxIterateUntilStop\iterateUntilStop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 602 | `@: call FxSort\sort` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 603 | `@: operand StandardOperands\sort` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 607 | `@: call FxUnique\unique` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 608 | `@: operand StandardOperands\unique` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 612 | `@: call FxStdCut\take` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 613 | `@: operand StandardOperands\take` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 617 | `@: call FxStdCut\drop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 618 | `@: operand StandardOperands\drop` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 622 | `@: call FxStdCut\splitAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 623 | `@: operand StandardOperands\splitAt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 627 | `@: call FxStdPrefix\takeWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 628 | `@: operand StandardOperands\takeWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 632 | `@: call FxStdPrefix\dropWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 633 | `@: operand StandardOperands\dropWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 637 | `@: call FxStdPrefix\span` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 638 | `@: operand StandardOperands\span` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 642 | `@: call FxStdPartition\partition` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 643 | `@: operand StandardOperands\partition` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 647 | `@: call FxStdEnumerate\enumerate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 648 | `@: operand StandardOperands\enumerate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 652 | `@: call FxStdWindows\windows` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 653 | `@: operand StandardOperands\windows` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 657 | `@: call FxStdChunks\chunks` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 658 | `@: operand StandardOperands\chunks` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 662 | `@: call FxStdIntersperse\intersperse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 663 | `@: operand StandardOperands\intersperse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 667 | `@: call FxStdJoin\join` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 668 | `@: operand StandardOperands\join_Array` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 670 | `@: call FxTextJoin\join` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 671 | `@: operand StandardOperands\join_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 675 | `@: call FxStdUnzip\unzip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 676 | `@: operand StandardOperands\unzip` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 680 | `@: call FxStdRightFold\foldr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 681 | `@: operand StandardOperands\foldr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 685 | `@: call FxStdRightFold\scanr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 686 | `@: operand StandardOperands\scanr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 690 | `@: call FxStdMaybeMap\filterMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 691 | `@: operand StandardOperands\filterMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 695 | `@: call FxStdMaybeMap\mapWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 696 | `@: operand StandardOperands\mapWhile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 700 | `@: call FxStdMaybeMap\findMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 701 | `@: operand StandardOperands\findMap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 705 | `@: call FxStdMapAccum\mapAccumL` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 706 | `@: operand StandardOperands\mapAccumL` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 710 | `@: call FxStdMapAccum\mapAccumR` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 711 | `@: operand StandardOperands\mapAccumR` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 715 | `@: call FxStdGroupAdjacent\groupAdjacent` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 716 | `@: operand StandardOperands\groupAdjacent` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 720 | `@: call FxStdReplicate\replicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 721 | `@: operand StandardOperands\replicate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 725 | `@: call FxStdCycle\cycle` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 726 | `@: operand StandardOperands\cycle_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 728 | `@: call FxTextCycle\cycle` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 729 | `@: operand StandardOperands\cycle_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 733 | `@: call FxStdStarMap\starmap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 734 | `@: operand StandardOperands\starmap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 738 | `@: call FxStdZipLongest\zipLongest` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 739 | `@: operand StandardOperands\zipLongest` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 743 | `@: call FxStdCollect\collect` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 744 | `@: operand StandardOperands\collect` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 748 | `@: call FxStdMembership\includes` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 749 | `@: operand StandardOperands\includes` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 753 | `@: call FxStdAdjoin\adjoin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 754 | `@: operand StandardOperands\adjoin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 758 | `@: call FxStdSets\union` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 759 | `@: operand StandardOperands\union` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 763 | `@: call FxStdSets\intersection` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 764 | `@: operand StandardOperands\intersection` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 768 | `@: call FxStdSets\difference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 769 | `@: operand StandardOperands\difference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 773 | `@: call FxStdSets\symmetricDifference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 774 | `@: operand StandardOperands\symmetricDifference` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 778 | `@: call FxStdSubset\isSubset` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 779 | `@: operand StandardOperands\isSubset` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 783 | `@: call FxMapOption\mapOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 784 | `@: operand StandardOperands\mapOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 788 | `@: call FxFilterOption\filterOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 789 | `@: operand StandardOperands\filterOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 793 | `@: call FxOrElse\orElse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 794 | `@: operand StandardOperands\orElse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 798 | `@: call FxOrElseGet\orElseGet` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 799 | `@: operand StandardOperands\orElseGet` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 803 | `@: call FxOrElseOption\orElseOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 804 | `@: operand StandardOperands\orElseOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 808 | `@: call FxFoldOption\foldOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 809 | `@: operand StandardOperands\foldOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 813 | `@: call FxFlattenOption\flattenOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 814 | `@: operand StandardOperands\flattenOption` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 818 | `@: call FxMapResult\mapResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 819 | `@: operand StandardOperands\mapResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 823 | `@: call FxMapErr\mapErr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 824 | `@: operand StandardOperands\mapErr` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 828 | `@: call FxOrElseResult\orElseResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 829 | `@: operand StandardOperands\orElseResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 833 | `@: call FxFoldResult\foldResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 834 | `@: operand StandardOperands\foldResult` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 838 | `@: call FxAttemptResult\attempt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 839 | `@: operand StandardOperands\attempt` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 843 | `@: call FxTap\tap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 844 | `@: operand StandardOperands\tap` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 848 | `@: call FxFindField\findField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 849 | `@: operand StandardOperands\findField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 853 | `@: call FxHasField\hasField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 854 | `@: operand StandardOperands\hasField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 858 | `@: call FxGetField\getField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 859 | `@: operand StandardOperands\getField` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 863 | `@: call FxAssoc\assoc` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 864 | `@: operand StandardOperands\assoc` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 868 | `@: call FxPairlis\pairlis` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 869 | `@: operand StandardOperands\pairlis` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 873 | `@: call FxGetProperty\getProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 874 | `@: operand StandardOperands\getProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 878 | `@: call FxSetProperty\setProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 879 | `@: operand StandardOperands\setProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 883 | `@: call FxRemoveProperty\removeProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 884 | `@: operand StandardOperands\removeProperty` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 888 | `@: call FxGetProperties\getProperties` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 889 | `@: operand StandardOperands\getProperties` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 893 | `@: call FxAsOperand\asOperand` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 894 | `@: operand StandardOperands\asOperand` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 898 | `@: call FxMismatch\mismatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 899 | `@: operand StandardOperands\mismatch` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 903 | `@: call FxSearchSequence\searchSequence` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 904 | `@: operand StandardOperands\searchSequence` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 908 | `@: call FxSubstitute\substitute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 909 | `@: operand StandardOperands\substitute` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 913 | `@: call FxIndexOf\indexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 914 | `@: operand StandardOperands\indexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 918 | `@: call FxLastIndexOf\lastIndexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 919 | `@: operand StandardOperands\lastIndexOf` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 923 | `@: call FxCompare\compare` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 924 | `@: operand StandardOperands\compare` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 928 | `@: call FxTrim\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 929 | `@: operand StandardOperands\trim_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 931 | `@: call FxTextTrim\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 932 | `@: operand StandardOperands\trim_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 936 | `@: call FxTrimStart\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 937 | `@: operand StandardOperands\trimStart_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 939 | `@: call FxTextTrim\trimStart` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 940 | `@: operand StandardOperands\trimStart_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 944 | `@: call FxTrimEnd\trim` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 945 | `@: operand StandardOperands\trimEnd_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 947 | `@: call FxTextTrim\trimEnd` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 948 | `@: operand StandardOperands\trimEnd_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 952 | `@: call FxPadLeft\pad` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 953 | `@: operand StandardOperands\padLeft_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 955 | `@: call FxTextPad\padLeft` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 956 | `@: operand StandardOperands\padLeft_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 960 | `@: call FxPadRight\pad` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 961 | `@: operand StandardOperands\padRight_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 963 | `@: call FxTextPad\padRight` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 964 | `@: operand StandardOperands\padRight_text` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 968 | `@: call FxTranslate\translate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 969 | `@: operand StandardOperands\translate` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 973 | `@: call FxFormat\format` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 974 | `@: operand StandardOperands\format_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 976 | `@: call FxProfileFormat\format` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 977 | `@: operand StandardOperands\format_profile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 981 | `@: call FxParse\parse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 982 | `@: operand StandardOperands\parse_default` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 984 | `@: call FxProfileParse\parse` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 985 | `@: operand StandardOperands\parse_profile` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 989 | `@: call FxRemovePrefix\remove` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 990 | `@: operand StandardOperands\removePrefix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 994 | `@: call FxRemoveSuffix\remove` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 995 | `@: operand StandardOperands\removeSuffix` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 999 | `@: call FxSum\sum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1000 | `@: operand StandardOperands\sum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1004 | `@: call FxProduct\product` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1005 | `@: operand StandardOperands\product` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1009 | `@: call FxMinimum\minimum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1010 | `@: operand StandardOperands\minimum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1014 | `@: call FxMaximum\maximum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1015 | `@: operand StandardOperands\maximum` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1019 | `@: call FxArgMin\argMin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1020 | `@: operand StandardOperands\argMin` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1024 | `@: call FxArgMax\argMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1025 | `@: operand StandardOperands\argMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1029 | `@: call FxExtrema\extrema` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1030 | `@: operand StandardOperands\extrema` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1034 | `@: call FxMin\min` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1035 | `@: operand StandardOperands\min` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1039 | `@: call FxMax\max` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1040 | `@: operand StandardOperands\max` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1044 | `@: call FxMinMax\minMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1045 | `@: operand StandardOperands\minMax` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1049 | `@: call FxClamp\clamp` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1050 | `@: operand StandardOperands\clamp` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1054 | `@: call FxSign\sign` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1055 | `@: operand StandardOperands\sign` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1059 | `@: call FxGcd\gcd` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1060 | `@: operand StandardOperands\gcd` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1064 | `@: call FxLcm\lcm` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1065 | `@: operand StandardOperands\lcm` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1069 | `@: call FxDivMod\divMod` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1070 | `@: operand StandardOperands\divMod` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1074 | `@: call FxValueType\type` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1075 | `@: operand FxTypeOperand\type` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1079 | `@: call RxArrayView\arrayView` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1080 | `@: operand StandardOperands\arrayView` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1084 | `@: call RxElement\element` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1085 | `@: operand StandardOperands\element` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1089 | `@: call FxEquals\equals` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1090 | `@: operand StandardOperands\equals` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1094 | `@: call FxPipe\pipe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1095 | `@: operand FxPipeBuild\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1099 | `@: call FxRetryValue\retry` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1100 | `@: operand FxRetryBuild\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1104 | `@: call FxArrayFill\fill` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1105 | `@: operand StandardOperands\fill` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1109 | `@: call FxLowerBound\lowerBound` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1110 | `@: operand StandardOperands\lowerBound` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1114 | `@: call FxSeqLast\last` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_families.lmx | 1115 | `@: operand StandardOperands\last` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 6 | `@: types FxAsOperand\asOperand(RxTypes\types; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 7 | `@: names FxAsOperand\asOperand(RxNames\names; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 8 | `@: signature FxAsOperand\asOperand(RxSignature\signature; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 9 | `@: curry FxAsOperand\asOperand(FxLambda\lambda; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 10 | `@: apply FxAsOperand\asOperand(FxApply\apply; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 11 | `@: partial FxAsOperand\asOperand(FxPartial\partial; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 12 | `@: flip FxAsOperand\asOperand(FxFlip\flip; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 13 | `@: compose FxAsOperand\asOperand(FxCompose\compose; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 14 | `@: map FxAsOperand\asOperand(FxMap\map; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 15 | `@: filter FxAsOperand\asOperand(FxFilter\filter; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 16 | `@: foldl FxAsOperand\asOperand(FxFold\fold; sys\priority("+…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 17 | `@: zip FxAsOperand\asOperand(FxZip\zip; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 18 | `@: zipWith FxAsOperand\asOperand(FxZipWith\zipWith; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 19 | `@: scanl FxAsOperand\asOperand(FxScan\scan; sys\priority("+…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 20 | `@: traverse FxAsOperand\asOperand(FxTraverse\traverse; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 21 | `@: memoize FxAsOperand\asOperand(FxMemo\memo; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 22 | `@: fix FxAsOperand\asOperand(FxFix\fix; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 23 | `@: select FxAsOperand\asOperand(RxSelect\select; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 24 | `@: omit FxAsOperand\asOperand(RxOmit\omit; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 25 | `@: rename FxAsOperand\asOperand(RxRename\rename; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 26 | `@: reorder FxAsOperand\asOperand(RxReorder\reorder; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 27 | `@: project FxAsOperand\asOperand(RxProject\project; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 28 | `@: defaults FxAsOperand\asOperand(RxDefaults\defaults; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 29 | `@: diff FxAsOperand\asOperand(RxDiff\diff; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 30 | `@: patch FxAsOperand\asOperand(RxPatch\patch; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 31 | `@: bindFields FxAsOperand\asOperand(RxBindFields\bindFields…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 32 | `@: derive FxAsOperand\asOperand(RxDerive\derive; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 33 | `@: transpose FxAsOperand\asOperand(FxTranspose\transpose; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 34 | `@: groupBy FxAsOperand\asOperand(FxGroupBy\groupBy; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 35 | `@: lazy FxAsOperand\asOperand(FxLazy\lazy; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 36 | `@: force FxAsOperand\asOperand(FxForce\force; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 37 | `@: once FxAsOperand\asOperand(FxOnce\once; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 38 | `@: repeat FxAsOperand\asOperand(FxRepeat\repeat; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 39 | `@: runUntil FxAsOperand\asOperand(FxUntil\runUntil; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 40 | `@: retryCall FxAsOperand\asOperand(FxRetry\retryCall; sys\p…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 41 | `@: bracket FxAsOperand\asOperand(FxAround\around; sys\prior…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 42 | `@: recover FxAsOperand\asOperand(FxRecover\recover; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 43 | `@: adapter FxAsOperand\asOperand(FxAdapter\adapter; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 44 | `@: permute FxAsOperand\asOperand(FxPermute\permute; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 45 | `@: overload FxAsOperand\asOperand(FxOverload\overload; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 46 | `@: predicate FxAsOperand\asOperand(FxPredicate\predicate; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 47 | `@: guard FxAsOperand\asOperand(FxGuard\guard; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 48 | `@: trace FxAsOperand\asOperand(FxTrace\trace; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 49 | `@: contract FxAsOperand\asOperand(FxContract\contract; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 50 | `@: composeData FxAsOperand\asOperand(RxComposeData\composeD…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 51 | `@: some FxAsOperand\asOperand(FxSome\some; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 52 | `@: none FxAsOperand\asOperand(FxNone\none; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 53 | `@: ok FxAsOperand\asOperand(FxOk\ok; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 54 | `@: err FxAsOperand\asOperand(FxErr\err; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 55 | `@: list FxAsOperand\asOperand(FxList\list; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 56 | `@: done FxAsOperand\asOperand(FxDone\done; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 57 | `@: more FxAsOperand\asOperand(FxMore\more; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 58 | `@: trampoline FxAsOperand\asOperand(FxTrampoline\trampoline…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 59 | `@: range_default FxAsOperand\asOperand(FxSeqRange\range; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 60 | `@: range_profile FxAsOperand\asOperand(FxProfileRange\range…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 61 | `@: slice FxAsOperand\asOperand(FxSeqSlice\slice; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 62 | `@: reverse FxAsOperand\asOperand(FxSeqReverse\reverse; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 63 | `@: concat FxAsOperand\asOperand(FxSeqConcat\concat; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 64 | `@: compress FxAsOperand\asOperand(FxSeqCompress\compress; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 65 | `@: any FxAsOperand\asOperand(FxSeqAny\any; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 66 | `@: all FxAsOperand\asOperand(FxSeqAll\all; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 67 | `@: index FxAsOperand\asOperand(FxSeqIndex\index; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 68 | `@: count FxAsOperand\asOperand(FxSeqCount\count; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 69 | `@: replaceRange FxAsOperand\asOperand(FxSeqReplaceRange\rep…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 70 | `@: splice FxAsOperand\asOperand(FxSeqSplice\splice; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 71 | `@: append FxAsOperand\asOperand(FxSeqAppend\append; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 72 | `@: insert FxAsOperand\asOperand(FxSeqInsert\insert; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 73 | `@: deleteAt FxAsOperand\asOperand(FxSeqDeleteAt\deleteAt; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 74 | `@: literal FxAsOperand\asOperand(RxLiteral\literal; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 75 | `@: oneOf FxAsOperand\asOperand(RxMembers\oneOf; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 76 | `@: noneOf FxAsOperand\asOperand(RxMembers\noneOf; sys\prior…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 77 | `@: within FxAsOperand\asOperand(RxWithin\within; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 78 | `@: satisfy FxAsOperand\asOperand(RxSatisfy\satisfy; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 79 | `@: boundaryOf FxAsOperand\asOperand(RxBoundaryOf\boundaryOf…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 80 | `@: sameAs FxAsOperand\asOperand(RxSameAs\sameAs; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 81 | `@: choice FxAsOperand\asOperand(RxChoice\choice; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 82 | `@: repeated FxAsOperand\asOperand(RxRepeated\repeated; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 83 | `@: atomic FxAsOperand\asOperand(RxAtomic\atomic; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 84 | `@: capture FxAsOperand\asOperand(RxCapture\capture; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 85 | `@: ahead FxAsOperand\asOperand(RxAhead\ahead; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 86 | `@: notAhead FxAsOperand\asOperand(RxNotAhead\notAhead; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 87 | `@: behind FxAsOperand\asOperand(RxBehind\behind; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 88 | `@: notBehind FxAsOperand\asOperand(RxNotBehind\notBehind; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 89 | `@: utf8Text FxAsOperand\asOperand(RxUtf8Text\utf8Text; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 90 | `@: byteText FxAsOperand\asOperand(RxByteText\byteText; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 91 | `@: matchAt FxAsOperand\asOperand(RxMatchAt\matchAt; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 92 | `@: wholeMatch FxAsOperand\asOperand(RxWholeMatch\wholeMatch…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 93 | `@: find FxAsOperand\asOperand(RxFind\find; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 94 | `@: eachMatch FxAsOperand\asOperand(RxEachMatch\eachMatch; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 95 | `@: contains FxAsOperand\asOperand(RxContains\contains; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 96 | `@: hasPrefix FxAsOperand\asOperand(RxHasPrefix\hasPrefix; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 97 | `@: hasSuffix FxAsOperand\asOperand(RxHasSuffix\hasSuffix; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 98 | `@: matches FxAsOperand\asOperand(RxMatches\matches; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 99 | `@: matchedSpan FxAsOperand\asOperand(RxMatchedSpan\matchedS…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 100 | `@: matchedValue FxAsOperand\asOperand(RxMatchedValue\matche…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 101 | `@: captureSpans FxAsOperand\asOperand(RxCaptureSpans\captur…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 102 | `@: lastCapture FxAsOperand\asOperand(RxLastCapture\lastCapt…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 103 | `@: captureValue FxAsOperand\asOperand(RxCaptureValue\captur…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 104 | `@: captureValues FxAsOperand\asOperand(RxCaptureValues\capt…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 105 | `@: split FxAsOperand\asOperand(RxSplit\split; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 106 | `@: findFirst FxAsOperand\asOperand(FxFindFirst\findFirst; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 107 | `@: allOf FxAsOperand\asOperand(FxAllOf\allOf; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 108 | `@: equalFields FxAsOperand\asOperand(FxEqualFields\equalFie…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 109 | `@: retryPost FxAsOperand\asOperand(FxRetryPost\retryPost; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 110 | `@: sort FxAsOperand\asOperand(FxSort\sort; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 111 | `@: unique FxAsOperand\asOperand(FxUnique\unique; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 112 | `@: take FxAsOperand\asOperand(FxStdCut\take; sys\priority("…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 113 | `@: drop FxAsOperand\asOperand(FxStdCut\drop; sys\priority("…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 114 | `@: splitAt FxAsOperand\asOperand(FxStdCut\splitAt; sys\prio…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 115 | `@: takeWhile FxAsOperand\asOperand(FxStdPrefix\takeWhile; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 116 | `@: dropWhile FxAsOperand\asOperand(FxStdPrefix\dropWhile; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 117 | `@: span FxAsOperand\asOperand(FxStdPrefix\span; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 118 | `@: partition FxAsOperand\asOperand(FxStdPartition\partition…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 119 | `@: enumerate FxAsOperand\asOperand(FxStdEnumerate\enumerate…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 120 | `@: windows FxAsOperand\asOperand(FxStdWindows\windows; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 121 | `@: chunks FxAsOperand\asOperand(FxStdChunks\chunks; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 122 | `@: intersperse FxAsOperand\asOperand(FxStdIntersperse\inter…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 123 | `@: join_Array FxAsOperand\asOperand(FxStdJoin\join; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 124 | `@: join_text FxAsOperand\asOperand(FxTextJoin\join; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 125 | `@: unzip FxAsOperand\asOperand(FxStdUnzip\unzip; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 126 | `@: foldr FxAsOperand\asOperand(FxStdRightFold\foldr; sys\pr…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 127 | `@: scanr FxAsOperand\asOperand(FxStdRightFold\scanr; sys\pr…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 128 | `@: filterMap FxAsOperand\asOperand(FxStdMaybeMap\filterMap;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 129 | `@: mapWhile FxAsOperand\asOperand(FxStdMaybeMap\mapWhile; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 130 | `@: findMap FxAsOperand\asOperand(FxStdMaybeMap\findMap; sys…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 131 | `@: mapAccumL FxAsOperand\asOperand(FxStdMapAccum\mapAccumL;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 132 | `@: mapAccumR FxAsOperand\asOperand(FxStdMapAccum\mapAccumR;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 133 | `@: groupAdjacent FxAsOperand\asOperand(FxStdGroupAdjacent\g…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 134 | `@: replicate FxAsOperand\asOperand(FxStdReplicate\replicate…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 135 | `@: cycle_default FxAsOperand\asOperand(FxStdCycle\cycle; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 136 | `@: cycle_text FxAsOperand\asOperand(FxTextCycle\cycle; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 137 | `@: starmap FxAsOperand\asOperand(FxStdStarMap\starmap; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 138 | `@: zipLongest FxAsOperand\asOperand(FxStdZipLongest\zipLong…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 139 | `@: collect FxAsOperand\asOperand(FxStdCollect\collect; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 140 | `@: includes FxAsOperand\asOperand(FxStdMembership\includes;…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 141 | `@: adjoin FxAsOperand\asOperand(FxStdAdjoin\adjoin; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 142 | `@: union FxAsOperand\asOperand(FxStdSets\union; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 143 | `@: intersection FxAsOperand\asOperand(FxStdSets\intersectio…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 144 | `@: difference FxAsOperand\asOperand(FxStdSets\difference; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 145 | `@: symmetricDifference FxAsOperand\asOperand(FxStdSets\symm…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 146 | `@: isSubset FxAsOperand\asOperand(FxStdSubset\isSubset; sys…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 147 | `@: mapOption FxAsOperand\asOperand(FxMapOption\mapOption; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 148 | `@: filterOption FxAsOperand\asOperand(FxFilterOption\filter…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 149 | `@: orElse FxAsOperand\asOperand(FxOrElse\orElse; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 150 | `@: orElseGet FxAsOperand\asOperand(FxOrElseGet\orElseGet; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 151 | `@: orElseOption FxAsOperand\asOperand(FxOrElseOption\orElse…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 152 | `@: foldOption FxAsOperand\asOperand(FxFoldOption\foldOption…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 153 | `@: flattenOption FxAsOperand\asOperand(FxFlattenOption\flat…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 154 | `@: mapResult FxAsOperand\asOperand(FxMapResult\mapResult; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 155 | `@: mapErr FxAsOperand\asOperand(FxMapErr\mapErr; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 156 | `@: orElseResult FxAsOperand\asOperand(FxOrElseResult\orElse…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 157 | `@: foldResult FxAsOperand\asOperand(FxFoldResult\foldResult…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 158 | `@: attempt FxAsOperand\asOperand(FxAttemptResult\attempt; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 159 | `@: tap FxAsOperand\asOperand(FxTap\tap; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 160 | `@: findField FxAsOperand\asOperand(FxFindField\findField; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 161 | `@: hasField FxAsOperand\asOperand(FxHasField\hasField; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 162 | `@: getField FxAsOperand\asOperand(FxGetField\getField; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 163 | `@: assoc FxAsOperand\asOperand(FxAssoc\assoc; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 164 | `@: pairlis FxAsOperand\asOperand(FxPairlis\pairlis; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 165 | `@: getProperty FxAsOperand\asOperand(FxGetProperty\getPrope…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 166 | `@: setProperty FxAsOperand\asOperand(FxSetProperty\setPrope…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 167 | `@: removeProperty FxAsOperand\asOperand(FxRemoveProperty\re…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 168 | `@: getProperties FxAsOperand\asOperand(FxGetProperties\getP…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 169 | `@: asOperand FxAsOperand\asOperand(FxAsOperand\asOperand; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 170 | `@: mismatch FxAsOperand\asOperand(FxMismatch\mismatch; sys\…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 171 | `@: searchSequence FxAsOperand\asOperand(FxSearchSequence\se…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 172 | `@: substitute FxAsOperand\asOperand(FxSubstitute\substitute…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 173 | `@: indexOf FxAsOperand\asOperand(FxIndexOf\indexOf; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 174 | `@: lastIndexOf FxAsOperand\asOperand(FxLastIndexOf\lastInde…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 175 | `@: compare FxAsOperand\asOperand(FxCompare\compare; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 176 | `@: trim_default FxAsOperand\asOperand(FxTrim\trim; sys\prio…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 177 | `@: trim_text FxAsOperand\asOperand(FxTextTrim\trim; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 178 | `@: trimStart_default FxAsOperand\asOperand(FxTrimStart\trim…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 179 | `@: trimStart_text FxAsOperand\asOperand(FxTextTrim\trimStar…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 180 | `@: trimEnd_default FxAsOperand\asOperand(FxTrimEnd\trim; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 181 | `@: trimEnd_text FxAsOperand\asOperand(FxTextTrim\trimEnd; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 182 | `@: padLeft_default FxAsOperand\asOperand(FxPadLeft\pad; sys…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 183 | `@: padLeft_text FxAsOperand\asOperand(FxTextPad\padLeft; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 184 | `@: padRight_default FxAsOperand\asOperand(FxPadRight\pad; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 185 | `@: padRight_text FxAsOperand\asOperand(FxTextPad\padRight; …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 186 | `@: translate FxAsOperand\asOperand(FxTranslate\translate; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 187 | `@: format_default FxAsOperand\asOperand(FxFormat\format; sy…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 188 | `@: format_profile FxAsOperand\asOperand(FxProfileFormat\for…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 189 | `@: parse_default FxAsOperand\asOperand(FxParse\parse; sys\p…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 190 | `@: parse_profile FxAsOperand\asOperand(FxProfileParse\parse…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 191 | `@: removePrefix FxAsOperand\asOperand(FxRemovePrefix\remove…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 192 | `@: removeSuffix FxAsOperand\asOperand(FxRemoveSuffix\remove…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 193 | `@: sum FxAsOperand\asOperand(FxSum\sum; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 194 | `@: product FxAsOperand\asOperand(FxProduct\product; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 195 | `@: minimum FxAsOperand\asOperand(FxMinimum\minimum; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 196 | `@: maximum FxAsOperand\asOperand(FxMaximum\maximum; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 197 | `@: argMin FxAsOperand\asOperand(FxArgMin\argMin; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 198 | `@: argMax FxAsOperand\asOperand(FxArgMax\argMax; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 199 | `@: extrema FxAsOperand\asOperand(FxExtrema\extrema; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 200 | `@: min FxAsOperand\asOperand(FxMin\min; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 201 | `@: max FxAsOperand\asOperand(FxMax\max; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 202 | `@: minMax FxAsOperand\asOperand(FxMinMax\minMax; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 203 | `@: clamp FxAsOperand\asOperand(FxClamp\clamp; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 204 | `@: sign FxAsOperand\asOperand(FxSign\sign; sys\priority("+"…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 205 | `@: gcd FxAsOperand\asOperand(FxGcd\gcd; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 206 | `@: lcm FxAsOperand\asOperand(FxLcm\lcm; sys\priority("+"))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 207 | `@: divMod FxAsOperand\asOperand(FxDivMod\divMod; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 208 | `@: arrayView FxAsOperand\asOperand(RxArrayView\arrayView; s…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 209 | `@: element FxAsOperand\asOperand(RxElement\element; sys\pri…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 210 | `@: equals FxAsOperand\asOperand(FxEquals\equals; sys\priori…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 211 | `@: fill FxAsOperand\asOperand(FxArrayFill\fill; sys\priorit…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 212 | `@: lowerBound FxAsOperand\asOperand(FxLowerBound\lowerBound…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/public_operands.lmx | 213 | `@: last FxAsOperand\asOperand(FxSeqLast\last; sys\priority(…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 10 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 13 | `@: info FxSeqInfo\get(source := patterns)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 18 | `@: item FxSeqRead\read(patterns; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 32 | `@: config RxPartsPrepare\prepare(patterns := patterns)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 45 | `@: config RxPartsPrepare\prepare(patterns := patterns)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 154 | `@: maximum unbounded` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 334 | `@: captures RxCaptureAdd\add(candidate\captures; state\name…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 351 | `@: cursor RxOpen\open(payload\pattern; source; position; ca…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 359 | `@: cursor RxOpen\open(payload\pattern; source; start; captu…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 38 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 53 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 60 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 67 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 76 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 97 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 13 | `@: cursor RxOpen\open(pattern; source; position; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 35 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 36 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 46 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 47 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 75 | `@: selected RxSelectAt\select(source := state\source; patte…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 103 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 104 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 105 | `@: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 117 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 129 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 130 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 142 | `@: found RxFind\find(source := source; pattern := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 152 | `@: found RxMatchAt\matchAt(source := source; pattern := pat…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 162 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 163 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 169 | `@: found RxSelectAt\select(source := prepared; pattern := r…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 184 | `@: found RxWholeMatch\wholeMatch(source := source; pattern …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 229 | `@: latest RxCaptureLatest\find(result\captures; name)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 241 | `@: latest RxLastCapture\lastCapture(result; name)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 245 | `@: text RxSourceSlice\copyValue(span\prepared; span\begin; …` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 254 | `@: spans RxCaptureSpans\captureSpans(result; name)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 260 | `@: text RxSourceSlice\copyValue(span\prepared; span\begin; …` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 273 | `@: admittedReplacement replacement` | А | да | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 274 | `@: prepared RxPrepareSource\make(source := source)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 275 | `@: ready RxNormalize\make(value := pattern)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 276 | `@: state RxFindStateMake\make(prepared; ready)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 277 | `@: selected RxFindNext\step(state := state)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 281 | `@: replacementValue RxReplacementValue\make(admittedReplace…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 282 | `@: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 296 | `@: admittedReplacement replacement` | А | да | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 297 | `@: prepared RxPrepareSource\make(source := source)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 298 | `@: ready RxNormalize\make(value := pattern)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 299 | `@: state RxFindStateMake\make(prepared; ready)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 300 | `@: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 302 | `@: selected RxFindNext\step(state := state)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 305 | `@: replacementValue RxReplacementValue\make(admittedReplace…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 321 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 322 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 323 | `@: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 326 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 329 | `@: text RxSourceSlice\copyValue(prepared; copiedUntil; matc…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 333 | `@: tail RxSourceSlice\copyValue(prepared; copiedUntil; leng…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 115 | `@: item FxSeqRead\read(source\units; position)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 154 | `@: item FxSeqRead\read(source\units; position)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 183 | `@: item FxSeqRead\read(source\units; position)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 184 | `@: accepted FxApply\apply(payload; FxOne\make(item))` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 235 | `@: found RxCaptureLatest\find(captures; payload\name)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 16 | `@: prepare RxArrayPrepare\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 64 | `@: prepared RxTextBuild\make(text; profile\profile)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 68 | `@: literalUnits RxArrayLiteralUnits\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 69 | `@: rangeUnit RxArrayRangeUnit\get` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 70 | `@: slice RxArraySourceSlice\copyValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 73 | `@: literalUnits RxTextLiteralUnits\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 74 | `@: rangeUnit RxTextRangeUnit\get` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 75 | `@: slice RxTextSourceSlice\copyValue` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 97 | `@: text RxPrepare\make(source)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 126 | `@: units RxTextLiteralUnits\make(value; profile)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/source.lmx | 209 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/support.lmx | 7 | `@: prepare RxTextPrepareSource\make` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/support.lmx | 58 | `const: @: unbounded RxUnbounded` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/support.lmx | 101 | `@: cursor captures` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/regex/text.lmx | 27 | `@: info FxSeqInfo\get(source := source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/text.lmx | 35 | `@: unitInfo FxSeqInfo\get(source := units)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/text.lmx | 103 | `@: validated RxTextBuild\make(source := source; profile := …` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/text.lmx | 114 | `@: prepared RxTextBuild\make(source := source\source; profi…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 4 | `@: probe RxEmptyProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 17 | `const: @: emptyPattern RxReadyEmptyPattern\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 20 | `@: probe RxNeverProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 33 | `const: @: neverPattern RxReadyNeverPattern\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 36 | `@: probe RxAnyProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 49 | `const: @: anyElement RxReadyAnyElement\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 52 | `@: probe RxLineCharProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 65 | `const: @: lineChar RxReadyLineChar\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 68 | `@: probe RxLineBreakProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 81 | `const: @: lineBreak RxReadyLineBreak\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 84 | `@: probe RxStartProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 97 | `const: @: start RxReadyStart\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 100 | `@: probe RxEndProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 113 | `const: @: end RxReadyEnd\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 116 | `@: probe RxLineStartProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 129 | `const: @: lineStart RxReadyLineStart\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 132 | `@: probe RxLineEndProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 145 | `const: @: lineEnd RxReadyLineEnd\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 148 | `@: probe RxPredicateProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 149 | `@: payload RxAsciiDigit\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 161 | `const: @: asciiDigit RxReadyAsciiDigit\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 164 | `@: probe RxPredicateProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 165 | `@: payload RxAsciiLetter\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 177 | `const: @: asciiLetter RxReadyAsciiLetter\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 180 | `@: probe RxPredicateProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 181 | `@: payload RxAsciiWord\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 193 | `const: @: asciiWord RxReadyAsciiWord\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 196 | `@: probe RxPredicateProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 197 | `@: payload RxAsciiSpace\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 209 | `const: @: asciiSpace RxReadyAsciiSpace\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 212 | `@: probe RxBoundaryProbe\probe` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 213 | `@: payload RxAsciiWord\test` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/regex/values.lmx | 225 | `const: @: wordBoundary RxReadyWordBoundary\Call\open` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 23 | `@: out FxSeqAllocate\make(profile\arrayType; 0)` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 24 | `@: current start` | А | да | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 27 | `@: following FxApply\apply(profile\advance; FxTwo\make(curr…` | А | да | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 14 | `@: out FxSeqAllocate\make([]int; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 30 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 55 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 56 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 59 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 70 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 72 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 75 | `@: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 95 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 96 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 105 | `@: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 106 | `@: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 110 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 117 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 121 | `@: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 135 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 140 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 145 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 151 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 156 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 173 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 174 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 191 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 192 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 209 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 210 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 228 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences.lmx | 229 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 40 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 52 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 104 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 114 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 115 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 132 | `@: out FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 15 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 22 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 29 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 30 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 43 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 52 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 59 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 76 | `@: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 112 | `@: empty FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 16 | `@: checked FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 19 | `@: value FxSeqRead\read(indices; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 36 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 38 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 41 | `@: value FxSeqRead\read(source; positions[i])` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 53 | `@: positions FxSeqIndices\check(source; indices)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 63 | `@: positions FxSeqIndices\check(source; indices)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 64 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 66 | `@: excluded FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 75 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 80 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 99 | `@: positions FxSeqIndices\check(source; permutation)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 100 | `@: seen FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 121 | `@: selected FxSeqSelect\select(source; indices)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 142 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 143 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 146 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 147 | `@: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md | 14 | `токены, uninit без payload, void, групповые перестановки и …` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md | 16 | `разнородные int/double/string входы, double/Structure/calla…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md | 21 | `и построенного из типов требования, разные имена formal, vo…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md | 36 | `/ void / Nullary/ненулевая процедура / Не возникает фиктивн…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md | 49 | `/ compose / N-арный inner, unary outer, void R / Точная вне…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md | 51 | `/ memoize / Два равных ключа, неуспех F, nullary/void F / П…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md | 54 | `/ bracket / acquire failure, action failure, release failur…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md | 57 | `/ trace/contract / События/предикаты с mixed inputs и void …` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/tests/ADAPTER_ACCEPTANCE.md | 36 | `- Structure-model next stages, long mixed chains, final pri…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 172 | `@: same FxPartial\partial(FxAdapterOwnDefault\value; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 178 | `@: unused FxPartial\partial(FxAdapterUnused\skip; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 179 | `@: description RxSignature\signature(unused)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 183 | `@: demanded FxPartial\partial(FxAdapterUnused\use; ())` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 195 | `@: lexicalInput FxPartial\partial(FxAdapterLexical\value; (…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 199 | `@: dependent FxPartial\partial(FxAdapterDependent\value; (5…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 205 | `@: onceValue FxOnce\once(FxAdapterUnused\skip)` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 213 | `@: guarded FxGuard\guard(FxAdapterGuarded\value; FxAdapterP…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 217 | `@: traced FxTrace\trace(FxAdapterGuarded\value; FxAdapterPa…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 229 | `@: flattened FxUncurry\uncurry(FxAdapterExactChain\next; Fx…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 239 | `@: nullary FxUncurry\uncurry(FxAdapterFinal\value; FxAdapte…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx | 243 | `@: stopAtCallable FxUncurry\uncurry(FxAdapterCallableResult…` | А | нет | pointer record |
| S:patterns/LMX_Fn_Receivers/tests/regex/case_28.lmx | 6 | `@: throughReference parts` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_Fn_Receivers/tests/regex/case_35.lmx | 8 | `@: referenceParts Parts` | А | нет | pointer record |
| S:patterns/LMX_examples_and_analogies.ru.md | 36 | `@: chosen Arithmetic\twice` | А | нет | pointer record |
| S:patterns/LMX_examples_and_analogies.ru.md | 234 | `@: add5 Curry\capture(Addition\add; 5)` | А | нет | pointer record |
| S:patterns/LMX_examples_and_analogies.ru.md | 235 | `@: add100 Curry\capture(Addition\add; 100)` | А | нет | pointer record |
| S:patterns/LMX_examples_and_analogies.ru.md | 1289 | `@: left SharedValue` | А | нет | pointer record |
| S:patterns/LMX_examples_and_analogies.ru.md | 1290 | `@: right SharedValue` | А | нет | pointer record |
| S:patterns/LMX_examples_and_analogies.ru.md | 1639 | `@: same Slots` | А | нет | pointer record |
| S:patterns/LMX_examples_and_analogies.ru.md | 1924 | `Именованный catch отличает NoSample от нормального нулевого…` | Г |  | без указательного контекста: универсальн |
| S:patterns/LMX_examples_and_analogies.ru.md | 2210 | `### M05. Void Message procedure without a fabricated reply` | Г |  | без указательного контекста: void |
| S:patterns/LMX_examples_and_analogies.ru.md | 2220 | `Единственная операция — void-процедура Message с записью со…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_examples_and_analogies.ru.md | 2329 | `/ `@: p Context\method` / Ссылка на существующую Structure …` | А | нет | pointer record |
| S:patterns/LMX_examples_and_analogies.ru.md | 2518 | `порядок постфиксов и обычный тип элементов. `@: value expre…` | А | да | pointer record в предложении (обратные кавычки) |
| S:patterns/LMX_examples_and_analogies.ru.md | 3149 | `Дополнительный сценарий стенда: предоставить тот же дескрип…` | Г |  | без указательного контекста: void |
| S:patterns/LMX_regression_examples.to_fable.en.md | 255 | `dynamic: @: selected First` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 261 | `**Negative write control:** with plain `@: selected First` …` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 367 | `@: alias Original\read` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 472 | `@: object Model` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 1200 | `@: selected next` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 1215 | `directive. `@: p S` instead creates an ordinary reference. …` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 1758 | `@: operation twice` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 1767 | `@: operation thrice` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 1793 | `@: product Packet` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 1836 | `@: first remember` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 1837 | `@: second accumulate` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 1890 | `@: command add_two` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 1979 | `@: current Gate\closed` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2005 | `@: first negative` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2006 | `@: second even` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2076 | `@: request proxy` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2207 | `@: control basic` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2208 | `@: output radio` | А | нет | pointer record, второе слово строчное |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2231 | `@: first Configuration\get()` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2232 | `@: second Configuration\get()` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2279 | `@: first Day\badge()` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2280 | `@: second Day\badge()` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2449 | `@: left SharedValue` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2450 | `@: right SharedValue` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2608 | `@: plus5 AdderFactory\create(5)` | А | нет | pointer record |
| S:patterns/LMX_regression_examples.to_fable.en.md | 2609 | `@: plus9 AdderFactory\create(9)` | А | нет | pointer record |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 48 | `Здесь хост создаёт разные Message для клиента, сервиса и пр…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 105 | `/ `queue` / `push(int):void`, `size():int`, `pop():int` / F…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 108 | `/ `delay` / `(duration:int):void` / Таймер выбранного хоста…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 109 | `/ `store` / `read():int`, `write(int):void` / Хранилище одн…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 110 | `/ `sink.write`, `collector.accept` / `(value:int):void` / З…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 111 | `/ `replies.send` / `(requestId:int,value:int):void` / Доста…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 113 | `/ `io.unregister` / `(fd:int):void` / Снятие подписки на re…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 114 | `/ `io.submitRead` / `(fd:int,token:int,target:MessageAddres…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 116 | `/ `lifecycle.requestStopChildren` / `():void` / Stop reques…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 117 | `/ `result.finish` / `(ok:int,total:int):void` / Доставка ит…` | Г |  | без указательного контекста: void |
| S:patterns/MESSAGE_HTTP_PROFILE.md | 118 | `/ `lifecycle.reportExhausted` / `():void` / Передача родите…` | Г |  | без указательного контекста: void |
| S:patterns/OPERAND_LIBRARY_REVIEW.md | 48 | `/ 018 / [018. Data Mapper](03_domain_and_persistence/018_da…` | В |  | словесное описание без записи |
| S:patterns/OPERAND_LIBRARY_REVIEW.md | 53 | `/ 023 / [023. DTO — Data Transfer Object](03_domain_and_per…` | В |  | словесное описание без записи |
| S:patterns/OPERAND_LIBRARY_REVIEW.md | 60 | `/ 030 / [030. Query Object](03_domain_and_persistence/030_q…` | В |  | словесное описание без записи |
| S:patterns/OPERAND_LIBRARY_REVIEW.md | 76 | `/ 046 / [046. Anti-Corruption Layer (ACL)](02_architecture_…` | В |  | словесное описание без записи |
| S:patterns/README.md | 177 | `Форма `(n add 3) add n` хранится в графе `calculate` и вычи…` | Г |  | без указательного контекста: универсальн |
| S:patterns/RECEIVERS.md | 258 | ``apply` переносит результат как такую запись. Фабрики `curr…` | Г |  | без указательного контекста: void |
| S:patterns/STATISTICS_2026-11-22.md | 86 | `/ M05 / Void Message procedure without a fabricated reply /…` | Г |  | без указательного контекста: void |
| S:patterns/STATISTICS_2026-11-22.md | 135 | `/ V04 / <span style="color:#176233"><u>160</u></span> / <sp…` | В |  | словесное описание без записи |
| S:patterns/STATISTICS_2026-11-22.md | 138 | `/ M05 / <span style="color:#176233"><u>49</u></span> / <spa…` | Г |  | без указательного контекста: void |
| S:patterns/THROWS_REVISION_2026-11-22.md | 21 | `Общий вариант `bracket` сохранён целиком рядом: **802 симво…` | Г |  | без указательного контекста: универсальн |
| S:patterns/TZ_APPLICATION_REVIEW.md | 18 | `/ Универсальные последовательности / [Документ](../CORE_SEQ…` | В |  | словесное описание без записи |
| S:patterns/TZ_APPLICATION_REVIEW.md | 35 | `- Алгоритмы сохранённых вариантов не удалены; их объявления…` | Б | да | pointer record в предложении (обратные кавычки) |
| S:patterns/UNIFIED_OPERATIONS.md | 88 | `Тип и его постфикс находятся слева от двоеточия: `@Model: p…` | А | да | pointer record в предложении (обратные кавычки) |
| S:patterns/about_languages_comparision.ru.md | 63 | `В [Interpreter](23_interpreter_comparison.md) сохраняется `…` | Г |  | без указательного контекста: универсальн |
| S:patterns/about_languages_comparision.ru.md | 83 | `Единый граф программы не обязывает нативный путь обходить г…` | Г |  | без указательного контекста: универсальн |
| S:patterns/examples/GUIDE_SUPPLEMENTARY.md | 47 | `/ `@: p Context\method` / Ссылка на существующую Structure …` | А | нет | pointer record |
| S:patterns/examples/GUIDE_SUPPLEMENTARY.md | 238 | `порядок постфиксов и обычный тип элементов. `@: value expre…` | А | да | pointer record в предложении (обратные кавычки) |
| S:patterns/examples/GUIDE_SUPPLEMENTARY.md | 870 | `Дополнительный сценарий стенда: предоставить тот же дескрип…` | Г |  | без указательного контекста: void |
| S:patterns/examples/SBCL_comparison/COMMON_LISP_COVERAGE.md | 31 | `/ Свой обычный операнд Expression / `asOperand` / Одно тело…` | Г |  | без указательного контекста: void |
| S:patterns/examples/SBCL_comparison/S10_comparision.md | 73 | `@: add5 MakeAdder\make(5)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/S22_comparision.md | 94 | `@: resource Resource` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/STANDARD_LISP_AND_EXPRESSION.md | 28 | `1. `signatureData(inputs; void; labels)` по существующему д…` | Г |  | без указательного контекста: void |
| S:patterns/examples/SBCL_comparison/TZ_Standard_Lisp_and_Expression.md | 28 | `1. `signatureData(inputs; void; labels)` по существующему д…` | Г |  | без указательного контекста: void |
| S:patterns/examples/SBCL_comparison/alternatives/lmx/S10_copied_owner_closure.lm3 | 21 | `@: add5 MakeAdder\make(5)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 25 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 28 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 40 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 42 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 46 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 47 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 64 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 69 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 74 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 80 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 85 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 101 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 104 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 122 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 125 | `@: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI01_comparision.md | 126 | `@: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md | 27 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md | 28 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md | 45 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md | 46 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md | 63 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI02_comparision.md | 64 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 23 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 25 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 28 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 48 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 49 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 50 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 64 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 82 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 84 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 88 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI03_comparision.md | 92 | `@: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md | 25 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md | 32 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md | 39 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md | 40 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md | 53 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md | 62 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI04_comparision.md | 69 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI05_comparision.md | 22 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI05_comparision.md | 27 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI05_comparision.md | 28 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI05_comparision.md | 29 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI05_comparision.md | 30 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI06_comparision.md | 7 | `Это две общие реализации linear-cache memoize с пользовател…` | Г |  | без указательного контекста: void |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI06_comparision.md | 31 | `@: key FxFrameSnapshot\snapshot(frame)` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI06_comparision.md | 38 | `@: value FxFrameApply\apply(frame)` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI06_comparision.md | 54 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI06_comparision.md | 59 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/library_comparisons/SI06_comparision.md | 62 | `@: equality FxKernel\signature(subject := sameKey)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 10 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 13 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 25 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 27 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 31 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 32 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 49 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 54 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 59 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 65 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 70 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 86 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 89 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 107 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 110 | `@: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI01.lmx | 111 | `@: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx | 12 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx | 13 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx | 30 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx | 31 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx | 48 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI02.lmx | 49 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 8 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 10 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 13 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 33 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 34 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 35 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 49 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 67 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 69 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 73 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI03.lmx | 77 | `@: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx | 10 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx | 17 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx | 24 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx | 25 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx | 38 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx | 47 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI04.lmx | 54 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI05.lmx | 7 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI05.lmx | 12 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI05.lmx | 13 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI05.lmx | 14 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI05.lmx | 15 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI06.lmx | 16 | `@: key FxFrameSnapshot\snapshot(frame)` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI06.lmx | 23 | `@: value FxFrameApply\apply(frame)` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI06.lmx | 39 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI06.lmx | 44 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/SI06.lmx | 47 | `@: equality FxKernel\signature(subject := sameKey)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 16 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 30 | `@: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 32 | `@: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 51 | `@: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 76 | `@: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 156 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 183 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 201 | `@: slot FxKernel\frameSlot(frame; index; demand := 1)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 213 | `@: value FxFrameRead\read(frame; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 223 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 280 | `@: info FxKernel\signature(contract)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 295 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 315 | `@: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 316 | `@: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 317 | `@: inputs FxKernel\signatureData(` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 324 | `@: resultType FxKernel\normalizeType(FxTypeTokens\reference…` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 325 | `@: failures FxCaptureFailures\names()` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 329 | `@: shape FxKernel\signature(constructor)` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 333 | `@: outputs FxKernel\signatureData((); resultType; ())` | А | да | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 364 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 398 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 399 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 408 | `@: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 409 | `@: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 413 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 420 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 424 | `@: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 477 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 479 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 482 | `@: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 510 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 511 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 514 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 526 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 565 | `@: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 566 | `@: data FxKernel\signatureData(inputs := inputs; result := …` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 592 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 796 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 847 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 851 | `[]char: text "@: fx_frame FxKernel\\currentCall(node)\n@: f…` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 857 | `@: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 858 | `@: escapingEngine FxFailureFilter\without(engineInfo\throws…` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 859 | `@: allFailures FxFailures\union(failures; FxStageFailures\n…` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/lmx/procedural/S10.lm3 | 21 | `@: add5 MakeAdder\make(5)` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/source/lmx/procedural/S22.lm3 | 21 | `@: resource Resource` | А | нет | pointer record |
| S:patterns/examples/SBCL_comparison/tools/verify_manifest.lm2 | 195 | `fn: os_from_native (c.void@: pointer) char@` | Г |  | без указательного контекста: void |
| S:patterns/examples/STATISTICS.md | 53 | `/ M05 / Void Message procedure without a fabricated reply /…` | Г |  | без указательного контекста: void |
| S:patterns/examples/haskell_comparision/A01_comparision.md | 24 | `@: same Slots` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/H01_comparision.md | 25 | `@: chosen Arithmetic\twice` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/H03_comparision.md | 42 | `@: add5 Curry\capture(Addition\add; 5)` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/H03_comparision.md | 43 | `@: add100 Curry\capture(Addition\add; 100)` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/LMX_Comparison_Haskell.md | 34 | `/ M05 / Void Message procedure without a fabricated reply /…` | Г |  | без указательного контекста: void |
| S:patterns/examples/haskell_comparision/M05_comparision.md | 1 | `# M05. Void Message procedure without a fabricated reply` | Г |  | без указательного контекста: void |
| S:patterns/examples/haskell_comparision/M05_comparision.md | 11 | `Единственная операция — void-процедура Message с записью со…` | Г |  | без указательного контекста: void |
| S:patterns/examples/haskell_comparision/R06a_comparision.md | 18 | `@: left SharedValue` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/R06a_comparision.md | 19 | `@: right SharedValue` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/README.md | 30 | `/ [M05. Void Message procedure without a fabricated reply](…` | Г |  | без указательного контекста: void |
| S:patterns/examples/haskell_comparision/V04_comparision.md | 11 | `Именованный catch отличает NoSample от нормального нулевого…` | Г |  | без указательного контекста: универсальн |
| S:patterns/examples/haskell_comparision/source/lmx/A01.lm3 | 11 | `@: same Slots` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/source/lmx/H01.lm3 | 12 | `@: chosen Arithmetic\twice` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/source/lmx/R06a.lm3 | 5 | `@: left SharedValue` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/source/lmx/R06a.lm3 | 6 | `@: right SharedValue` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/source/lmx/procedural/H03.lm3 | 31 | `@: add5 Curry\capture(Addition\add; 5)` | А | нет | pointer record |
| S:patterns/examples/haskell_comparision/source/lmx/procedural/H03.lm3 | 32 | `@: add100 Curry\capture(Addition\add; 100)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J01_comparision.md | 52 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J02_comparision.md | 55 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J02_comparision.md | 56 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J03_comparision.md | 52 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J03_comparision.md | 53 | `@: out FxSeqAllocate\make(info\arrayType; length(xs))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J03_comparision.md | 58 | `@: item FxSeqRead\read(xs; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J04_comparision.md | 57 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J04_comparision.md | 58 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J17_comparision.md | 63 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J18_comparision.md | 68 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J18_comparision.md | 72 | `@: removed FxSeqAllocate\make(info\arrayType; removedCount)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J18_comparision.md | 73 | `@: staged FxSeqAllocate\make(info\arrayType; newSize)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J19_comparision.md | 60 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J19_comparision.md | 64 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J19_comparision.md | 75 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J20_comparision.md | 72 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J20_comparision.md | 73 | `@: out FxSeqAllocate\make(info\arrayType; length(items))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J20_comparision.md | 76 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J20_comparision.md | 80 | `@: previous FxSeqRead\read(out; j - 1)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J21_comparision.md | 66 | `@: part FxSeqRead\read(batches; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J21_comparision.md | 67 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J21_comparision.md | 76 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J21_comparision.md | 77 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J21_comparision.md | 85 | `@: part FxSeqRead\read(batches; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J21_comparision.md | 88 | `@: item FxSeqRead\read(part; j)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J23_comparision.md | 65 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J23_comparision.md | 66 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J23_comparision.md | 75 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J23_comparision.md | 76 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J23_comparision.md | 84 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J25_comparision.md | 54 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J25_comparision.md | 55 | `@: out FxSeqAllocate\make(info\arrayType; length(xs))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J26_comparision.md | 57 | `@: info FxSeqInfo\get(values)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/J26_comparision.md | 61 | `@: out FxSeqAllocate\make(info\arrayType; n)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 10 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 13 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 25 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 27 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 31 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 32 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 52 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 55 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 70 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 71 | `@: info FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 74 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 78 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 100 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 123 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 126 | `@: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 127 | `@: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 139 | `@: result FxSeqBind\bind(items := input; next := next)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 151 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 152 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 155 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 156 | `@: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 180 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 181 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 198 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 199 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 216 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 217 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 235 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01.lmx | 236 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 23 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 26 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 38 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 40 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 44 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 45 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 65 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 68 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 83 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 84 | `@: info FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 87 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 91 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 113 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 136 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 139 | `@: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 140 | `@: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 152 | `@: result FxSeqBind\bind(items := input; next := next)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 164 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 165 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 168 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 169 | `@: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 193 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 194 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 211 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 212 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 229 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 230 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 248 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI01_comparision.md | 249 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 11 | `@: out FxSeqAllocate\make([]int; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 27 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 52 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 53 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 56 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 67 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 69 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 72 | `@: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 84 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 89 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 94 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 100 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 105 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 126 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 127 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 136 | `@: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 137 | `@: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 141 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 148 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 152 | `@: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 167 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 170 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 175 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 180 | `@: resultInfo FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 185 | `@: column FxSeqAllocate\make([]@; height)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02.lmx | 188 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 24 | `@: out FxSeqAllocate\make([]int; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 40 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 65 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 66 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 69 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 80 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 82 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 85 | `@: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 97 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 102 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 107 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 113 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 118 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 139 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 140 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 149 | `@: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 150 | `@: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 154 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 161 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 165 | `@: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 180 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 183 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 188 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 193 | `@: resultInfo FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 198 | `@: column FxSeqAllocate\make([]@; height)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI02_comparision.md | 201 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03.lmx | 10 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03.lmx | 17 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03.lmx | 24 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03.lmx | 25 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03.lmx | 38 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03.lmx | 47 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03.lmx | 54 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03.lmx | 71 | `@: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md | 23 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md | 30 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md | 37 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md | 38 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md | 51 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md | 60 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md | 67 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI03_comparision.md | 84 | `@: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 8 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 10 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 13 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 33 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 34 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 35 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 49 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 67 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 69 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 73 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 77 | `@: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 103 | `@: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 106 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04.lmx | 107 | `@: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 21 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 23 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 26 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 46 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 47 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 48 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 62 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 80 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 82 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 86 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 90 | `@: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 116 | `@: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 119 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/JI04_comparision.md | 120 | `@: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 16 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 30 | `@: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 32 | `@: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 51 | `@: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 76 | `@: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 156 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 183 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 248 | `@: info FxKernel\signature(contract)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 263 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 268 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 269 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 270 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 271 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 280 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 311 | `@: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 312 | `@: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 313 | `@: inputs FxKernel\signatureData(` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 320 | `@: resultType FxKernel\normalizeType(FxTypeTokens\reference…` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 321 | `@: failures FxCaptureFailures\names()` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 325 | `@: shape FxKernel\signature(constructor)` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 329 | `@: outputs FxKernel\signatureData((); resultType; ())` | А | да | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 362 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 431 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 432 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 469 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 508 | `@: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 509 | `@: data FxKernel\signatureData(inputs := inputs; result := …` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 535 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 787 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 838 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 842 | `[]char: text "@: fx_frame FxKernel\\currentCall(node)\n@: f…` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 848 | `@: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 849 | `@: escapingEngine FxFailureFilter\without(engineInfo\throws…` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx | 850 | `@: allFailures FxFailures\union(failures; FxStageFailures\n…` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J01.lm3 | 11 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J02.lm3 | 9 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J02.lm3 | 10 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J03.lm3 | 6 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J03.lm3 | 7 | `@: out FxSeqAllocate\make(info\arrayType; length(xs))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J03.lm3 | 12 | `@: item FxSeqRead\read(xs; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J04.lm3 | 9 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J04.lm3 | 10 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J17.lm3 | 8 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J18.lm3 | 10 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J18.lm3 | 14 | `@: removed FxSeqAllocate\make(info\arrayType; removedCount)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J18.lm3 | 15 | `@: staged FxSeqAllocate\make(info\arrayType; newSize)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J19.lm3 | 10 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J19.lm3 | 14 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J19.lm3 | 25 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J20.lm3 | 7 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J20.lm3 | 8 | `@: out FxSeqAllocate\make(info\arrayType; length(items))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J20.lm3 | 11 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J20.lm3 | 15 | `@: previous FxSeqRead\read(out; j - 1)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J21.lm3 | 12 | `@: part FxSeqRead\read(batches; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J21.lm3 | 13 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J21.lm3 | 22 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J21.lm3 | 23 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J21.lm3 | 31 | `@: part FxSeqRead\read(batches; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J21.lm3 | 34 | `@: item FxSeqRead\read(part; j)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J23.lm3 | 12 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J23.lm3 | 13 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J23.lm3 | 22 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J23.lm3 | 23 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J23.lm3 | 31 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J25.lm3 | 9 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J25.lm3 | 10 | `@: out FxSeqAllocate\make(info\arrayType; length(xs))` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J26.lm3 | 10 | `@: info FxSeqInfo\get(values)` | А | нет | pointer record |
| S:patterns/examples/julia_comparison/source/lmx/procedural/J26.lm3 | 14 | `@: out FxSeqAllocate\make(info\arrayType; n)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h01_apply_comparision.md | 24 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h03_capture_comparision.md | 24 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h03_capture_comparision.md | 29 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h03_capture_comparision.md | 30 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h03_capture_comparision.md | 31 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h03_capture_comparision.md | 32 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h06_pipe_comparision.md | 24 | `@: a FxKernel\signature(subject := outer)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h06_pipe_comparision.md | 25 | `@: b FxKernel\signature(subject := inner)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h06_pipe_comparision.md | 28 | `@: contract FxSignatures\make(b\inputTypes; a\resultType)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h06_pipe_comparision.md | 32 | `@: failures FxFailures\union(a\throws; b\throws)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md | 39 | `@: result FxFrameApply\apply(frame)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md | 50 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md | 51 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md | 54 | `@: failures FxFailures\union(info\throws; ("FxLazyCycle"))` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md | 62 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md | 207 | `LMX retains the returned typed record, including void and r…` | Г |  | без указательного контекста: void |
| S:patterns/examples/library_comparisons/h07_evaluation_modes_comparision.md | 213 | `include retry, recursive forcing, void, mixed input, owner …` | Г |  | без указательного контекста: void |
| S:patterns/examples/library_comparisons/h09_iterator_comparision.md | 44 | `@: step FxKernel\attemptAccepted(iteration)` | А | нет | pointer record |
| S:patterns/examples/library_comparisons/h09_iterator_comparision.md | 49 | `@: result FxKernel\attemptAccepted(body)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P06_comparision.md | 66 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P06_comparision.md | 67 | `@: out FxSeqAllocate\make(info\arrayType; length(positions))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P07_comparision.md | 68 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P07_comparision.md | 72 | `@: removed FxSeqAllocate\make(info\arrayType; removedCount)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P07_comparision.md | 73 | `@: staged FxSeqAllocate\make(info\arrayType; newSize)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P08_comparision.md | 72 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P08_comparision.md | 73 | `@: out FxSeqAllocate\make(info\arrayType; length(items))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P08_comparision.md | 76 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P08_comparision.md | 80 | `@: previous FxSeqRead\read(out; j - 1)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P08_comparision.md | 94 | `@: record FxSeqRead\read(out; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P11_comparision.md | 86 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P13_comparision.md | 64 | `@: sizes FxSeqAllocate\make([]@; length(rows))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P13_comparision.md | 67 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P13_comparision.md | 68 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P13_comparision.md | 79 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P13_comparision.md | 80 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P13_comparision.md | 88 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P15_comparision.md | 74 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P15_comparision.md | 75 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P15_comparision.md | 78 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P20_comparision.md | 78 | `@: value FxSeqRead\read(lines; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/P24_comparision.md | 79 | `@: resource Trace\Acquire\open()` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 32 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 35 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 47 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 49 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 53 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 54 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 74 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 77 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 92 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 93 | `@: info FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 96 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 100 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 117 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 118 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 135 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 136 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 151 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 152 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 155 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI01_comparision.md | 156 | `@: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 34 | `@: checked FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 37 | `@: value FxSeqRead\read(indices; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 52 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 54 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 57 | `@: value FxSeqRead\read(source; positions[i])` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 69 | `@: positions FxSeqIndices\check(source; indices)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 81 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 82 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 85 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 99 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 106 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 113 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 114 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 127 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 136 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 143 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI02_comparision.md | 160 | `@: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 30 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 32 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 35 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 55 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 56 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 57 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 71 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 89 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 91 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 95 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 99 | `@: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI03_comparision.md | 176 | `sort: O(n log n) сравнений, O(n) памяти. unique с произволь…` | Г |  | без указательного контекста: универсальн |
| S:patterns/examples/perl_comparison/library_comparisons/PI04_comparision.md | 37 | `@: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI04_comparision.md | 40 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI04_comparision.md | 41 | `@: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI06_comparision.md | 3 | `Acquire без обязательных аргументов, release(resource), act…` | Г |  | без указательного контекста: void |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 28 | `@: validated RxTextBuild\make(source := source; profile := …` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 39 | `@: prepared RxTextBuild\make(source := source\source; profi…` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 79 | `@: info FxSeqInfo\get(source := patterns)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 84 | `@: item FxSeqRead\read(patterns; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 98 | `@: config RxPartsPrepare\prepare(patterns := patterns)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 115 | `@: maximum unbounded` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 183 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 198 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 205 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 212 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 221 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 235 | `@: cursor RxOpen\open(pattern; source; position; 0)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 256 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 257 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 285 | `@: selected RxSelectAt\select(source := state\source; patte…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 315 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 327 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 328 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 340 | `@: found RxWholeMatch\wholeMatch(source := source; pattern …` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 356 | `@: latest RxCaptureLatest\find(result\captures; name)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 368 | `@: latest RxLastCapture\lastCapture(result; name)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 372 | `@: text RxSourceSlice\copyValue(span\prepared; span\begin; …` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 383 | `@: admittedReplacement replacement` | А | да | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 384 | `@: prepared RxPrepareSource\make(source := source)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 385 | `@: ready RxNormalize\make(value := pattern)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 386 | `@: state RxFindStateMake\make(prepared; ready)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 387 | `@: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 389 | `@: selected RxFindNext\step(state := state)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 392 | `@: replacementValue RxReplacementValue\make(admittedReplace…` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 408 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 409 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 410 | `@: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 413 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 416 | `@: text RxSourceSlice\copyValue(prepared; copiedUntil; matc…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 420 | `@: tail RxSourceSlice\copyValue(prepared; copiedUntil; leng…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/PI07_comparision.md | 445 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 16 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 30 | `@: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 32 | `@: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 51 | `@: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 76 | `@: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 156 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 183 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 232 | `@: candidate FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 301 | `@: info FxKernel\signature(contract)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 320 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 325 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 326 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 327 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 328 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 337 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 368 | `@: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 369 | `@: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 370 | `@: inputs FxKernel\signatureData(` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 377 | `@: resultType FxKernel\normalizeType(FxTypeTokens\reference…` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 378 | `@: failures FxCaptureFailures\names()` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 382 | `@: shape FxKernel\signature(constructor)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 386 | `@: outputs FxKernel\signatureData((); resultType; ())` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 430 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 467 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 472 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 477 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 483 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 488 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 509 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 510 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 519 | `@: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 520 | `@: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 524 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 531 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 535 | `@: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 554 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 555 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 567 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 608 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 609 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 631 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 633 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 636 | `@: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 662 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 701 | `@: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 702 | `@: data FxKernel\signatureData(inputs := inputs; result := …` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 738 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 797 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 799 | `@: outcome FxTry\attempt(next; ())` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 846 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 878 | `@: out FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 881 | `@: packed FxApply\apply(transform; FxOne\make(FxSeqRead\rea…` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 917 | `@: out FxSeqAllocate\make([]@; size)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1104 | `@: out FxSeqSlice\slice(text; 0; length(text))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1119 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1170 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1174 | `[]char: text "@: fx_frame FxKernel\\currentCall(node)\n@: f…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1180 | `@: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1181 | `@: escapingEngine FxFailureFilter\without(engineInfo\throws…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1182 | `@: allFailures FxFailures\union(failures; FxStageFailures\n…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1225 | `@: cursor captures` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1259 | `@: captures RxCaptureAdd\add(candidate\captures; state\name…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1534 | `@: found RxCaptureLatest\find(captures; payload\name)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1665 | `@: info FxSeqInfo\get(source := source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx | 1673 | `@: unitInfo FxSeqInfo\get(source := units)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 10 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 13 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 25 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 27 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 31 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 32 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 52 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 55 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 70 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 71 | `@: info FxSeqInfo\get(result)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 74 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 78 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 95 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 96 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 113 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 114 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 129 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 130 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 133 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI01.lmx | 134 | `@: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 12 | `@: checked FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 15 | `@: value FxSeqRead\read(indices; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 30 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 32 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 35 | `@: value FxSeqRead\read(source; positions[i])` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 47 | `@: positions FxSeqIndices\check(source; indices)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 59 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 60 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 63 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 77 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 84 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 91 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 92 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 105 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 114 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 121 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI02.lmx | 138 | `@: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 8 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 10 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 13 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 33 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 34 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 35 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 49 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 67 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 69 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 73 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI03.lmx | 77 | `@: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI04.lmx | 15 | `@: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI04.lmx | 18 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI04.lmx | 19 | `@: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 6 | `@: validated RxTextBuild\make(source := source; profile := …` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 17 | `@: prepared RxTextBuild\make(source := source\source; profi…` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 57 | `@: info FxSeqInfo\get(source := patterns)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 62 | `@: item FxSeqRead\read(patterns; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 76 | `@: config RxPartsPrepare\prepare(patterns := patterns)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 93 | `@: maximum unbounded` | А | нет | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 161 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 176 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 183 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 190 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 199 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 213 | `@: cursor RxOpen\open(pattern; source; position; 0)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 234 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 235 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 263 | `@: selected RxSelectAt\select(source := state\source; patte…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 293 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 305 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 306 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 318 | `@: found RxWholeMatch\wholeMatch(source := source; pattern …` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 334 | `@: latest RxCaptureLatest\find(result\captures; name)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 346 | `@: latest RxLastCapture\lastCapture(result; name)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 350 | `@: text RxSourceSlice\copyValue(span\prepared; span\begin; …` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 361 | `@: admittedReplacement replacement` | А | да | pointer record, второе слово строчное |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 362 | `@: prepared RxPrepareSource\make(source := source)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 363 | `@: ready RxNormalize\make(value := pattern)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 364 | `@: state RxFindStateMake\make(prepared; ready)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 365 | `@: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 367 | `@: selected RxFindNext\step(state := state)` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 370 | `@: replacementValue RxReplacementValue\make(admittedReplace…` | А | да | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 386 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 387 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 388 | `@: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 391 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 394 | `@: text RxSourceSlice\copyValue(prepared; copiedUntil; matc…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 398 | `@: tail RxSourceSlice\copyValue(prepared; copiedUntil; leng…` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/library_comparisons/source/lmx/PI07.lmx | 423 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P06.lm3 | 7 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P06.lm3 | 8 | `@: out FxSeqAllocate\make(info\arrayType; length(positions))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P07.lm3 | 10 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P07.lm3 | 14 | `@: removed FxSeqAllocate\make(info\arrayType; removedCount)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P07.lm3 | 15 | `@: staged FxSeqAllocate\make(info\arrayType; newSize)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P08.lm3 | 7 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P08.lm3 | 8 | `@: out FxSeqAllocate\make(info\arrayType; length(items))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P08.lm3 | 11 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P08.lm3 | 15 | `@: previous FxSeqRead\read(out; j - 1)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P08.lm3 | 29 | `@: record FxSeqRead\read(out; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P11.lm3 | 10 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P13.lm3 | 10 | `@: sizes FxSeqAllocate\make([]@; length(rows))` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P13.lm3 | 13 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P13.lm3 | 14 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P13.lm3 | 25 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P13.lm3 | 26 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P13.lm3 | 34 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P15.lm3 | 20 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P15.lm3 | 21 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P15.lm3 | 24 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P20.lm3 | 25 | `@: value FxSeqRead\read(lines; i)` | А | нет | pointer record |
| S:patterns/examples/perl_comparison/source/lmx/procedural/P24.lm3 | 42 | `@: resource Trace\Acquire\open()` | А | нет | pointer record |
| S:patterns/examples/signatures/arrow_signatures.lm3 | 7 | `reset :: `->`(void)` | Г |  | без указательного контекста: void |
| S:patterns/examples/signatures/arrow_signatures.lm3 | 20 | `change :: @Model -> int void` | Г |  | без указательного контекста: void |
| S:patterns/examples/signatures/arrow_signatures.lm3 | 22 | `writeCell :: @int -> int void` | Г |  | без указательного контекста: void |
| S:patterns/lmx_beauty.ru.md | 160 | `Тот же пример продолжает объяснять замысел языка после сокр…` | Г |  | без указательного контекста: универсальн |
| S:patterns/validation/new_receivers_review_01_04.md | 33 | `/ Группы / 008 / [Onion Architecture](../02_architecture_an…` | Г |  | без указательного контекста: void |
| S:patterns/validation/new_receivers_review_01_04.md | 40 | `/ Группы / 046 / [Anti-Corruption Layer (ACL)](../02_archit…` | В |  | словесное описание без записи |
| S:patterns/validation/new_receivers_review_01_04.md | 54 | `/ Группы / 027 / [Service Layer](../03_domain_and_persisten…` | Г |  | без указательного контекста: void |
| S:patterns/validation/new_receivers_review_01_04.md | 61 | `/ Группы / 096 / [Money value equality — implementation](..…` | В |  | словесное описание без записи |
| S:source-comparison.ru.md | 3 | `**Текущее расширение:** [типы, универсальные последовательн…` | Г |  | без указательного контекста: универсальн |
| S:tools/register_expression_slices_examples.lm2 | 1053 | `fn: os_from_native (c.void@: pointer) char@` | Г |  | без указательного контекста: void |
| S:tools/register_expression_slices_examples.lm2 | 1075 | `c.void@: wpath os_native(path)` | Г |  | без указательного контекста: void |
| P:s2_entry_sites_checklist.md | 17 | `- [x] :2688 `@: LmP0Node main_node 0` -- removed` | А | нет | pointer record в предложении (обратные кавычки) |
| P:s2_entry_sites_checklist.md | 63 | `- [x] :164 `@: int l2_entry_ty 0` -- removed` | А | нет | pointer record в предложении (обратные кавычки) |
| P:s2_entry_sites_checklist.md | 92 | `- [x] :3644 `l2_xfree((cast: (@: void) l2_entry_nm))` -- re…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 94 | `- [x] :3646 `l2_xfree((cast: (@: void) l2_entry_ty))` -- re…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 105 | `- [x] :5491 `memcpy((cast: (@: void) nn), (cast: (@: void) …` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 107 | `- [x] :5494 `memcpy((cast: (@: void) nt), (cast: (@: void) …` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 109 | `- [x] :5497 `l2_xfree((cast: (@: void) l2_entry_nm))` -- re…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 111 | `- [x] :5500 `l2_xfree((cast: (@: void) l2_entry_ty))` -- re…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 167 | `- [x] :16843 `if: fputs(") int\n        @: Lmx l2_entry_uni…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 196 | `- [x] :16999 `if: c.fprintf(l2_out, "        if: lmx_arena_…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 216 | `- [x] :17123 `if: l2_ns_parent[k] < 0 && l2_ns_eternal[k] <…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 217 | `- [x] :17128 `if: l2_ns_parent[k] < 0 && l2_ns_eternal[k] >…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 226 | `- [x] :17171 `if: fputs("        l2_entry_slot[0]: (cast: (…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 228 | `- [x] :17209 `if: l2_nsf_owner[fx] = k && l2_nsf_kind[fx] =…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 229 | `- [x] :17241 `if: c.fprintf(l2_out, "        if: lmx_arena_…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 239 | `- [x] :158 `@: LmP0Structure l2_main_body 0` -- removed` | А | нет | pointer record в предложении (обратные кавычки) |
| P:s2_entry_sites_checklist.md | 577 | `- [x] :188 `@: int l2_loc_ty 0` -- removed` | А | нет | pointer record в предложении (обратные кавычки) |
| P:s2_entry_sites_checklist.md | 584 | `- [x] :3794 `l2_xfree((cast: (@: void) l2_loc_nm))` -- remo…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 586 | `- [x] :3797 `l2_xfree((cast: (@: void) l2_loc_ty))` -- remo…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 599 | `- [x] :3961 `memcpy((cast: (@: void) nn), (cast: (@: void) …` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 601 | `- [x] :3964 `memcpy((cast: (@: void) nt), (cast: (@: void) …` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 603 | `- [x] :3967 `l2_xfree((cast: (@: void) l2_loc_nm))` -- remo…` | А | нет | словесная форма рядом с записью |
| P:s2_entry_sites_checklist.md | 605 | `- [x] :3970 `l2_xfree((cast: (@: void) l2_loc_ty))` -- remo…` | А | нет | словесная форма рядом с записью |
| P:semantics-book.md | 7 | `Каждое правило языка универсально в своей объявленной облас…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 160 | `Проверки возвращают диагностики и используют работающий код…` | В |  | словесное описание без записи |
| P:semantics-book.md | 206 | `Перегрузка обычного значения Array/Structure `sys\descripto…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 263 | `Пустая структура — присутствующее значение с нулём полей. О…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 265 | ``None` — контекстное значение: его представление задаёт ожи…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 347 | `The ordinary Array/Structure value overload `sys\descriptor…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 404 | `An empty Structure is a present value with zero fields. It …` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 538 | `Численная цепочка контрактов: флаг → неотрицательное целое …` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 565 | `The numeric contract chain is flag → nonnegative integer → …` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 640 | `Именованное принимающее место проверяется по общему контрак…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 691 | `Named receiving places use the ordinary admission contract.…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 836 | `Исходная запись строит полный граф записанных форм: объявле…` | А | да | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 953 | `Присваивание обновляет разрешённые места примитивов или пер…` | А | нет | pointer record |
| P:semantics-book.md | 960 | `Место с требованием объявляется собственной формой аргумент…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 968 | `Утверждённые автором префиксные формы — `@Model: p`, `@int:…` | Б | да | pointer record |
| P:semantics-book.md | 972 | `Все конструкторы массива и указателя в TYPE пишутся слева и…` | Б | да | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 974 | `Типизированное объявление ссылки — `@Model: ptr Other`, а `…` | А | да | pointer record |
| P:semantics-book.md | 982 | `Структурное имя — это константное связывание. `Struct1 := S…` | Б | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 1033 | `Пусть `myModel` обозначает существующую Structure, удовлетв…` | Б | да | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 1035 | `Повторное объявление на том же уровне CODE без нового канди…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 1044 | `Ссылка на метод присваивается через `@`, который стоит перв…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 1046 | `Унарное `@ptr` выбирает адрес ячейки переменной ptr, отличн…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 1048 | `Преобразование кандидата и его допуск следуют контракту при…` | А | нет | pointer record |
| P:semantics-book.md | 1135 | `Каждый ресивер уже структурно допустим в Expression. Трансл…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 1154 | `Позиционное требование сигнатуры вызываемого остаётся отдел…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 1282 | `Для неизвестной ссылки, например `@void`, если по доступном…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 1542 | `Метод возвращает своё обычное объявленное значение: `return…` | В |  | словесное описание без записи |
| P:semantics-book.md | 1602 | `Существующее каноническое представление имени и таблица слу…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 1632 | `/ O09 / `@: ptr add` при подходящем методе / Обычная ссылка…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 1781 | ``left := right` записывает уже разрешённое место; неизвестн…` | В |  | словесное описание без записи |
| P:semantics-book.md | 1887 | `Source notation constructs the complete graph of written fo…` | А | да | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 2054 | `An assignment updates resolved primitive or reference-varia…` | А | нет | pointer record |
| P:semantics-book.md | 2061 | `A place with a requirement is declared by the receiver's ow…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 2069 | `The author-approved prefix forms are `@Model: p`, `@int: le…` | Б | да | pointer record |
| P:semantics-book.md | 2073 | `Array and pointer constructors are prefixes in every TYPE p…` | Б | да | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 2075 | `A typed reference declaration is `@Model: ptr Other`, and `…` | А | да | pointer record |
| P:semantics-book.md | 2083 | `A structural name is a constant binding. `Struct1 := Struct…` | Б | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 2134 | `Suppose `myModel` denotes an existing Structure satisfying …` | Б | да | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 2136 | `A repeated declaration at the same CODE level with no new c…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 2145 | `A method reference is assigned through `@`, which comes fir…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 2147 | `Unary `@ptr` selects the address of the variable cell ptr, …` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 2149 | `Candidate conversion and admission follow the receiving con…` | А | нет | pointer record |
| P:semantics-book.md | 2239 | `VALUE, NAME, TYPE, DATA, BODY/RAW and PLACE roles remain di…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 2263 | `A positional callable-signature requirement remains a diffe…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 2389 | `For an unknown reference such as `@void`, if the available …` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 2643 | `The method returns its ordinary declared value: `return: in…` | В |  | словесное описание без записи |
| P:semantics-book.md | 2733 | `/ O09 / `@: ptr add` with a suitable method / An ordinary r…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 3069 | `Сигнатура описывает входы и результат; она не является испо…` | Б | да | pointer record |
| P:semantics-book.md | 3149 | `Подставить другие данные самим вызовом нельзя: для другой к…` | В |  | словесное описание без записи |
| P:semantics-book.md | 3196 | `**Получение ссылки на корень.** Если доступная Structure `c…` | В |  | словесное описание без записи |
| P:semantics-book.md | 3219 | ``::` сохраняет этот объявляющий контракт и в CODE Expressio…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 3268 | `Голова `@SumSignature` задаёт требование сигнатуры; её аргу…` | А | нет | pointer record |
| P:semantics-book.md | 3338 | ``dynamic: x` в настоящем DATA/parent входит в обычное число…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 3481 | `Любая Structure `C` компилируется общим механизмом тела и к…` | В |  | словесное описание без записи |
| P:semantics-book.md | 3633 | `A signature describes inputs and the result; it is not an e…` | Б | да | pointer record |
| P:semantics-book.md | 3713 | `Other data cannot be substituted by the call itself: for an…` | В |  | словесное описание без записи |
| P:semantics-book.md | 3912 | `The head `@SumSignature` supplies the signature requirement…` | А | нет | pointer record |
| P:semantics-book.md | 4283 | `Форма без явно указанного типа — полноценное объявление с в…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 4552 | `Чтение вычисляемого места по голому имени — работа вызова: …` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 4592 | `универсальной упаковки actuals или графового кадра ради орг…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 4626 | `Кадры `data` и `code` не публикуются в граф. Удаляются load…` | В |  | словесное описание без записи |
| P:semantics-book.md | 4923 | `Reading a computed place by a bare name is the work of the …` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 5020 | ``match` выбирает подходящую ветвь по выраженным шаблонам. В…` | В |  | словесное описание без записи |
| P:semantics-book.md | 5260 | `Обычный Array имеет устойчивую идентичность дескриптора. `[…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 5451 | `L3-указатель на элемент массива имеет отличный от сырого L2…` | В |  | словесное описание без записи |
| P:semantics-book.md | 5463 | `Structure и `Array<@>` адресуются одинаково. `S[i]` читает …` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 5528 | `An ordinary Array has a stable descriptor identity. `[]T` o…` | А | нет | pointer record в предложении (обратные кавычки) |
| P:semantics-book.md | 5716 | `An L3 pointer to an Array element has a type distinct from …` | В |  | словесное описание без записи |
| P:semantics-book.md | 5728 | `A Structure and `Array<@>` are addressed identically. `S[i]…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 5798 | ``reduce` и включающий/исключающий `scan` сохраняют свои явн…` | В |  | словесное описание без записи |
| P:semantics-book.md | 5933 | `Ресивер-ссылка может сохранить результат фабрики, например …` | А | нет | pointer record |
| P:semantics-book.md | 6087 | `A reference receiver can retain a factory result, for examp…` | А | нет | pointer record |
| P:semantics-book.md | 6202 | `В namespace `Use` добавляются три корневых константных имен…` | Б | да | pointer record |
| P:semantics-book.md | 6217 | `Аргумент `sys\toLmx(S)` задаёт сохраняемую структуру. Для L…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 6280 | `In the namespace of `Use` three root constant names are add…` | Б | да | pointer record |
| P:semantics-book.md | 6295 | `The argument of `sys\toLmx(S)` selects the saved Structure.…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 6481 | `Маршрут, полномочия, срок жизни и допустимые эффекты предст…` | В |  | словесное описание без записи |
| P:semantics-book.md | 6724 | `Исходный профиль отправляет полный документ LMX методом POS…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 7379 | `Плотный Array сохраняет своё физическое представление, и ег…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 7389 | ``apply` и универсальный API коллекций и контейнеров передаю…` | В |  | словесное описание без записи |
| P:semantics-book.md | 7391 | `Граница общего вызова сохраняет обычные допуск, преобразова…` | В |  | словесное описание без записи |
| P:semantics-book.md | 7450 | `void означает отсутствие результата; `@`, `uninit:@`, null …` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 7476 | `/ `apply` / произвольный вектор записей фактических аргумен…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 7483 | `/ `map` / универсальная последовательность, обычный допуск …` | В |  | словесное описание без записи |
| P:semantics-book.md | 7484 | `/ `filter` / универсальная последовательность; устойчивый о…` | В |  | словесное описание без записи |
| P:semantics-book.md | 7518 | `/ `trace` / произвольная сигнатура, события сохраняют типиз…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 7519 | `/ `contract` / та же сигнатура, pre(args), post(args,result…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 7527 | `/ `list` / вход — универсальная последовательность, неглубо…` | В |  | словесное описание без записи |
| P:semantics-book.md | 7528 | `/ `bind` / bind для универсальной последовательности, без и…` | В |  | словесное описание без записи |
| P:semantics-book.md | 7595 | `Полные текущие имена, сигнатуры, принимающие роли и исходни…` | В |  | словесное описание без записи |
| P:semantics-book.md | 7643 | `Конструктору, которому даны только типы и нет исходного F, …` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 7670 | ``uncurry(curried; contract; failures)` сохраняется. Явный п…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 7674 | `При вызове результата U: сохраняются обычные подготовка акт…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 7683 | `Сгенерированный текст не переразбирается при каждом вызове.…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 7685 | `После семантической приёмки сравниваются прямой F, пустой и…` | Г |  | без указательного контекста: универсальн |
| P:semantics-book.md | 7713 | `/ A20 / Смешанные типы, массив, Structure, callable, void-r…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 7725 | `/ B06 / Окончательный R — callable; отдельно Structure, при…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 7839 | `A dense Array retains its physical representation and must …` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 7865 | `dereference/consumption rules. A procedure result is an exp…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 7982 | `Canonical void denotes no result; `@`, `uninit:@`, null and…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 8033 | `/ `apply` / arbitrary actual record vector; result record i…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 8075 | `/ `trace` / arbitrary signature, events retain typed args/r…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 8076 | `/ `contract` / same signature, pre(args), post(args,result)…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 8368 | `sets the number N of input positions, their full requiremen…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 8395 | `result is returned by R/void; otherwise for every stage i f…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 8399 | `returned by the final R/void, otherwise the actual result b…` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 8475 | `/ A20 / Mixed types, an array, a Structure, a callable, a v…` | Г |  | void в значении C (функция или тип) |
| P:semantics-book.md | 8487 | `/ B06 / The final R is a callable; separately a Structure, …` | Г |  | без указательного контекста: void |
| P:semantics-book.md | 8580 | `[Текущая единая глава](CORE_SEQUENCES_REGEX.ru.md) применяе…` | Г |  | без указательного контекста: универсальн |
| E:retired/src/02_architecture_and_boundaries__015_microkernel_comparision.b02.lm3 | 10 | `@: extension Plugins\twice` | А | нет | pointer record |
| E:retired/src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b01.lm3 | 12 | `private: @: middle FxFrameApply\apply(frame)` | А | нет | pointer record |
| E:retired/src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b01.lm3 | 22 | `private: @: a FxKernel\signature(subject := outer)` | А | нет | pointer record |
| E:retired/src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b01.lm3 | 23 | `private: @: b FxKernel\signature(subject := inner)` | А | нет | pointer record |
| E:retired/src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b01.lm3 | 26 | `private: @: contract FxSignatures\make(b\inputTypes; a\resu…` | А | нет | pointer record |
| E:retired/src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b01.lm3 | 30 | `private: @: failures FxFailures\union(a\throws; b\throws)` | А | нет | pointer record |
| E:retired/src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b02.lm3 | 10 | `private: @: current value` | А | нет | pointer record, второе слово строчное |
| E:retired/src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b02.lm3 | 14 | `private: @: shape FxKernel\signature(stage)` | А | нет | pointer record |
| E:retired/src/02_strategy_comparison.b01.lm3 | 3 | `@: operation twice` | А | нет | pointer record, второе слово строчное |
| E:retired/src/02_strategy_comparison.b01.lm3 | 12 | `@: selected twice` | А | нет | pointer record, второе слово строчное |
| E:retired/src/03_domain_and_persistence__094_find_by_id_implementation_comparision.b01.lm3 | 13 | `private: @: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/03_domain_and_persistence__094_find_by_id_implementation_comparision.b01.lm3 | 14 | `private: @: accepted FxApply\apply(accepts; FxOne\make(valu…` | А | нет | pointer record |
| E:retired/src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b01.lm3 | 18 | `private: @: flag FxApplyPlaces\apply(predicate; frame)` | А | нет | pointer record |
| E:retired/src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b01.lm3 | 32 | `private: @: values FxSeqRecords\make(source := predicates)` | А | нет | pointer record |
| E:retired/src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b01.lm3 | 33 | `private: @: selected contract` | А | нет | pointer record, второе слово строчное |
| E:retired/src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b01.lm3 | 34 | `private: @: integerType FxKernel\normalizeType(FxAllOfTypeT…` | А | нет | pointer record |
| E:retired/src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b01.lm3 | 40 | `private: @: info FxKernel\signature(first)` | А | нет | pointer record |
| E:retired/src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b01.lm3 | 45 | `private: @: shape FxKernel\signature(selected)` | А | нет | pointer record |
| E:retired/src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b01.lm3 | 54 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/03_domain_and_persistence__096_money_value_equality_implementation_comparision.b02.lm3 | 11 | `private: @: a FxProjectValue\get(first; projection)` | А | нет | pointer record |
| E:retired/src/03_domain_and_persistence__096_money_value_equality_implementation_comparision.b02.lm3 | 12 | `private: @: b FxProjectValue\get(second; projection)` | А | нет | pointer record |
| E:retired/src/05_cloud_and_resilience__097_retry_library_implementation_comparision.b01.lm3 | 119 | `private: @: accepted FxApply\apply(job\private\retryOn; FxO…` | А | нет | pointer record |
| E:retired/src/05_cloud_and_resilience__097_retry_library_implementation_comparision.b02.lm3 | 16 | `private: @: result FxApply\apply(operation; arguments)` | А | нет | pointer record |
| E:retired/src/05_cloud_and_resilience__097_retry_library_implementation_comparision.b02.lm3 | 19 | `private: @: retryArgs FxTwo\make(result; (attempt FxRecordO…` | А | нет | pointer record |
| E:retired/src/05_cloud_and_resilience__extended_comparisons__097_retry_library_implementation_generalized_comparision.b01.lm3 | 119 | `private: @: accepted FxApply\apply(job\private\retryOn; FxO…` | А | нет | pointer record |
| E:retired/src/05_observer_comparison.b01.lm3 | 5 | `@: first remember` | А | нет | pointer record, второе слово строчное |
| E:retired/src/05_observer_comparison.b01.lm3 | 6 | `@: second accumulate` | А | нет | pointer record, второе слово строчное |
| E:retired/src/07_command_comparison.b01.lm3 | 2 | `@: command add_two` | А | нет | pointer record, второе слово строчное |
| E:retired/src/08_template_method_comparison.b01.lm3 | 14 | `@: prepare increment` | А | нет | pointer record, второе слово строчное |
| E:retired/src/08_template_method_comparison.b01.lm3 | 15 | `@: finish twice` | А | нет | pointer record, второе слово строчное |
| E:retired/src/09_functional_computation__083_trampoline_comparision.b02.lm3 | 13 | `@: next odd_step` | А | нет | pointer record, второе слово строчное |
| E:retired/src/09_functional_computation__083_trampoline_comparision.b02.lm3 | 18 | `@: next even_step` | А | нет | pointer record, второе слово строчное |
| E:retired/src/09_functional_computation__091_maybe_container_and_bind_implementation_comparision.b01.lm3 | 30 | `private: @: record FxApply\apply(next; FxOne\make(input\val…` | А | нет | pointer record |
| E:retired/src/09_functional_computation__091_maybe_container_and_bind_implementation_comparision.b02.lm3 | 30 | `private: @: record FxApply\apply(next; FxOne\make(input\val…` | А | да | pointer record |
| E:retired/src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b01.lm3 | 21 | `private: @: shape FxKernel\signature(subject := thunk)` | А | нет | pointer record |
| E:retired/src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b01.lm3 | 35 | `private: @: record FxApply\apply(current\next; empty)` | А | нет | pointer record |
| E:retired/src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b02.lm3 | 21 | `private: @: shape FxKernel\signature(subject := thunk)` | А | нет | pointer record |
| E:retired/src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b02.lm3 | 35 | `private: @: record FxApply\apply(current\next; empty)` | А | да | pointer record |
| E:retired/src/09_functional_computation__099_integer_partial_application_implementation_comparision.b01.lm3 | 8 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/09_functional_computation__099_integer_partial_application_implementation_comparision.b01.lm3 | 13 | `private: @: captured FxCapturePrefix\capture(info\inputType…` | А | нет | pointer record |
| E:retired/src/09_functional_computation__099_integer_partial_application_implementation_comparision.b01.lm3 | 14 | `private: @: remaining FxSlice\slice(info\inputTypes; k; n -…` | А | нет | pointer record |
| E:retired/src/09_functional_computation__099_integer_partial_application_implementation_comparision.b01.lm3 | 15 | `private: @: contract FxSignatures\make(remaining; info\resu…` | А | нет | pointer record |
| E:retired/src/09_functional_computation__099_integer_partial_application_implementation_comparision.b01.lm3 | 16 | `private: @: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b02.lm3 | 9 | `private: @: value FxFrameRead\read(frame; 0)` | А | нет | pointer record |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b02.lm3 | 10 | `private: @: captured FxCaptureOne\capture(state\info\inputT…` | А | нет | pointer record |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b02.lm3 | 11 | `private: @: next FxAppend\append(state\prefix; FxOne\make(c…` | А | нет | pointer record |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b03.lm3 | 17 | `private: @: ownInputs FxSlice\slice(inputs; k; count)` | А | нет | pointer record |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b03.lm3 | 19 | `private: @: engine FxForwardEngine\run` | А | нет | pointer record |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b03.lm3 | 25 | `private: @: contract FxSignatures\make(ownInputs; ownResult)` | А | нет | pointer record |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b03.lm3 | 31 | `private: @: policy FxSourcePolicy\make(operation; FxIndices…` | А | нет | pointer record |
| E:retired/src/09_functional_computation__CURRY_ADAPTER_VARIANT.b04.lm3 | 6 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/10_algorithms__100_lower_bound_comparision.b01.lm3 | 15 | `@: item FxSeqRead\read(items; middle)` | А | нет | pointer record |
| E:retired/src/10_algorithms__100_lower_bound_comparision.b01.lm3 | 16 | `@: flag FxApply\apply(less; FxTwo\make(item; needle))` | А | нет | pointer record |
| E:retired/src/10_algorithms__100_lower_bound_comparision.b02.lm3 | 10 | `@: item FxSeqRead\read(items; middle)` | А | нет | pointer record |
| E:retired/src/10_algorithms__100_lower_bound_comparision.b02.lm3 | 11 | `@: flag FxApply\apply(less; FxTwo\make(item; needle))` | А | нет | pointer record |
| E:retired/src/10_algorithms__101_breadth_first_search_comparision.b01.lm3 | 9 | `@: distance AlgorithmArray\make(int[]; n; (-1 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__101_breadth_first_search_comparision.b01.lm3 | 12 | `@: queue FxSeqAllocate\make(int[]; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__101_breadth_first_search_comparision.b04.lm3 | 9 | `@: distance AlgorithmArray\make([]int; n; (-1 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__101_breadth_first_search_comparision.b04.lm3 | 12 | `@: queue FxSeqAllocate\make([]int; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__102_topological_sort_comparision.b01.lm3 | 8 | `@: degree AlgorithmArray\make(int[]; n; (0 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__102_topological_sort_comparision.b01.lm3 | 9 | `@: queue FxSeqAllocate\make(int[]; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__102_topological_sort_comparision.b04.lm3 | 8 | `@: degree AlgorithmArray\make([]int; n; (0 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__102_topological_sort_comparision.b04.lm3 | 9 | `@: queue FxSeqAllocate\make([]int; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__103_union_find_comparision.b01.lm3 | 8 | `@: parent FxSeqAllocate\make(int[]; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__103_union_find_comparision.b01.lm3 | 9 | `@: size AlgorithmArray\make(int[]; n; (1 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__103_union_find_comparision.b01.lm3 | 10 | `@: labels FxSeqAllocate\make(int[]; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__103_union_find_comparision.b04.lm3 | 8 | `@: parent FxSeqAllocate\make([]int; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__103_union_find_comparision.b04.lm3 | 9 | `@: size AlgorithmArray\make([]int; n; (1 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__103_union_find_comparision.b04.lm3 | 10 | `@: labels FxSeqAllocate\make([]int; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__103_union_find_comparision.b06.lm3 | 8 | `@: parent FxSeqAllocate\make([]int; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__103_union_find_comparision.b06.lm3 | 9 | `@: size AlgorithmArray\make([]int; n; (1 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__103_union_find_comparision.b06.lm3 | 10 | `@: labels FxSeqAllocate\make([]int; n)` | А | нет | pointer record |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b01.lm3 | 7 | `@: first FxSeqRead\read(left; i - 1)` | А | нет | pointer record |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b01.lm3 | 8 | `@: second FxSeqRead\read(right; j - 1)` | А | нет | pointer record |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b01.lm3 | 9 | `@: flag FxApply\apply(same; FxTwo\make(first; second))` | А | нет | pointer record |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b02.lm3 | 9 | `@: previous FxSeqAllocate\make(int[]; m + 1)` | А | нет | pointer record |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b02.lm3 | 17 | `@: current FxSeqAllocate\make(int[]; m + 1)` | А | нет | pointer record |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b03.lm3 | 16 | `@: current FxSeqAllocate\make(int[]; length(right) + 1)` | А | нет | pointer record |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b04.lm3 | 9 | `@: previous FxSeqAllocate\make([]int; m + 1)` | А | нет | pointer record |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b04.lm3 | 16 | `@: current FxSeqAllocate\make([]int; m + 1)` | А | нет | pointer record |
| E:retired/src/10_algorithms__104_edit_distance_comparision.b05.lm3 | 16 | `@: current FxSeqAllocate\make([]int; length(right) + 1)` | А | нет | pointer record |
| E:retired/src/10_algorithms__105_dijkstra_comparision.b01.lm3 | 9 | `@: distance AlgorithmArray\make(bigint[]; n; (-1 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__105_dijkstra_comparision.b01.lm3 | 10 | `@: settled AlgorithmArray\make(int[]; n; (0 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__105_dijkstra_comparision.b04.lm3 | 9 | `@: distance AlgorithmArray\make([]bigint; n; (-1 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__105_dijkstra_comparision.b04.lm3 | 10 | `@: settled AlgorithmArray\make([]int; n; (0 record))` | А | нет | pointer record |
| E:retired/src/10_algorithms__examples__lmx__common__array.lm3 | 8 | `@: out FxSeqAllocate\make(arrayType; size)` | А | нет | pointer record |
| E:retired/src/10_state_comparison.b01.lm3 | 10 | `@: state closed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/11_chain_of_responsibility_comparison.b01.lm3 | 3 | `@: first negative` | А | нет | pointer record, второе слово строчное |
| E:retired/src/11_chain_of_responsibility_comparison.b01.lm3 | 4 | `@: second even` | А | нет | pointer record, второе слово строчное |
| E:retired/src/11_state_and_simulation_patterns__106_double_buffer_comparision.b02.lm3 | 7 | `@: state BufferMake\make(cells; steps)` | А | нет | pointer record |
| E:retired/src/11_state_and_simulation_patterns__106_double_buffer_comparision.b03.lm3 | 24 | `@: initial BufferMake\make(cells; steps)` | А | нет | pointer record |
| E:retired/src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b02.lm3 | 7 | `@: state SimulationMake\make(step; deltas)` | А | нет | pointer record |
| E:retired/src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b03.lm3 | 25 | `@: initial SimulationMake\make(step; deltas)` | А | нет | pointer record |
| E:retired/src/13_proxy_comparison.b01.lm3 | 11 | `@: request proxy` | А | нет | pointer record, второе слово строчное |
| E:retired/src/18_bridge_comparison.b01.lm3 | 15 | `@: control basic` | А | нет | pointer record, второе слово строчное |
| E:retired/src/18_bridge_comparison.b01.lm3 | 16 | `@: output radio` | А | нет | pointer record, второе слово строчное |
| E:retired/src/ARROW_EXAMPLES.b13.lm3 | 13 | `Binary@: add Addition\apply` | А | нет | pointer record |
| E:retired/src/LMX_examples_and_analogies.ru.b02.lm3 | 13 | `PairOperation@: selected Candidate\encode` | А | нет | pointer record |
| E:retired/src/LMX_examples_and_analogies.ru.b03.lm3 | 13 | `PairOperation@: selected Candidate\encode` | А | нет | pointer record |
| E:retired/src/LMX_examples_and_analogies.ru.b34.lm3 | 22 | `@: read fixedRead` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_examples_and_analogies.ru.b36.lm3 | 22 | `@: read fixedRead` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b05.lm3 | 14 | `@: selected First` | А | нет | pointer record |
| E:retired/src/LMX_regression_examples.to_fable.en.b10.lm3 | 13 | `PairSignature@: chosen Backend\encode` | А | нет | pointer record |
| E:retired/src/LMX_regression_examples.to_fable.en.b11.lm3 | 12 | `ValueSignature@: chosen Backend\read` | А | нет | pointer record |
| E:retired/src/LMX_regression_examples.to_fable.en.b20.lm3 | 14 | `TransformSignature@: selected Transform\apply` | А | нет | pointer record |
| E:retired/src/LMX_regression_examples.to_fable.en.b20.lm3 | 20 | `TransformSignature@: chosen Transform\apply` | А | нет | pointer record |
| E:retired/src/LMX_regression_examples.to_fable.en.b22.lm3 | 13 | `CoordinateModel@: view Scrambled` | А | нет | pointer record |
| E:retired/src/LMX_regression_examples.to_fable.en.b23.lm3 | 24 | `UnaryNumber@: first Increment\apply` | А | нет | pointer record |
| E:retired/src/LMX_regression_examples.to_fable.en.b23.lm3 | 25 | `UnaryNumber@: second Decrement\apply` | А | нет | pointer record |
| E:retired/src/LMX_regression_examples.to_fable.en.b43.lm3 | 22 | `@: read fixed_read` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b47.lm3 | 3 | `@: operation twice` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b47.lm3 | 12 | `@: operation thrice` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b50.lm3 | 5 | `@: first remember` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b50.lm3 | 6 | `@: second accumulate` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b52.lm3 | 2 | `@: command add_two` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b53.lm3 | 14 | `@: prepare increment` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b53.lm3 | 15 | `@: finish twice` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b55.lm3 | 10 | `@: state closed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b56.lm3 | 3 | `@: first negative` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b56.lm3 | 4 | `@: second even` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b58.lm3 | 14 | `@: request proxy` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b63.lm3 | 15 | `@: control basic` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b63.lm3 | 16 | `@: output radio` | А | нет | pointer record, второе слово строчное |
| E:retired/src/LMX_regression_examples.to_fable.en.b65.lm3 | 37 | `@: first Day\badge()` | А | нет | pointer record |
| E:retired/src/LMX_regression_examples.to_fable.en.b65.lm3 | 38 | `@: second Day\badge()` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__S22_comparision.b01.lm3 | 20 | `@: resource Resource` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 11 | `private: @: result FxSeqAllocate\make(@[]; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 14 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 27 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 29 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 33 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 34 | `private: @: flagRecord FxApply\apply(accepts; FxOne\make(it…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 52 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 57 | `private: @: flags FxSeqAllocate\make(int[]; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 62 | `private: @: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 68 | `private: @: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 73 | `private: @: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 90 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 93 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 112 | `private: @: result FxSeqAllocate\make(@[]; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 115 | `private: @: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b01.lm3 | 116 | `private: @: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 11 | `private: @: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 14 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 27 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 29 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 33 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 34 | `private: @: flagRecord FxApply\apply(accepts; FxOne\make(it…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 52 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 57 | `private: @: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 62 | `private: @: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 68 | `private: @: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 73 | `private: @: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 90 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 93 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 112 | `private: @: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 115 | `private: @: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b02.lm3 | 116 | `private: @: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b01.lm3 | 13 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b01.lm3 | 14 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b01.lm3 | 32 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b01.lm3 | 33 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b01.lm3 | 51 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b01.lm3 | 52 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b02.lm3 | 13 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b02.lm3 | 14 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b02.lm3 | 32 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b02.lm3 | 33 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b02.lm3 | 51 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b02.lm3 | 52 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 9 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 11 | `private: @: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 14 | `private: @: scratch FxSeqAllocate\make(info\arrayType; coun…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 34 | `private: @: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 35 | `private: @: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 36 | `private: @: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 50 | `private: @: previous current` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 69 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 71 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 75 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b01.lm3 | 79 | `private: @: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b01.lm3 | 11 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b01.lm3 | 18 | `private: @: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b01.lm3 | 25 | `private: @: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b01.lm3 | 26 | `private: @: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b01.lm3 | 39 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b01.lm3 | 48 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b01.lm3 | 55 | `private: @: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b02.lm3 | 11 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b02.lm3 | 18 | `private: @: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b02.lm3 | 25 | `private: @: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b02.lm3 | 26 | `private: @: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b02.lm3 | 39 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b02.lm3 | 48 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b02.lm3 | 55 | `private: @: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b01.lm3 | 17 | `private: @: key FxFrameSnapshot\snapshot(frame)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b01.lm3 | 24 | `private: @: value FxFrameApply\apply(frame)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b01.lm3 | 41 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b01.lm3 | 46 | `private: @: contract FxSignatures\make(info\inputTypes; inf…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b01.lm3 | 49 | `private: @: equality FxKernel\signature(subject := sameKey)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b02.lm3 | 17 | `private: @: key FxFrameSnapshot\snapshot(frame)` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b02.lm3 | 24 | `private: @: value FxFrameApply\apply(frame)` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b02.lm3 | 41 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b02.lm3 | 46 | `private: @: contract FxSignatures\make(info\inputTypes; inf…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b02.lm3 | 49 | `private: @: equality FxKernel\signature(subject := sameKey)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 18 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 33 | `private: @: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 35 | `private: @: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 55 | `private: @: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 82 | `private: @: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 166 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 194 | `private: @: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 213 | `private: @: slot FxKernel\frameSlot(frame; index; demand :=…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 225 | `private: @: value FxFrameRead\read(frame; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 235 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 293 | `private: @: info FxKernel\signature(contract)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 309 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 330 | `private: @: inputType FxKernel\normalizeType(typeToken)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 331 | `private: @: noResult FxKernel\normalizeType(void)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 332 | `private: @: inputs FxKernel\signatureData(` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 339 | `private: @: resultType FxKernel\normalizeType(FxTypeTokens\…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 340 | `private: @: failures FxCaptureFailures\names()` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 344 | `private: @: shape FxKernel\signature(constructor)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 348 | `private: @: outputs FxKernel\signatureData((); resultType; …` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 383 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 418 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 419 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 428 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 429 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 433 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 440 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 444 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 498 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 500 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 503 | `private: @: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 533 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 534 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 537 | `private: @: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 550 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 591 | `private: @: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 592 | `private: @: data FxKernel\signatureData(inputs := inputs; r…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 620 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 826 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 880 | `private: @: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 884 | `private: char[]: text "private: @: fx_frame FxKernel\\curre…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 890 | `private: @: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 891 | `private: @: escapingEngine FxFailureFilter\without(engineIn…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 892 | `private: @: allFailures FxFailures\union(failures; FxStageF…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 18 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 33 | `private: @: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 35 | `private: @: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 55 | `private: @: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 82 | `private: @: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 166 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 194 | `private: @: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 213 | `private: @: slot FxKernel\frameSlot(frame; index; demand :=…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 225 | `private: @: value FxFrameRead\read(frame; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 235 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 293 | `private: @: info FxKernel\signature(contract)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 309 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 331 | `private: @: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 332 | `private: @: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 333 | `private: @: inputs FxKernel\signatureData(` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 340 | `private: @: resultType FxKernel\normalizeType(FxTypeTokens\…` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 341 | `private: @: failures FxCaptureFailures\names()` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 345 | `private: @: shape FxKernel\signature(constructor)` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 349 | `private: @: outputs FxKernel\signatureData((); resultType; …` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 384 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 419 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 420 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 429 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 430 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 434 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 441 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 445 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 499 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 501 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 504 | `private: @: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 534 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 535 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 538 | `private: @: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 551 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 592 | `private: @: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 593 | `private: @: data FxKernel\signatureData(inputs := inputs; r…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 621 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 826 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 880 | `private: @: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 884 | `private: []char: text "private: @: fx_frame FxKernel\\curre…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 890 | `private: @: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 891 | `private: @: escapingEngine FxFailureFilter\without(engineIn…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 892 | `private: @: allFailures FxFailures\union(failures; FxStageF…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 18 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 33 | `private: @: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 35 | `private: @: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 55 | `private: @: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 82 | `private: @: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 166 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 194 | `private: @: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 213 | `private: @: slot FxKernel\frameSlot(frame; index; demand :=…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 225 | `private: @: value FxFrameRead\read(frame; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 235 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 293 | `private: @: info FxKernel\signature(contract)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 309 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 331 | `private: @: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 332 | `private: @: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 333 | `private: @: inputs FxKernel\signatureData(` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 340 | `private: @: resultType FxKernel\normalizeType(FxTypeTokens\…` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 341 | `private: @: failures FxCaptureFailures\names()` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 345 | `private: @: shape FxKernel\signature(constructor)` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 349 | `private: @: outputs FxKernel\signatureData((); resultType; …` | А | да | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 382 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 417 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 418 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 427 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 428 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 432 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 439 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 443 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 497 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 499 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 502 | `private: @: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 532 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 533 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 536 | `private: @: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 549 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 590 | `private: @: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 591 | `private: @: data FxKernel\signatureData(inputs := inputs; r…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 619 | `private: @: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 824 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 878 | `private: @: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 882 | `private: []char: text "private: @: fx_frame FxKernel\\curre…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 888 | `private: @: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 889 | `private: @: escapingEngine FxFailureFilter\without(engineIn…` | А | нет | pointer record |
| E:retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 890 | `private: @: allFailures FxFailures\union(failures; FxStageF…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J01_comparision.b01.lm3 | 11 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J03_comparision.b01.lm3 | 6 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J03_comparision.b01.lm3 | 8 | `@: out FxSeqAllocate\make(info\arrayType; n)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J04_comparision.b01.lm3 | 9 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J04_comparision.b01.lm3 | 10 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J17_comparision.b01.lm3 | 7 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J17_comparision.b03.lm3 | 8 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J19_comparision.b01.lm3 | 10 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J19_comparision.b01.lm3 | 15 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J19_comparision.b01.lm3 | 23 | `@: column FxSeqAllocate\make(@[]; length(rows))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J19_comparision.b01.lm3 | 26 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J19_comparision.b03.lm3 | 10 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J19_comparision.b03.lm3 | 14 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J19_comparision.b03.lm3 | 25 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J20_comparision.b01.lm3 | 6 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J20_comparision.b01.lm3 | 7 | `@: out FxSeqAllocate\make(info\arrayType; length(items))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J20_comparision.b01.lm3 | 10 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J20_comparision.b01.lm3 | 14 | `@: previous FxSeqRead\read(out; j - 1)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J21_comparision.b03.lm3 | 12 | `@: part FxSeqRead\read(batches; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J21_comparision.b03.lm3 | 13 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J21_comparision.b03.lm3 | 22 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J21_comparision.b03.lm3 | 23 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J21_comparision.b03.lm3 | 31 | `@: part FxSeqRead\read(batches; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J21_comparision.b03.lm3 | 34 | `@: item FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b01.lm3 | 12 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b01.lm3 | 13 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b01.lm3 | 22 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b01.lm3 | 23 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b01.lm3 | 31 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b03.lm3 | 12 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b03.lm3 | 13 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b03.lm3 | 22 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b03.lm3 | 23 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__J23_comparision.b03.lm3 | 31 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 11 | `private: @: result FxSeqAllocate\make(@[]; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 14 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 27 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 29 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 33 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 34 | `private: @: flagRecord FxApply\apply(accepts; FxOne\make(it…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 55 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 58 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 74 | `private: @: result FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 75 | `private: @: info FxSeqInfo\get(result)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 78 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 82 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 105 | `private: @: result FxSeqAllocate\make(@[]; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 129 | `private: @: result FxSeqAllocate\make(@[]; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 132 | `private: @: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 133 | `private: @: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 146 | `private: @: result FxSeqBind\bind(items := input; next := n…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 159 | `private: @: out FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 160 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 163 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 164 | `private: @: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 189 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 190 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 208 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 209 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 227 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 228 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 247 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 248 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 11 | `private: @: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 14 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 27 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 29 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 33 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 34 | `private: @: flagRecord FxApply\apply(accepts; FxOne\make(it…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 55 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 58 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 74 | `private: @: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 75 | `private: @: info FxSeqInfo\get(result)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 78 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 82 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 105 | `private: @: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 129 | `private: @: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 132 | `private: @: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 133 | `private: @: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 146 | `private: @: result FxSeqBind\bind(items := input; next := n…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 159 | `private: @: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 160 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 163 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 164 | `private: @: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 189 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 190 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 208 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 209 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 227 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 228 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 247 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 248 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 12 | `private: @: out FxSeqAllocate\make(int[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 28 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 54 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 55 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 58 | `private: @: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 69 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 71 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 74 | `private: @: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 87 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 92 | `private: @: flags FxSeqAllocate\make(int[]; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 97 | `private: @: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 103 | `private: @: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 108 | `private: @: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 129 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 130 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 139 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 140 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 144 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 151 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 155 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 170 | `private: @: result FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 173 | `private: @: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 178 | `private: @: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 183 | `private: @: resultInfo FxSeqInfo\get(result)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 188 | `private: @: column FxSeqAllocate\make(@[]; height)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02.lmx | 191 | `private: @: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 12 | `private: @: out FxSeqAllocate\make([]int; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 28 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 54 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 55 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 58 | `private: @: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 69 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 71 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 74 | `private: @: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 87 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 92 | `private: @: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 97 | `private: @: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 103 | `private: @: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 108 | `private: @: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 129 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 130 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 139 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 140 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 144 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 151 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 155 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 170 | `private: @: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 173 | `private: @: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 178 | `private: @: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 183 | `private: @: resultInfo FxSeqInfo\get(result)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 188 | `private: @: column FxSeqAllocate\make([]@; height)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b01.lm3 | 191 | `private: @: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 12 | `private: @: out FxSeqAllocate\make([]int; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 28 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 54 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 55 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 58 | `private: @: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 69 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 71 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 74 | `private: @: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 87 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 92 | `private: @: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 97 | `private: @: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 103 | `private: @: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 108 | `private: @: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 129 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 130 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 139 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 140 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 144 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 151 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 155 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 170 | `private: @: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 173 | `private: @: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 178 | `private: @: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 183 | `private: @: resultInfo FxSeqInfo\get(result)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 188 | `private: @: column FxSeqAllocate\make([]@; height)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI02_comparision.b02.lm3 | 191 | `private: @: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03.lmx | 11 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03.lmx | 18 | `private: @: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03.lmx | 25 | `private: @: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03.lmx | 26 | `private: @: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03.lmx | 39 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03.lmx | 48 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03.lmx | 55 | `private: @: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03.lmx | 73 | `private: @: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03_comparision.b01.lm3 | 11 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03_comparision.b01.lm3 | 18 | `private: @: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03_comparision.b01.lm3 | 25 | `private: @: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03_comparision.b01.lm3 | 26 | `private: @: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03_comparision.b01.lm3 | 39 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03_comparision.b01.lm3 | 48 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03_comparision.b01.lm3 | 55 | `private: @: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI03_comparision.b01.lm3 | 73 | `private: @: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 9 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 11 | `private: @: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 14 | `private: @: scratch FxSeqAllocate\make(info\arrayType; coun…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 34 | `private: @: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 35 | `private: @: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 36 | `private: @: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 51 | `private: @: previous current` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 70 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 72 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 76 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 80 | `private: @: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 107 | `private: @: result FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 110 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 111 | `private: @: key FxProjectValue\get(item; keyOf)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 9 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 11 | `private: @: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 14 | `private: @: scratch FxSeqAllocate\make(info\arrayType; coun…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 34 | `private: @: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 35 | `private: @: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 36 | `private: @: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 50 | `private: @: previous current` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 69 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 71 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 75 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 79 | `private: @: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 106 | `private: @: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 109 | `private: @: item FxSeqRead\read(items; i)` | А | да | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__JI04_comparision.b01.lm3 | 110 | `private: @: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.lmx | 8 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.lmx | 85 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.lmx | 144 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.lmx | 145 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.lmx | 185 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.lmx | 374 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v02.lmx | 8 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v02.lmx | 85 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v02.lmx | 157 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v02.lmx | 158 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v02.lmx | 198 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v02.lmx | 439 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v03.lmx | 8 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v03.lmx | 86 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v03.lmx | 158 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v03.lmx | 159 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v03.lmx | 199 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v03.lmx | 440 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v04.lmx | 8 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v04.lmx | 86 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v04.lmx | 158 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v04.lmx | 159 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v04.lmx | 199 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v04.lmx | 440 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h01_apply_comparision.b01.lm3 | 8 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h06_pipe_comparision.b01.lm3 | 8 | `private: @: a FxKernel\signature(subject := outer)` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h06_pipe_comparision.b01.lm3 | 9 | `private: @: b FxKernel\signature(subject := inner)` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h06_pipe_comparision.b01.lm3 | 12 | `private: @: contract FxSignatures\make(b\inputTypes; a\resu…` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h06_pipe_comparision.b01.lm3 | 16 | `private: @: failures FxFailures\union(a\throws; b\throws)` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h07_evaluation_modes_comparision.b01.lm3 | 23 | `private: @: result FxFrameApply\apply(frame)` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h07_evaluation_modes_comparision.b01.lm3 | 34 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h07_evaluation_modes_comparision.b01.lm3 | 35 | `private: @: contract FxSignatures\make(info\inputTypes; inf…` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h07_evaluation_modes_comparision.b01.lm3 | 38 | `private: @: failures FxFailures\union(info\throws; ("FxLazy…` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h07_evaluation_modes_comparision.b01.lm3 | 46 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h09_iterator_comparision.b01.lm3 | 7 | `private: @: step FxKernel\attemptAccepted(iteration)` | А | нет | pointer record |
| E:retired/src/examples__library_comparisons__h09_iterator_comparision.b01.lm3 | 12 | `private: @: result FxKernel\attemptAccepted(body)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P06_comparision.b01.lm3 | 7 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P06_comparision.b01.lm3 | 8 | `@: out FxSeqAllocate\make(info\arrayType; length(positions))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P06_comparision.b03.lm3 | 6 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P06_comparision.b03.lm3 | 7 | `@: out FxSeqAllocate\make(info\arrayType; length(positions))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P06_comparision.b05.lm3 | 6 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P06_comparision.b05.lm3 | 7 | `@: out FxSeqAllocate\make(info\arrayType; length(positions))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P08_comparision.b01.lm3 | 6 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P08_comparision.b01.lm3 | 7 | `@: out FxSeqAllocate\make(info\arrayType; length(items))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P08_comparision.b01.lm3 | 10 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P08_comparision.b01.lm3 | 14 | `@: previous FxSeqRead\read(out; j - 1)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P11_comparision.b01.lm3 | 10 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b01.lm3 | 12 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b01.lm3 | 13 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b01.lm3 | 22 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b01.lm3 | 23 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b01.lm3 | 31 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b03.lm3 | 10 | `@: sizes FxSeqAllocate\make(@[]; length(rows))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b03.lm3 | 13 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b03.lm3 | 14 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b03.lm3 | 25 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b03.lm3 | 26 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P13_comparision.b03.lm3 | 34 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P15_comparision.b03.lm3 | 26 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P15_comparision.b03.lm3 | 27 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P15_comparision.b03.lm3 | 30 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P20_comparision.b03.lm3 | 31 | `@: value FxSeqRead\read(lines; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P24_comparision.b01.lm3 | 43 | `@: resource Trace\Acquire\open()` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__P24_comparision.b03.lm3 | 42 | `@: resource Trace\Acquire\open()` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 11 | `private: @: result FxSeqAllocate\make(@[]; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 14 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 27 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 29 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 33 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 34 | `private: @: flagRecord FxApply\apply(accepts; FxOne\make(it…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 55 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 58 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 74 | `private: @: result FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 75 | `private: @: info FxSeqInfo\get(result)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 78 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 82 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 100 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 101 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 119 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 120 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 136 | `private: @: out FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 137 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 140 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b01.lm3 | 141 | `private: @: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 11 | `private: @: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 14 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 27 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 29 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 33 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 34 | `private: @: flagRecord FxApply\apply(accepts; FxOne\make(it…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 55 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 58 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 74 | `private: @: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 75 | `private: @: info FxSeqInfo\get(result)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 78 | `private: @: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 82 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 100 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 101 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 119 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 120 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 136 | `private: @: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 137 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 140 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI01_comparision.b02.lm3 | 141 | `private: @: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 13 | `private: @: checked FxSeqAllocate\make(int[]; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 16 | `private: @: value FxSeqRead\read(indices; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 32 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 34 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 37 | `private: @: value FxSeqRead\read(source; positions[i])` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 50 | `private: @: positions FxSeqIndices\check(source; indices)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 63 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 64 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 67 | `private: @: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 82 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 89 | `private: @: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 96 | `private: @: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 97 | `private: @: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 110 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 119 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 126 | `private: @: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 144 | `private: @: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 13 | `private: @: checked FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 16 | `private: @: value FxSeqRead\read(indices; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 32 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 34 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 37 | `private: @: value FxSeqRead\read(source; positions[i])` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 50 | `private: @: positions FxSeqIndices\check(source; indices)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 63 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 64 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 67 | `private: @: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 82 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 89 | `private: @: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 96 | `private: @: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 97 | `private: @: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 110 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 119 | `private: @: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 126 | `private: @: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b02.lm3 | 144 | `private: @: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 9 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 11 | `private: @: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 14 | `private: @: scratch FxSeqAllocate\make(info\arrayType; coun…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 34 | `private: @: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 35 | `private: @: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 36 | `private: @: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 51 | `private: @: previous current` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 70 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 72 | `private: @: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 76 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI03_comparision.b01.lm3 | 80 | `private: @: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI04_comparision.b01.lm3 | 16 | `private: @: result FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI04_comparision.b01.lm3 | 19 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI04_comparision.b01.lm3 | 20 | `private: @: key FxProjectValue\get(item; keyOf)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI04_comparision.b02.lm3 | 16 | `private: @: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI04_comparision.b02.lm3 | 19 | `private: @: item FxSeqRead\read(items; i)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI04_comparision.b02.lm3 | 20 | `private: @: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 7 | `private: @: validated RxTextBuild\make(source := source; pr…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 18 | `private: @: prepared RxTextBuild\make(source := source\sour…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 58 | `private: @: info FxSeqInfo\get(source := patterns)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 63 | `private: @: item FxSeqRead\read(patterns; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 77 | `private: @: config RxPartsPrepare\prepare(patterns := patte…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 95 | `@: maximum unbounded` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 165 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 180 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 187 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 194 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 203 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 218 | `private: @: cursor RxOpen\open(pattern; source; position; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 240 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 241 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 270 | `private: @: selected RxSelectAt\select(source := state\sour…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 300 | `private: @: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 313 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 314 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 327 | `private: @: found RxWholeMatch\wholeMatch(source := source;…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 344 | `private: @: latest RxCaptureLatest\find(result\captures; na…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 357 | `private: @: latest RxLastCapture\lastCapture(result; name)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 361 | `private: @: text RxSourceSlice\copyValue(span\private\prepa…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 373 | `private: @: admittedReplacement replacement` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 374 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 375 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 376 | `private: @: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 377 | `private: @: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 379 | `private: @: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 382 | `private: @: replacementValue RxReplacementValue\make(admitt…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 399 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 400 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 401 | `private: @: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 404 | `private: @: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 407 | `private: @: text RxSourceSlice\copyValue(prepared; copiedUn…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 411 | `private: @: tail RxSourceSlice\copyValue(prepared; copiedUn…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 436 | `private: @: shape FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 7 | `private: @: validated RxTextBuild\make(source := source; pr…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 18 | `private: @: prepared RxTextBuild\make(source := source\sour…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 58 | `private: @: info FxSeqInfo\get(source := patterns)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 63 | `private: @: item FxSeqRead\read(patterns; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 77 | `private: @: config RxPartsPrepare\prepare(patterns := patte…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 95 | `@: maximum unbounded` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 166 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 182 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 189 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 196 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 205 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 220 | `private: @: cursor RxOpen\open(pattern; source; position; 0)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 242 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 243 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 272 | `private: @: selected RxSelectAt\select(source := state\sour…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 302 | `private: @: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 315 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 316 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 329 | `private: @: found RxWholeMatch\wholeMatch(source := source;…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 346 | `private: @: latest RxCaptureLatest\find(result\captures; na…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 359 | `private: @: latest RxLastCapture\lastCapture(result; name)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 363 | `private: @: text RxSourceSlice\copyValue(span\private\prepa…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 375 | `private: @: admittedReplacement replacement` | А | да | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 376 | `private: @: prepared RxPrepareSource\make(source := source)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 377 | `private: @: ready RxNormalize\make(value := pattern)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 378 | `private: @: state RxFindStateMake\make(prepared; ready)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 379 | `private: @: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 381 | `private: @: selected RxFindNext\step(state := state)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 384 | `private: @: replacementValue RxReplacementValue\make(admitt…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 401 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 402 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 403 | `private: @: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 406 | `private: @: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 409 | `private: @: text RxSourceSlice\copyValue(prepared; copiedUn…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 413 | `private: @: tail RxSourceSlice\copyValue(prepared; copiedUn…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b02.lm3 | 438 | `private: @: shape FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 7 | `private: @: validated RxTextBuild\make(source := source; pr…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 18 | `private: @: prepared RxTextBuild\make(source := source\sour…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 58 | `private: @: info FxSeqInfo\get(source := patterns)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 63 | `private: @: item FxSeqRead\read(patterns; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 77 | `private: @: config RxPartsPrepare\prepare(patterns := patte…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 95 | `@: maximum unbounded` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 166 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 182 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 189 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 196 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 205 | `private: @: args RxLogicalArguments\collect(left := left; r…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 220 | `private: @: cursor RxOpen\open(pattern; source; position; 0)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 242 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 243 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 272 | `private: @: selected RxSelectAt\select(source := state\sour…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 302 | `private: @: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 315 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 316 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 329 | `private: @: found RxWholeMatch\wholeMatch(source := source;…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 346 | `private: @: latest RxCaptureLatest\find(result\captures; na…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 359 | `private: @: latest RxLastCapture\lastCapture(result; name)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 363 | `private: @: text RxSourceSlice\copyValue(span\private\prepa…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 375 | `private: @: admittedReplacement replacement` | А | да | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 376 | `private: @: prepared RxPrepareSource\make(source := source)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 377 | `private: @: ready RxNormalize\make(value := pattern)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 378 | `private: @: state RxFindStateMake\make(prepared; ready)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 379 | `private: @: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 381 | `private: @: selected RxFindNext\step(state := state)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 384 | `private: @: replacementValue RxReplacementValue\make(admitt…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 401 | `private: @: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 402 | `private: @: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 403 | `private: @: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 406 | `private: @: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 409 | `private: @: text RxSourceSlice\copyValue(prepared; copiedUn…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 413 | `private: @: tail RxSourceSlice\copyValue(prepared; copiedUn…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b03.lm3 | 438 | `private: @: shape FxKernel\signature(operation)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 18 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 61 | `private: @: candidate FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 144 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 184 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 189 | `private: @: flags FxSeqAllocate\make(int[]; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 194 | `private: @: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 200 | `private: @: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 205 | `private: @: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 226 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 227 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 236 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 237 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 241 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 248 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 252 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 265 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 307 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 308 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 348 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 402 | `private: @: out FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 404 | `private: @: outcome FxTry\attempt(next; ())` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 423 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 441 | `private: @: out FxSeqAllocate\make(@[]; size)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 622 | `private: @: out FxSeqSlice\slice(text; 0; length(text))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 638 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 720 | `private: @: cursor captures` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 755 | `private: @: captures RxCaptureAdd\add(candidate\captures; s…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 1044 | `private: @: found RxCaptureLatest\find(captures; payload\na…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 1183 | `private: @: info FxSeqInfo\get(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 1191 | `private: @: unitInfo FxSeqInfo\get(source := units)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 18 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 61 | `private: @: candidate FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 148 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 188 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 193 | `private: @: flags FxSeqAllocate\make(int[]; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 198 | `private: @: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 204 | `private: @: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 209 | `private: @: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 230 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 231 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 240 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 241 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 245 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 252 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 256 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 276 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 277 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 289 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 331 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 332 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 355 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 357 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 360 | `private: @: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 388 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 442 | `private: @: out FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 444 | `private: @: outcome FxTry\attempt(next; ())` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 494 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 528 | `private: @: out FxSeqAllocate\make(@[]; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 531 | `private: @: packed FxApply\apply(transform; FxOne\make(FxSe…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 532 | `private: FxMaybe@: answer packed` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 569 | `private: @: out FxSeqAllocate\make(@[]; size)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 759 | `private: @: out FxSeqSlice\slice(text; 0; length(text))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 775 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 857 | `private: @: cursor captures` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 892 | `private: @: captures RxCaptureAdd\add(candidate\captures; s…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 1181 | `private: @: found RxCaptureLatest\find(captures; payload\na…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 1320 | `private: @: info FxSeqInfo\get(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 1328 | `private: @: unitInfo FxSeqInfo\get(source := units)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 18 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 61 | `private: @: candidate FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 148 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 188 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 193 | `private: @: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 198 | `private: @: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 204 | `private: @: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 209 | `private: @: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 230 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 231 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 240 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 241 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 245 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 252 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 256 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 276 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 277 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 289 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 331 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 332 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 355 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 357 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 360 | `private: @: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 388 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 442 | `private: @: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 444 | `private: @: outcome FxTry\attempt(next; ())` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 494 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 528 | `private: @: out FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 531 | `private: @: packed FxApply\apply(transform; FxOne\make(FxSe…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 569 | `private: @: out FxSeqAllocate\make([]@; size)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 759 | `private: @: out FxSeqSlice\slice(text; 0; length(text))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 775 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 857 | `private: @: cursor captures` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 892 | `private: @: captures RxCaptureAdd\add(candidate\captures; s…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 1181 | `private: @: found RxCaptureLatest\find(captures; payload\na…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 1320 | `private: @: info FxSeqInfo\get(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 1328 | `private: @: unitInfo FxSeqInfo\get(source := units)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 18 | `private: @: outcome FxTry\attempt(operation := operation; a…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 61 | `private: @: candidate FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 148 | `private: @: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 188 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 193 | `private: @: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 198 | `private: @: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 204 | `private: @: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 209 | `private: @: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 230 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 231 | `private: @: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 240 | `private: @: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 241 | `private: @: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 245 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 252 | `private: @: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 256 | `private: @: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 276 | `private: @: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 277 | `private: @: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 289 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 331 | `private: @: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 332 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 355 | `private: @: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 357 | `private: @: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 360 | `private: @: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 388 | `private: @: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 442 | `private: @: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 444 | `private: @: outcome FxTry\attempt(next; ())` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 494 | `private: @: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 528 | `private: @: out FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 531 | `private: @: packed FxApply\apply(transform; FxOne\make(FxSe…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 569 | `private: @: out FxSeqAllocate\make([]@; size)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 759 | `private: @: out FxSeqSlice\slice(text; 0; length(text))` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 775 | `private: @: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 857 | `private: @: cursor captures` | А | нет | pointer record, второе слово строчное |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 892 | `private: @: captures RxCaptureAdd\add(candidate\captures; s…` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 1181 | `private: @: found RxCaptureLatest\find(captures; payload\na…` | А | да | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 1320 | `private: @: info FxSeqInfo\get(source := source)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 1328 | `private: @: unitInfo FxSeqInfo\get(source := units)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__source__lmx__procedural__P15.lm3 | 20 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__source__lmx__procedural__P15.lm3 | 21 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__source__lmx__procedural__P15.lm3 | 24 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:retired/src/examples__perl_comparison__source__lmx__procedural__P20.lm3 | 25 | `@: value FxSeqRead\read(lines; i)` | А | нет | pointer record |
| E:retired/src/examples__signatures__arrow_signatures.lm3 | 7 | `reset :: `->`(void)` | Г |  | без указательного контекста: void |
| E:retired/src/examples__signatures__arrow_signatures.lm3 | 20 | `change :: Model@ -> int void` | Г |  | без указательного контекста: void |
| E:retired/src/examples__signatures__arrow_signatures.lm3 | 22 | `writeCell :: int@ -> int void` | Г |  | без указательного контекста: void |
| E:src/01_ui_and_navigation__001_mvc_comparision.b01.lm3 | 7 | `@: model Model` | А | нет | pointer record |
| E:src/01_ui_and_navigation__001_mvc_comparision.b01.lm3 | 13 | `@: model Model` | А | нет | pointer record |
| E:src/01_ui_and_navigation__002_mvp_comparision.b01.lm3 | 11 | `@: model Model` | А | нет | pointer record |
| E:src/01_ui_and_navigation__002_mvp_comparision.b01.lm3 | 12 | `@: view Screen` | А | нет | pointer record |
| E:src/01_ui_and_navigation__003_mvvm_comparision.b01.lm3 | 10 | `@: changed Screen\show` | А | нет | pointer record |
| E:src/02_architecture_and_boundaries__014_blackboard_comparision.b01.lm3 | 7 | `@: board Board` | А | нет | pointer record |
| E:src/02_architecture_and_boundaries__015_microkernel_comparision.b01.lm3 | 10 | `@: extension Plugins\twice` | А | нет | pointer record |
| E:src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b03.lm3 | 9 | `@: current value` | А | нет | pointer record, второе слово строчное |
| E:src/02_architecture_and_boundaries__093_pipe_implementation_comparision.b03.lm3 | 13 | `@: shape FxKernel\signature(stage)` | А | нет | pointer record |
| E:src/02_architecture_and_boundaries__extended_comparisons__093_pipe_implementation_generalized_comparision.b01.lm3 | 11 | `@: middle FxFrameApply\apply(frame)` | А | нет | pointer record |
| E:src/02_architecture_and_boundaries__extended_comparisons__093_pipe_implementation_generalized_comparision.b01.lm3 | 20 | `@: a FxKernel\signature(subject := outer)` | А | нет | pointer record |
| E:src/02_architecture_and_boundaries__extended_comparisons__093_pipe_implementation_generalized_comparision.b01.lm3 | 21 | `@: b FxKernel\signature(subject := inner)` | А | нет | pointer record |
| E:src/02_architecture_and_boundaries__extended_comparisons__093_pipe_implementation_generalized_comparision.b01.lm3 | 24 | `@: contract FxSignatures\make(b\inputTypes; a\resultType)` | А | нет | pointer record |
| E:src/02_architecture_and_boundaries__extended_comparisons__093_pipe_implementation_generalized_comparision.b01.lm3 | 28 | `@: failures FxFailures\union(a\throws; b\throws)` | А | нет | pointer record |
| E:src/02_strategy_comparison.b02.lm3 | 3 | `@: operation twice` | А | нет | pointer record, второе слово строчное |
| E:src/02_strategy_comparison.b02.lm3 | 12 | `@: selected twice` | А | нет | pointer record, второе слово строчное |
| E:src/03_domain_and_persistence__094_find_by_id_implementation_comparision.b02.lm3 | 12 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/03_domain_and_persistence__094_find_by_id_implementation_comparision.b02.lm3 | 13 | `@: accepted FxApply\apply(accepts; FxOne\make(value))` | А | нет | pointer record |
| E:src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b02.lm3 | 17 | `@: flag FxApplyPlaces\apply(predicate; frame)` | А | нет | pointer record |
| E:src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b02.lm3 | 30 | `@: values FxSeqRecords\make(source := predicates)` | А | нет | pointer record |
| E:src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b02.lm3 | 31 | `@: selected contract` | А | нет | pointer record, второе слово строчное |
| E:src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b02.lm3 | 32 | `@: integerType FxKernel\normalizeType(FxAllOfTypeToken\inte…` | А | нет | pointer record |
| E:src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b02.lm3 | 38 | `@: info FxKernel\signature(first)` | А | нет | pointer record |
| E:src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b02.lm3 | 43 | `@: shape FxKernel\signature(selected)` | А | нет | pointer record |
| E:src/03_domain_and_persistence__095_specification_combinator_implementation_comparision.b02.lm3 | 52 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:src/03_domain_and_persistence__096_money_value_equality_implementation_comparision.b03.lm3 | 10 | `@: a FxProjectValue\get(first; projection)` | А | нет | pointer record |
| E:src/03_domain_and_persistence__096_money_value_equality_implementation_comparision.b03.lm3 | 11 | `@: b FxProjectValue\get(second; projection)` | А | нет | pointer record |
| E:src/03_domain_and_persistence__examples__lmx__032_value_object.lm3 | 16 | `@: money MoneyLibrary\immutable\Money` | А | нет | pointer record |
| E:src/03_factory_method_node_prototype_comparison.b01.lm3 | 16 | `@: product Product` | А | нет | pointer record |
| E:src/05_cloud_and_resilience__097_retry_library_implementation_comparision.b03.lm3 | 15 | `@: result FxApply\apply(operation; arguments)` | А | нет | pointer record |
| E:src/05_cloud_and_resilience__097_retry_library_implementation_comparision.b03.lm3 | 18 | `@: retryArgs FxTwo\make(result; (attempt FxRecordOperands\r…` | А | нет | pointer record |
| E:src/05_cloud_and_resilience__extended_comparisons__097_retry_library_implementation_generalized_comparision.b02.lm3 | 118 | `@: accepted FxApply\apply(job\retryOn; FxOne\make(FxRecords…` | А | нет | pointer record |
| E:src/05_observer_comparison.b02.lm3 | 5 | `@: first remember` | А | нет | pointer record, второе слово строчное |
| E:src/05_observer_comparison.b02.lm3 | 6 | `@: second accumulate` | А | нет | pointer record, второе слово строчное |
| E:src/06_async_and_messages__058_thread_pool_comparision.b01.lm3 | 7 | `@: selected worker0` | А | нет | pointer record, второе слово строчное |
| E:src/06_async_and_messages__090_map_reduce_comparision.b02.lm3 | 7 | `@: reducer even` | А | нет | pointer record, второе слово строчное |
| E:src/07_command_comparison.b02.lm3 | 6 | `@: command add_two` | А | нет | pointer record, второе слово строчное |
| E:src/08_objects_and_composition__073_service_locator_comparision.b01.lm3 | 17 | `@: locator Locator` | А | нет | pointer record |
| E:src/08_objects_and_composition__074_null_object_comparision.b01.lm3 | 8 | `@: log Silent\write` | А | нет | pointer record |
| E:src/08_objects_and_composition__075_object_pool_comparision.b02.lm3 | 5 | `@: free Resource` | А | нет | pointer record |
| E:src/08_objects_and_composition__075_object_pool_comparision.b02.lm3 | 20 | `@: first Pool\take()` | А | нет | pointer record |
| E:src/08_objects_and_composition__075_object_pool_comparision.b02.lm3 | 21 | `@: busy Pool\take()` | А | нет | pointer record |
| E:src/08_objects_and_composition__075_object_pool_comparision.b02.lm3 | 23 | `@: again Pool\take()` | А | нет | pointer record |
| E:src/08_objects_and_composition__076_simple_factory_comparision.b01.lm3 | 18 | `@: a Factory\create(kind := 0)` | А | нет | pointer record |
| E:src/08_objects_and_composition__076_simple_factory_comparision.b01.lm3 | 19 | `@: b Factory\create(kind := 1)` | А | нет | pointer record |
| E:src/08_objects_and_composition__077_multiton_comparision.b01.lm3 | 20 | `@: a Registry\get(key := 0)` | А | нет | pointer record |
| E:src/08_objects_and_composition__077_multiton_comparision.b01.lm3 | 21 | `@: b Registry\get(key := 0)` | А | нет | pointer record |
| E:src/08_objects_and_composition__077_multiton_comparision.b01.lm3 | 22 | `@: c Registry\get(key := 1)` | А | нет | pointer record |
| E:src/08_objects_and_composition__080_type_object_comparision.b01.lm3 | 5 | `@: kind TypeData` | А | нет | pointer record |
| E:src/08_objects_and_composition__080_type_object_comparision.b01.lm3 | 8 | `@: kind TypeData` | А | нет | pointer record |
| E:src/08_objects_and_composition__081_extension_object_comparision.b01.lm3 | 13 | `@: target Host` | А | нет | pointer record |
| E:src/08_objects_and_composition__081_extension_object_comparision.b01.lm3 | 22 | `@: report Host\query()` | А | нет | pointer record |
| E:src/09_functional_computation__085_currying_comparision.b01.lm3 | 31 | `@: add5 Curry\capture(Addition\apply; 5)` | А | нет | pointer record |
| E:src/09_functional_computation__085_currying_comparision.b01.lm3 | 32 | `@: add100 Curry\capture(Addition\apply; 100)` | А | нет | pointer record |
| E:src/09_functional_computation__091_maybe_container_and_bind_implementation_comparision.b03.lm3 | 29 | `@: record FxApply\apply(next; FxOne\make(input\value))` | А | да | pointer record |
| E:src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b03.lm3 | 21 | `@: shape FxKernel\signature(subject := thunk)` | А | нет | pointer record |
| E:src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b03.lm3 | 35 | `@: record FxApply\apply(current\next; empty)` | А | да | pointer record |
| E:src/09_functional_computation__099_integer_partial_application_implementation_comparision.b03.lm3 | 7 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/09_functional_computation__099_integer_partial_application_implementation_comparision.b03.lm3 | 12 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| E:src/09_functional_computation__099_integer_partial_application_implementation_comparision.b03.lm3 | 13 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| E:src/09_functional_computation__099_integer_partial_application_implementation_comparision.b03.lm3 | 14 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| E:src/09_functional_computation__099_integer_partial_application_implementation_comparision.b03.lm3 | 15 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b05.lm3 | 8 | `@: value FxFrameRead\read(frame; 0)` | А | нет | pointer record |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b05.lm3 | 9 | `@: captured FxCaptureOne\capture(state\info\inputTypes[k]; …` | А | нет | pointer record |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b05.lm3 | 10 | `@: next FxAppend\append(state\prefix; FxOne\make(captured))` | А | нет | pointer record |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b06.lm3 | 16 | `@: ownInputs FxSlice\slice(inputs; k; count)` | А | нет | pointer record |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b06.lm3 | 18 | `@: engine FxForwardEngine\run` | А | нет | pointer record |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b06.lm3 | 24 | `@: contract FxSignatures\make(ownInputs; ownResult)` | А | нет | pointer record |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b06.lm3 | 30 | `@: policy FxSourcePolicy\make(operation; FxIndices\make(k; …` | А | нет | pointer record |
| E:src/09_functional_computation__CURRY_ADAPTER_VARIANT.b07.lm3 | 6 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/10_algorithms__100_lower_bound_comparision.b03.lm3 | 14 | `@: item FxSeqRead\read(items; middle)` | А | нет | pointer record |
| E:src/10_algorithms__100_lower_bound_comparision.b03.lm3 | 15 | `@: flag FxApply\apply(less; FxTwo\make(item; needle))` | А | нет | pointer record |
| E:src/10_algorithms__100_lower_bound_comparision.b04.lm3 | 13 | `@: item FxSeqRead\read(items; middle)` | А | нет | pointer record |
| E:src/10_algorithms__100_lower_bound_comparision.b04.lm3 | 14 | `@: flag FxApply\apply(less; FxTwo\make(item; needle))` | А | нет | pointer record |
| E:src/10_algorithms__104_edit_distance_comparision.b06.lm3 | 28 | `@: first FxSeqRead\read(state\left; state\i - 1)` | А | нет | pointer record |
| E:src/10_algorithms__104_edit_distance_comparision.b06.lm3 | 29 | `@: second FxSeqRead\read(state\right; j - 1)` | А | нет | pointer record |
| E:src/10_algorithms__104_edit_distance_comparision.b06.lm3 | 30 | `@: flag FxApply\apply(state\same; FxTwo\make(first; second))` | А | нет | pointer record |
| E:src/10_algorithms__104_edit_distance_comparision.b07.lm3 | 8 | `@: state EditPrepare\make(left; right; same)` | А | нет | pointer record |
| E:src/10_algorithms__104_edit_distance_comparision.b08.lm3 | 32 | `@: state EditPrepare\make(left; right; same)` | А | нет | pointer record |
| E:src/10_algorithms__README.b01.lm3 | 8 | `@: out FxSeqAllocate\make(arrayType; size)` | А | нет | pointer record |
| E:src/10_algorithms__examples__lmx__procedural__100_lower_bound.lm3 | 4 | `@: lowerBound FxLowerBound\lowerBound` | А | нет | pointer record |
| E:src/11_chain_of_responsibility_comparison.b02.lm3 | 3 | `@: first negative` | А | нет | pointer record, второе слово строчное |
| E:src/11_chain_of_responsibility_comparison.b02.lm3 | 4 | `@: second even` | А | нет | pointer record, второе слово строчное |
| E:src/11_state_and_simulation_patterns__106_double_buffer_comparision.b05.lm3 | 7 | `@: state BufferMake\make(cells; steps)` | А | нет | pointer record |
| E:src/11_state_and_simulation_patterns__106_double_buffer_comparision.b06.lm3 | 24 | `@: initial BufferMake\make(cells; steps)` | А | нет | pointer record |
| E:src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b05.lm3 | 7 | `@: state SimulationMake\make(step; deltas)` | А | нет | pointer record |
| E:src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b06.lm3 | 25 | `@: initial SimulationMake\make(step; deltas)` | А | нет | pointer record |
| E:src/13_proxy_comparison.b02.lm3 | 11 | `@: request proxy` | А | нет | pointer record, второе слово строчное |
| E:src/18_bridge_comparison.b02.lm3 | 15 | `@: control basic` | А | нет | pointer record, второе слово строчное |
| E:src/18_bridge_comparison.b02.lm3 | 16 | `@: output radio` | А | нет | pointer record, второе слово строчное |
| E:src/19_singleton_comparison.b01.lm3 | 10 | `@: first Settings\get()` | А | нет | pointer record |
| E:src/19_singleton_comparison.b01.lm3 | 11 | `@: second Settings\get()` | А | нет | pointer record |
| E:src/LMX_Fn_Receivers__API.b04.lm3 | 3 | `@: procedure `->`(int; void)` | Г |  | без указательного контекста: void |
| E:src/LMX_examples_and_analogies.ru.b01.lm3 | 12 | `@: chosen Arithmetic\twice` | А | нет | pointer record |
| E:src/LMX_examples_and_analogies.ru.b06.lm3 | 31 | `@: add5 Curry\capture(Addition\add; 5)` | А | нет | pointer record |
| E:src/LMX_examples_and_analogies.ru.b06.lm3 | 32 | `@: add100 Curry\capture(Addition\add; 100)` | А | нет | pointer record |
| E:src/LMX_examples_and_analogies.ru.b20.lm3 | 5 | `@: left SharedValue` | А | нет | pointer record |
| E:src/LMX_examples_and_analogies.ru.b20.lm3 | 6 | `@: right SharedValue` | А | нет | pointer record |
| E:src/LMX_examples_and_analogies.ru.b24.lm3 | 11 | `@: same Slots` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b09.lm3 | 9 | `@: alias Original\read` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b103.lm3 | 3 | `@: operation twice` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b103.lm3 | 12 | `@: operation thrice` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b104.lm3 | 5 | `@: first remember` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b104.lm3 | 6 | `@: second accumulate` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b106.lm3 | 6 | `@: command add_two` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b109.lm3 | 2 | `@: current Gate\closed` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b110.lm3 | 3 | `@: first negative` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b110.lm3 | 4 | `@: second even` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b111.lm3 | 14 | `@: request proxy` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b113.lm3 | 15 | `@: control basic` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b113.lm3 | 16 | `@: output radio` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b114.lm3 | 37 | `@: first Day\badge()` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b114.lm3 | 38 | `@: second Day\badge()` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b13.lm3 | 14 | `@: object Model` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b33.lm3 | 8 | `@: selected next` | А | нет | pointer record, второе слово строчное |
| E:src/LMX_regression_examples.to_fable.en.b48.lm3 | 16 | `@: product Packet` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b64.lm3 | 10 | `@: first Configuration\get()` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b64.lm3 | 11 | `@: second Configuration\get()` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b74.lm3 | 20 | `@: plus5 AdderFactory\create(5)` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b74.lm3 | 21 | `@: plus9 AdderFactory\create(9)` | А | нет | pointer record |
| E:src/LMX_regression_examples.to_fable.en.b99.lm3 | 16 | `dynamic: @: selected First` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__S10_comparision.b02.lm3 | 21 | `@: add5 MakeAdder\make(5)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__S22_comparision.b03.lm3 | 21 | `@: resource Resource` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 10 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 13 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 25 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 27 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 31 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 32 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 49 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 54 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 59 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 65 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 70 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 86 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 89 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 107 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 110 | `@: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI01_comparision.b03.lm3 | 111 | `@: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b03.lm3 | 12 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b03.lm3 | 13 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b03.lm3 | 30 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b03.lm3 | 31 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b03.lm3 | 48 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b03.lm3 | 49 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 8 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 10 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 13 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 33 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 34 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 35 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 49 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 67 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 69 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 73 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI03_comparision.b02.lm3 | 77 | `@: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b03.lm3 | 10 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b03.lm3 | 17 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b03.lm3 | 24 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b03.lm3 | 25 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b03.lm3 | 38 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b03.lm3 | 47 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI04_comparision.b03.lm3 | 54 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b03.lm3 | 16 | `@: key FxFrameSnapshot\snapshot(frame)` | А | да | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b03.lm3 | 23 | `@: value FxFrameApply\apply(frame)` | А | да | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b03.lm3 | 39 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b03.lm3 | 44 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b03.lm3 | 47 | `@: equality FxKernel\signature(subject := sameKey)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 16 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 30 | `@: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 32 | `@: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 51 | `@: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 76 | `@: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 156 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 183 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 201 | `@: slot FxKernel\frameSlot(frame; index; demand := 1)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 213 | `@: value FxFrameRead\read(frame; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 223 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 280 | `@: info FxKernel\signature(contract)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 295 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 315 | `@: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 316 | `@: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 317 | `@: inputs FxKernel\signatureData(` | А | да | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 324 | `@: resultType FxKernel\normalizeType(FxTypeTokens\reference…` | А | да | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 325 | `@: failures FxCaptureFailures\names()` | А | да | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 329 | `@: shape FxKernel\signature(constructor)` | А | да | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 333 | `@: outputs FxKernel\signatureData((); resultType; ())` | А | да | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 364 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 398 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 399 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 408 | `@: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 409 | `@: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 413 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 420 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 424 | `@: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 477 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 479 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 482 | `@: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 510 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 511 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 514 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 526 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 565 | `@: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 566 | `@: data FxKernel\signatureData(inputs := inputs; result := …` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 592 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 796 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 847 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 851 | `[]char: text "@: fx_frame FxKernel\\currentCall(node)\n@: f…` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 857 | `@: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 858 | `@: escapingEngine FxFailureFilter\without(engineInfo\throws…` | А | нет | pointer record |
| E:src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 859 | `@: allFailures FxFailures\union(failures; FxStageFailures\n…` | А | нет | pointer record |
| E:src/examples__julia_comparison__J01_comparision.b03.lm3 | 11 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J02_comparision.b01.lm3 | 9 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J02_comparision.b01.lm3 | 10 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J03_comparision.b03.lm3 | 6 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J03_comparision.b03.lm3 | 7 | `@: out FxSeqAllocate\make(info\arrayType; length(xs))` | А | нет | pointer record |
| E:src/examples__julia_comparison__J03_comparision.b03.lm3 | 12 | `@: item FxSeqRead\read(xs; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J04_comparision.b03.lm3 | 9 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J04_comparision.b03.lm3 | 10 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J17_comparision.b05.lm3 | 8 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J18_comparision.b01.lm3 | 10 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J18_comparision.b01.lm3 | 14 | `@: removed FxSeqAllocate\make(info\arrayType; removedCount)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J18_comparision.b01.lm3 | 15 | `@: staged FxSeqAllocate\make(info\arrayType; newSize)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J19_comparision.b05.lm3 | 10 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J19_comparision.b05.lm3 | 14 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J19_comparision.b05.lm3 | 25 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J20_comparision.b03.lm3 | 7 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J20_comparision.b03.lm3 | 8 | `@: out FxSeqAllocate\make(info\arrayType; length(items))` | А | нет | pointer record |
| E:src/examples__julia_comparison__J20_comparision.b03.lm3 | 11 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J20_comparision.b03.lm3 | 15 | `@: previous FxSeqRead\read(out; j - 1)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J21_comparision.b05.lm3 | 12 | `@: part FxSeqRead\read(batches; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J21_comparision.b05.lm3 | 13 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J21_comparision.b05.lm3 | 22 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J21_comparision.b05.lm3 | 23 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J21_comparision.b05.lm3 | 31 | `@: part FxSeqRead\read(batches; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J21_comparision.b05.lm3 | 34 | `@: item FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J23_comparision.b05.lm3 | 12 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J23_comparision.b05.lm3 | 13 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J23_comparision.b05.lm3 | 22 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J23_comparision.b05.lm3 | 23 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J23_comparision.b05.lm3 | 31 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J25_comparision.b01.lm3 | 9 | `@: info FxSeqInfo\get(xs)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J25_comparision.b01.lm3 | 10 | `@: out FxSeqAllocate\make(info\arrayType; length(xs))` | А | нет | pointer record |
| E:src/examples__julia_comparison__J26_comparision.b01.lm3 | 10 | `@: info FxSeqInfo\get(values)` | А | нет | pointer record |
| E:src/examples__julia_comparison__J26_comparision.b01.lm3 | 14 | `@: out FxSeqAllocate\make(info\arrayType; n)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 10 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 13 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 25 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 27 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 31 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 32 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 52 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 55 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 70 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 71 | `@: info FxSeqInfo\get(result)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 74 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 78 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 100 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 123 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 126 | `@: leftValue FxSeqRead\read(first; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 127 | `@: rightValue FxSeqRead\read(second; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 139 | `@: result FxSeqBind\bind(items := input; next := next)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 151 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 152 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 155 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 156 | `@: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 180 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 181 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 198 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 199 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 216 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 217 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 235 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 236 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 11 | `@: out FxSeqAllocate\make([]int; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 27 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 52 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 53 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 56 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 67 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 69 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 72 | `@: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 84 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 89 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 94 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 100 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 105 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 126 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 127 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 136 | `@: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 137 | `@: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 141 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 148 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 152 | `@: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 167 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 170 | `@: first FxSeqRead\read(rows; 0)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 175 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 180 | `@: resultInfo FxSeqInfo\get(result)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 185 | `@: column FxSeqAllocate\make([]@; height)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI02_comparision.b03.lm3 | 188 | `@: row FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI03_comparision.b02.lm3 | 10 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI03_comparision.b02.lm3 | 17 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI03_comparision.b02.lm3 | 24 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI03_comparision.b02.lm3 | 25 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI03_comparision.b02.lm3 | 38 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI03_comparision.b02.lm3 | 47 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI03_comparision.b02.lm3 | 54 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI03_comparision.b02.lm3 | 71 | `@: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 8 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 10 | `@: current FxSeqSlice\slice(items; 0; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 13 | `@: scratch FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 33 | `@: a FxSeqRead\read(current; left)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 34 | `@: b FxSeqRead\read(current; right)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 35 | `@: answer FxApply\apply(compare; FxTwo\make(a; b))` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 49 | `@: previous current` | А | нет | pointer record, второе слово строчное |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 67 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 69 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 73 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 77 | `@: previous FxSeqRead\read(result; j)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 103 | `@: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 106 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__JI04_comparision.b02.lm3 | 107 | `@: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 16 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 30 | `@: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 32 | `@: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 51 | `@: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 76 | `@: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 156 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 183 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 248 | `@: info FxKernel\signature(contract)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 263 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 268 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 269 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 270 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 271 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 280 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 311 | `@: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 312 | `@: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 313 | `@: inputs FxKernel\signatureData(` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 320 | `@: resultType FxKernel\normalizeType(FxTypeTokens\reference…` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 321 | `@: failures FxCaptureFailures\names()` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 325 | `@: shape FxKernel\signature(constructor)` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 329 | `@: outputs FxKernel\signatureData((); resultType; ())` | А | да | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 362 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 431 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 432 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 469 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 508 | `@: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 509 | `@: data FxKernel\signatureData(inputs := inputs; result := …` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 535 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 787 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 838 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 842 | `[]char: text "@: fx_frame FxKernel\\currentCall(node)\n@: f…` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 848 | `@: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 849 | `@: escapingEngine FxFailureFilter\without(engineInfo\throws…` | А | нет | pointer record |
| E:src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 850 | `@: allFailures FxFailures\union(failures; FxStageFailures\n…` | А | нет | pointer record |
| E:src/examples__library_comparisons__h01_apply_comparision.b02.lm3 | 7 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| E:src/examples__library_comparisons__h06_pipe_comparision.b02.lm3 | 7 | `@: a FxKernel\signature(subject := outer)` | А | нет | pointer record |
| E:src/examples__library_comparisons__h06_pipe_comparision.b02.lm3 | 8 | `@: b FxKernel\signature(subject := inner)` | А | нет | pointer record |
| E:src/examples__library_comparisons__h06_pipe_comparision.b02.lm3 | 11 | `@: contract FxSignatures\make(b\inputTypes; a\resultType)` | А | нет | pointer record |
| E:src/examples__library_comparisons__h06_pipe_comparision.b02.lm3 | 15 | `@: failures FxFailures\union(a\throws; b\throws)` | А | нет | pointer record |
| E:src/examples__library_comparisons__h07_evaluation_modes_comparision.b02.lm3 | 22 | `@: result FxFrameApply\apply(frame)` | А | нет | pointer record |
| E:src/examples__library_comparisons__h07_evaluation_modes_comparision.b02.lm3 | 33 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/examples__library_comparisons__h07_evaluation_modes_comparision.b02.lm3 | 34 | `@: contract FxSignatures\make(info\inputTypes; info\resultT…` | А | нет | pointer record |
| E:src/examples__library_comparisons__h07_evaluation_modes_comparision.b02.lm3 | 37 | `@: failures FxFailures\union(info\throws; ("FxLazyCycle"))` | А | нет | pointer record |
| E:src/examples__library_comparisons__h07_evaluation_modes_comparision.b02.lm3 | 45 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/examples__library_comparisons__h09_iterator_comparision.b02.lm3 | 7 | `@: step FxKernel\attemptAccepted(iteration)` | А | нет | pointer record |
| E:src/examples__library_comparisons__h09_iterator_comparision.b02.lm3 | 12 | `@: result FxKernel\attemptAccepted(body)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P06_comparision.b07.lm3 | 7 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P06_comparision.b07.lm3 | 8 | `@: out FxSeqAllocate\make(info\arrayType; length(positions))` | А | нет | pointer record |
| E:src/examples__perl_comparison__P07_comparision.b01.lm3 | 10 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P07_comparision.b01.lm3 | 14 | `@: removed FxSeqAllocate\make(info\arrayType; removedCount)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P07_comparision.b01.lm3 | 15 | `@: staged FxSeqAllocate\make(info\arrayType; newSize)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P08_comparision.b03.lm3 | 7 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P08_comparision.b03.lm3 | 8 | `@: out FxSeqAllocate\make(info\arrayType; length(items))` | А | нет | pointer record |
| E:src/examples__perl_comparison__P08_comparision.b03.lm3 | 11 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P08_comparision.b03.lm3 | 15 | `@: previous FxSeqRead\read(out; j - 1)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P08_comparision.b03.lm3 | 29 | `@: record FxSeqRead\read(out; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P11_comparision.b03.lm3 | 10 | `@: held FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P13_comparision.b05.lm3 | 10 | `@: sizes FxSeqAllocate\make([]@; length(rows))` | А | нет | pointer record |
| E:src/examples__perl_comparison__P13_comparision.b05.lm3 | 13 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P13_comparision.b05.lm3 | 14 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P13_comparision.b05.lm3 | 25 | `@: out FxSeqAllocate\make(kind; 0)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P13_comparision.b05.lm3 | 26 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P13_comparision.b05.lm3 | 34 | `@: part FxSeqRead\read(rows; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P15_comparision.b05.lm3 | 26 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P15_comparision.b05.lm3 | 27 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P15_comparision.b05.lm3 | 30 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P20_comparision.b05.lm3 | 31 | `@: value FxSeqRead\read(lines; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__P24_comparision.b05.lm3 | 42 | `@: resource Trace\Acquire\open()` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 10 | `@: result FxSeqAllocate\make([]@; count)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 13 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 25 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 27 | `@: result FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 31 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 32 | `@: flagRecord FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 52 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 55 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 70 | `@: result FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 71 | `@: info FxSeqInfo\get(result)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 74 | `@: accumulator seed` | А | нет | pointer record, второе слово строчное |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 78 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 95 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 96 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 113 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 114 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 129 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 130 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 133 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI01_comparision.b03.lm3 | 134 | `@: part FxApply\apply(next; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 12 | `@: checked FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 15 | `@: value FxSeqRead\read(indices; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 30 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 32 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 35 | `@: value FxSeqRead\read(source; positions[i])` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 47 | `@: positions FxSeqIndices\check(source; indices)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 59 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 60 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 63 | `@: value FxSeqRead\read(source; begin + i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 77 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 84 | `@: stage FxSeqAllocate\make(info\arrayType; added)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 91 | `@: sourceValue FxSeqRead\read(values; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 92 | `@: ready FxSeqAdmit\admit(target; sourceValue)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 105 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 114 | `@: value FxSeqRead\read(target; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 121 | `@: value FxSeqRead\read(stage; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI02_comparision.b03.lm3 | 138 | `@: removed FxSeqSlice\slice(target; begin; end)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI04_comparision.b03.lm3 | 15 | `@: result FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI04_comparision.b03.lm3 | 18 | `@: item FxSeqRead\read(items; i)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI04_comparision.b03.lm3 | 19 | `@: key FxProjectValue\get(item; keyOf)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 6 | `@: validated RxTextBuild\make(source := source; profile := …` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 17 | `@: prepared RxTextBuild\make(source := source\source; profi…` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 57 | `@: info FxSeqInfo\get(source := patterns)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 62 | `@: item FxSeqRead\read(patterns; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 76 | `@: config RxPartsPrepare\prepare(patterns := patterns)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 93 | `@: maximum unbounded` | А | нет | pointer record, второе слово строчное |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 161 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 176 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 183 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 190 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 199 | `@: args RxLogicalArguments\collect(left := left; right := r…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 213 | `@: cursor RxOpen\open(pattern; source; position; 0)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 234 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 235 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 263 | `@: selected RxSelectAt\select(source := state\source; patte…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 293 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 305 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 306 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 318 | `@: found RxWholeMatch\wholeMatch(source := source; pattern …` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 334 | `@: latest RxCaptureLatest\find(result\captures; name)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 346 | `@: latest RxLastCapture\lastCapture(result; name)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 350 | `@: text RxSourceSlice\copyValue(span\prepared; span\begin; …` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 361 | `@: admittedReplacement replacement` | А | да | pointer record, второе слово строчное |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 362 | `@: prepared RxPrepareSource\make(source := source)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 363 | `@: ready RxNormalize\make(value := pattern)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 364 | `@: state RxFindStateMake\make(prepared; ready)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 365 | `@: out RxSourceSlice\copyValue(prepared; 0; 0)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 367 | `@: selected RxFindNext\step(state := state)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 370 | `@: replacementValue RxReplacementValue\make(admittedReplace…` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 386 | `@: prepared RxPrepareSource\make(source := source)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 387 | `@: ready RxNormalize\make(value := pattern)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 388 | `@: state RxFindStateMake\make(prepared; ready)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 391 | `@: selected RxFindNext\step(state := state)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 394 | `@: text RxSourceSlice\copyValue(prepared; copiedUntil; matc…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 398 | `@: tail RxSourceSlice\copyValue(prepared; copiedUntil; leng…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__PI07_comparision.b04.lm3 | 423 | `@: shape FxKernel\signature(operation)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 16 | `@: outcome FxTry\attempt(operation := operation; args := ar…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 30 | `@: shape FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 32 | `@: selectedPolicy policy` | А | нет | pointer record, второе слово строчное |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 51 | `@: receiver FxRecordAdapter\make(requirement)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 76 | `@: out FxSeqConcat\concat(parts := (first; second))` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 156 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 183 | `@: outcome FxFrameAttempt\attempt(frame)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 232 | `@: candidate FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 301 | `@: info FxKernel\signature(contract)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 320 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 325 | `@: captured FxCapturePrefix\capture(info\inputTypes; prefix)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 326 | `@: remaining FxSlice\slice(info\inputTypes; k; n - k)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 327 | `@: contract FxSignatures\make(remaining; info\resultType)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 328 | `@: policy FxPrefixPolicy\make(operation; captured)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 337 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 368 | `@: inputType FxKernel\normalizeType(typeToken)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 369 | `@: noResult FxKernel\normalizeType(void)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 370 | `@: inputs FxKernel\signatureData(` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 377 | `@: resultType FxKernel\normalizeType(FxTypeTokens\reference…` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 378 | `@: failures FxCaptureFailures\names()` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 382 | `@: shape FxKernel\signature(constructor)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 386 | `@: outputs FxKernel\signatureData((); resultType; ())` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 430 | `@: info FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 467 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 472 | `@: flags FxSeqAllocate\make([]int; count)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 477 | `@: value FxSeqRead\read(mask; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 483 | `@: out FxSeqAllocate\make(info\arrayType; accepted)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 488 | `@: value FxSeqRead\read(source; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 509 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 510 | `@: info FxSeqInfo\get(part)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 519 | `@: out FxSeqAllocate\make(arrayType; 0)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 520 | `@: outInfo FxSeqInfo\get(out)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 524 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 531 | `@: part FxSeqRead\read(parts; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 535 | `@: value FxSeqRead\read(part; j)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 554 | `@: item FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 555 | `@: value FxApply\apply(accepts; FxOne\make(item))` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 567 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 608 | `@: info FxSeqInfo\get(target)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 609 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 631 | `@: info FxSeqInfo\get(source)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 633 | `@: out FxSeqAllocate\make(info\arrayType; count)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 636 | `@: value FxSeqRead\read(source; count - 1 - i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 662 | `@: ready FxSeqAdmit\admit(target; value)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 701 | `@: labels FxLabels\labels(length(inputs))` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 702 | `@: data FxKernel\signatureData(inputs := inputs; result := …` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 738 | `@: info FxKernel\signature(operation)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 797 | `@: out FxSeqAllocate\make([]@; 0)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 799 | `@: outcome FxTry\attempt(next; ())` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 846 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 878 | `@: out FxSeqAllocate\make([]@; 0)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 881 | `@: packed FxApply\apply(transform; FxOne\make(FxSeqRead\rea…` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 917 | `@: out FxSeqAllocate\make([]@; size)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1104 | `@: out FxSeqSlice\slice(text; 0; length(text))` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1119 | `@: info FxKernel\signature(subject := operation)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1170 | `@: info FxKernel\signature(subject := contract)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1174 | `[]char: text "@: fx_frame FxKernel\\currentCall(node)\n@: f…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1180 | `@: engineInfo FxKernel\signature(subject := engine)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1181 | `@: escapingEngine FxFailureFilter\without(engineInfo\throws…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1182 | `@: allFailures FxFailures\union(failures; FxStageFailures\n…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1225 | `@: cursor captures` | А | нет | pointer record, второе слово строчное |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1259 | `@: captures RxCaptureAdd\add(candidate\captures; state\name…` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1534 | `@: found RxCaptureLatest\find(captures; payload\name)` | А | да | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1665 | `@: info FxSeqInfo\get(source := source)` | А | нет | pointer record |
| E:src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 1673 | `@: unitInfo FxSeqInfo\get(source := units)` | А | нет | pointer record |
| E:src/examples__perl_comparison__source__lmx__procedural__P15.v02.lm3 | 20 | `@: info FxSeqInfo\get(items)` | А | нет | pointer record |
| E:src/examples__perl_comparison__source__lmx__procedural__P15.v02.lm3 | 21 | `@: out FxSeqAllocate\make(info\arrayType; 0)` | А | нет | pointer record |
| E:src/examples__perl_comparison__source__lmx__procedural__P15.v02.lm3 | 24 | `@: value FxSeqRead\read(items; i)` | А | нет | pointer record |
| E:src/examples__perl_comparison__source__lmx__procedural__P20.v02.lm3 | 25 | `@: value FxSeqRead\read(lines; i)` | А | нет | pointer record |
| E:src/examples__signatures__arrow_signatures.v02.lm3 | 7 | `reset :: `->`(void)` | Г |  | без указательного контекста: void |
| E:src/examples__signatures__arrow_signatures.v02.lm3 | 20 | `change :: @Model -> int void` | Г |  | без указательного контекста: void |
| E:src/examples__signatures__arrow_signatures.v02.lm3 | 22 | `writeCell :: @int -> int void` | Г |  | без указательного контекста: void |

## Просмотрено

Каталоги и расширения: docs/spec/ (*.md, *.lm2, *.lm3, *.lmx); provenance/ (*.md); tests/doc_examples/ (все файлы);
READ.ME. Исключено: LMX_blog/, docs/tasks/, папки history (tests/doc_examples/history/*.json, 2 файла), имена с archive
(docs/spec/ARCHIVE_MANIFEST.json не входит по расширению).
Исключено при отборе файлов: archive name — 1, extension — 932, history folder — 23, outside scope — 49185.
Файлов в области поиска: 2031; с местами: 632.

Команды (git, рабочее дерево, отслеживаемые файлы):

```
git ls-files            # список файлов
python -I -B dev/docs_pointer_wording/haiku/build_catalog.py   # классы и таблица
git grep -n -E '@: [A-Za-z_][A-Za-z0-9_]* [A-Z][A-Za-z0-9_]*' -- docs/spec provenance tests/doc_examples READ.ME
```
