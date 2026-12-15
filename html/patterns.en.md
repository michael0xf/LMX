# Comparative examples of design pattern implementations in LMX

A **design pattern** is a way to solve a problem that recurs in different programs. For example, how can one change reach several interested parties? In Observer the sender calls the subscribed methods. Each receiver decides how to respond.

Start with the problem and the result. Then compare where each language keeps the data and how control passes between participants. The tables compare the sizes of the listings shown. The 23 basic patterns are followed by 112 examples in 11 groups.

[Summary of 135 comparisons](../docs/spec/patterns/STATISTICS_2026-11-22.md) · [99 scenarios for Haskell, Julia, Perl and Common Lisp](../docs/spec/comparision/README.md) · [Language tables](../docs/spec/comparision/STATISTICS.md) (in Russian)

## Basic patterns

Comparison tables: [01–09](../docs/spec/patterns/LMX_Comparison_2026-11-20.en.md) · [10–18](../docs/spec/patterns/LMX_Comparison_10-18.en.md) · [19–23](../docs/spec/patterns/LMX_Comparison_19-23.en.md).

- [01. Iterator](../docs/spec/patterns/01_iterator_comparison.en.md)
- [02. Strategy](../docs/spec/patterns/02_strategy_comparison.en.md)
- [03. Factory](../docs/spec/patterns/03_factory_method_node_prototype_comparison.en.md)
- [04. Adapter](../docs/spec/patterns/04_adapter_comparison.en.md)
- [05. Observer](../docs/spec/patterns/05_observer_comparison.en.md)
- [06. Decorator](../docs/spec/patterns/06_decorator_comparison.en.md)
- [07. Command](../docs/spec/patterns/07_command_comparison.en.md)
- [08. Template Method](../docs/spec/patterns/08_template_method_comparison.en.md)
- [09. Visitor](../docs/spec/patterns/09_visitor_comparison.en.md)
- [10. State](../docs/spec/patterns/10_state_comparison.en.md)
- [11. Chain of Responsibility](../docs/spec/patterns/11_chain_of_responsibility_comparison.en.md)
- [12. Composite](../docs/spec/patterns/12_composite_comparison.en.md)
- [13. Proxy](../docs/spec/patterns/13_proxy_comparison.en.md)
- [14. Facade](../docs/spec/patterns/14_facade_comparison.en.md)
- [15. Builder](../docs/spec/patterns/15_builder_comparison.en.md)
- [16. Prototype](../docs/spec/patterns/16_prototype_comparison.en.md)
- [17. Memento](../docs/spec/patterns/17_memento_comparison.en.md)
- [18. Bridge](../docs/spec/patterns/18_bridge_comparison.en.md)
- [19. Singleton](../docs/spec/patterns/19_singleton_comparison.en.md)
- [20. Abstract Factory](../docs/spec/patterns/20_abstract_factory_comparison.en.md)
- [21. Flyweight](../docs/spec/patterns/21_flyweight_comparison.en.md)
- [22. Mediator](../docs/spec/patterns/22_mediator_comparison.en.md)
- [23. Interpreter](../docs/spec/patterns/23_interpreter_comparison.en.md)

## 01. UI and navigation

When a user changes a value on screen, who updates the data and who refreshes the view? In these approaches the **Model** holds data and the rules for changing it, while the **View** presents it to the user. **MVC** gives a Controller responsibility for handling input. In **MVP**, a Presenter coordinates the Model and View. **MVVM** exposes a ViewModel: state and actions to which the View binds. Follow one action through these three arrangements.

[Comparison table](../docs/spec/patterns/01_ui_and_navigation/LMX_Comparison_01_ui_and_navigation.en.md)

- [001. MVC (Model-View-Controller)](../docs/spec/patterns/01_ui_and_navigation/001_mvc_comparision.en.md)
- [002. MVP (Model-View-Presenter)](../docs/spec/patterns/01_ui_and_navigation/002_mvp_comparision.en.md)
- [003. MVVM (Model-View-ViewModel)](../docs/spec/patterns/01_ui_and_navigation/003_mvvm_comparision.en.md)
- [004. Flux / Redux](../docs/spec/patterns/01_ui_and_navigation/004_flux_redux_comparision.en.md)
- [035. Front Controller](../docs/spec/patterns/01_ui_and_navigation/035_front_controller_comparision.en.md)
- [036. Page Controller](../docs/spec/patterns/01_ui_and_navigation/036_page_controller_comparision.en.md)
- [037. Application Controller](../docs/spec/patterns/01_ui_and_navigation/037_application_controller_comparision.en.md)

## 02. Architecture and boundaries

Follow a request through the application. Which parts must change if you replace the data source or the user interface?

[Comparison table](../docs/spec/patterns/02_architecture_and_boundaries/LMX_Comparison_02_architecture_and_boundaries.en.md)

- [005. Layered Architecture](../docs/spec/patterns/02_architecture_and_boundaries/005_layered_architecture_comparision.en.md)
- [006. Hexagonal Architecture (Ports and Adapters)](../docs/spec/patterns/02_architecture_and_boundaries/006_hexagonal_architecture_comparision.en.md)
- [007. Clean Architecture](../docs/spec/patterns/02_architecture_and_boundaries/007_clean_architecture_comparision.en.md)
- [008. Onion Architecture](../docs/spec/patterns/02_architecture_and_boundaries/008_onion_architecture_comparision.en.md)
- [009. Microservices](../docs/spec/patterns/02_architecture_and_boundaries/009_microservices_comparision.en.md)
- [010. Event-Driven Architecture](../docs/spec/patterns/02_architecture_and_boundaries/010_event_driven_architecture_comparision.en.md)
- [013. Pipe and Filter](../docs/spec/patterns/02_architecture_and_boundaries/013_pipe_and_filter_comparision.en.md)
- [014. Blackboard](../docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.en.md)
- [015. Microkernel / Plug-in](../docs/spec/patterns/02_architecture_and_boundaries/015_microkernel_comparision.en.md)
- [046. Anti-Corruption Layer (ACL)](../docs/spec/patterns/02_architecture_and_boundaries/046_anti_corruption_layer_comparision.en.md)
- [047. Strangler Fig](../docs/spec/patterns/02_architecture_and_boundaries/047_strangler_fig_comparision.en.md)
- [093. Pipe — implementation](../docs/spec/patterns/02_architecture_and_boundaries/093_pipe_implementation_comparision.en.md)

## 03. Domain and persistence

An object and a database row can have different shapes. Find the conversion between them and the point at which changes reach storage.

[Comparison table](../docs/spec/patterns/03_domain_and_persistence/LMX_Comparison_03_domain_and_persistence.en.md)

- [016. Repository](../docs/spec/patterns/03_domain_and_persistence/016_repository_comparision.en.md)
- [017. Unit of Work](../docs/spec/patterns/03_domain_and_persistence/017_unit_of_work_comparision.en.md)
- [018. Data Mapper](../docs/spec/patterns/03_domain_and_persistence/018_data_mapper_comparision.en.md)
- [019. Active Record](../docs/spec/patterns/03_domain_and_persistence/019_active_record_comparision.en.md)
- [020. Table Data Gateway](../docs/spec/patterns/03_domain_and_persistence/020_table_data_gateway_comparision.en.md)
- [021. Row Data Gateway](../docs/spec/patterns/03_domain_and_persistence/021_row_data_gateway_comparision.en.md)
- [022. DAO — Data Access Object](../docs/spec/patterns/03_domain_and_persistence/022_dao_comparision.en.md)
- [023. DTO — Data Transfer Object](../docs/spec/patterns/03_domain_and_persistence/023_dto_comparision.en.md)
- [024. Domain Model](../docs/spec/patterns/03_domain_and_persistence/024_domain_model_comparision.en.md)
- [025. Transaction Script](../docs/spec/patterns/03_domain_and_persistence/025_transaction_script_comparision.en.md)
- [026. Table Module](../docs/spec/patterns/03_domain_and_persistence/026_table_module_comparision.en.md)
- [027. Service Layer](../docs/spec/patterns/03_domain_and_persistence/027_service_layer_comparision.en.md)
- [028. Identity Map](../docs/spec/patterns/03_domain_and_persistence/028_identity_map_comparision.en.md)
- [029. Lazy Load](../docs/spec/patterns/03_domain_and_persistence/029_lazy_load_comparision.en.md)
- [030. Query Object](../docs/spec/patterns/03_domain_and_persistence/030_query_object_comparision.en.md)
- [031. Specification](../docs/spec/patterns/03_domain_and_persistence/031_specification_comparision.en.md)
- [032. Value Object](../docs/spec/patterns/03_domain_and_persistence/032_value_object_comparision.en.md)
- [033. Optimistic Offline Lock](../docs/spec/patterns/03_domain_and_persistence/033_optimistic_offline_lock_comparision.en.md)
- [034. Pessimistic Offline Lock](../docs/spec/patterns/03_domain_and_persistence/034_pessimistic_offline_lock_comparision.en.md)
- [094. FindById — implementation](../docs/spec/patterns/03_domain_and_persistence/094_find_by_id_implementation_comparision.en.md)
- [095. Specification combinator — implementation](../docs/spec/patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.en.md)
- [096. Money value equality — implementation](../docs/spec/patterns/03_domain_and_persistence/096_money_value_equality_implementation_comparision.en.md)

## 04. Events and consistency

What happens if an event arrives twice or a write completes before a message is sent? These examples coordinate changes across several places.

[Comparison table](../docs/spec/patterns/04_events_and_consistency/LMX_Comparison_04_events_and_consistency.en.md)

- [011. CQRS](../docs/spec/patterns/04_events_and_consistency/011_cqrs_comparision.en.md)
- [012. Event Sourcing](../docs/spec/patterns/04_events_and_consistency/012_event_sourcing_comparision.en.md)
- [041. Saga](../docs/spec/patterns/04_events_and_consistency/041_saga_comparision.en.md)
- [048. Transactional Outbox](../docs/spec/patterns/04_events_and_consistency/048_transactional_outbox_comparision.en.md)
- [050. Materialized View](../docs/spec/patterns/04_events_and_consistency/050_materialized_view_comparision.en.md)
- [051. Sharding](../docs/spec/patterns/04_events_and_consistency/051_sharding_comparision.en.md)
- [055. Leader Election](../docs/spec/patterns/04_events_and_consistency/055_leader_election_comparision.en.md)
- [057. Claim Check](../docs/spec/patterns/04_events_and_consistency/057_claim_check_comparision.en.md)
- [086. Idempotent Consumer / Transactional Inbox](../docs/spec/patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.en.md)

## 05. Cloud and resilience

A temporary failure may justify retrying a request. Compare it with overload, when another attempt only lengthens the queue.

[Comparison table](../docs/spec/patterns/05_cloud_and_resilience/LMX_Comparison_05_cloud_and_resilience.en.md)

- [038. Circuit Breaker](../docs/spec/patterns/05_cloud_and_resilience/038_circuit_breaker_comparision.en.md)
- [039. Retry](../docs/spec/patterns/05_cloud_and_resilience/039_retry_comparision.en.md)
- [040. Bulkhead](../docs/spec/patterns/05_cloud_and_resilience/040_bulkhead_comparision.en.md)
- [042. API Gateway](../docs/spec/patterns/05_cloud_and_resilience/042_api_gateway_comparision.en.md)
- [043. Backends for Frontends](../docs/spec/patterns/05_cloud_and_resilience/043_backends_for_frontends_comparision.en.md)
- [044. Sidecar](../docs/spec/patterns/05_cloud_and_resilience/044_sidecar_comparision.en.md)
- [045. Ambassador](../docs/spec/patterns/05_cloud_and_resilience/045_ambassador_comparision.en.md)
- [049. Cache-Aside](../docs/spec/patterns/05_cloud_and_resilience/049_cache_aside_comparision.en.md)
- [052. Throttling](../docs/spec/patterns/05_cloud_and_resilience/052_throttling_comparision.en.md)
- [053. Queue-Based Load Leveling](../docs/spec/patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.en.md)
- [054. Competing Consumers](../docs/spec/patterns/05_cloud_and_resilience/054_competing_consumers_comparision.en.md)
- [056. Health Endpoint Monitoring](../docs/spec/patterns/05_cloud_and_resilience/056_health_endpoint_monitoring_comparision.en.md)
- [087. Backpressure](../docs/spec/patterns/05_cloud_and_resilience/087_backpressure_comparision.en.md)
- [097. Retry Library — Implementation](../docs/spec/patterns/05_cloud_and_resilience/097_retry_library_implementation_comparision.en.md)

## 06. Asynchrony and messages

Submitting work and receiving its result happen at different times. Trace who holds the work, who performs it and how the result gets back.

[Comparison table](../docs/spec/patterns/06_async_and_messages/LMX_Comparison_06_async_and_messages.en.md)

- [058. Thread Pool](../docs/spec/patterns/06_async_and_messages/058_thread_pool_comparision.en.md)
- [059. Producer-Consumer](../docs/spec/patterns/06_async_and_messages/059_producer_consumer_comparision.en.md)
- [060. Actor Model](../docs/spec/patterns/06_async_and_messages/060_actor_model_comparision.en.md)
- [061. Active Object](../docs/spec/patterns/06_async_and_messages/061_active_object_comparision.en.md)
- [062. Reactor](../docs/spec/patterns/06_async_and_messages/062_reactor_comparision.en.md)
- [063. Proactor](../docs/spec/patterns/06_async_and_messages/063_proactor_comparision.en.md)
- [064. Future / Promise](../docs/spec/patterns/06_async_and_messages/064_future_promise_comparision.en.md)
- [071. Half-Sync / Half-Async](../docs/spec/patterns/06_async_and_messages/071_half_sync_half_async_comparision.en.md)
- [088. Structured Concurrency](../docs/spec/patterns/06_async_and_messages/088_structured_concurrency_comparision.en.md)
- [089. Supervision Tree](../docs/spec/patterns/06_async_and_messages/089_supervision_tree_comparision.en.md)
- [090. MapReduce](../docs/spec/patterns/06_async_and_messages/090_map_reduce_comparision.en.md)
- [109. Request-Response / Ask](../docs/spec/patterns/06_async_and_messages/109_request_response_ask_comparision.en.md)
- [110. Become / Selective Stash](../docs/spec/patterns/06_async_and_messages/110_become_selective_stash_comparision.en.md)
- [111. Phased Message Lifecycle](../docs/spec/patterns/06_async_and_messages/111_phased_message_lifecycle_comparision.en.md)
- [112. External Blocking Adapter](../docs/spec/patterns/06_async_and_messages/112_external_blocking_adapter_comparision.en.md)

## 07. State coordination

Several participants want to update the same data. Compare when they must wait, when reading can continue and when each can keep a separate copy.

[Comparison table](../docs/spec/patterns/07_state_coordination/LMX_Comparison_07_state_coordination.en.md)

- [065. Read-Write Lock](../docs/spec/patterns/07_state_coordination/065_read_write_lock_comparision.en.md)
- [066. Double-Checked Locking](../docs/spec/patterns/07_state_coordination/066_double_checked_locking_comparision.en.md)
- [067. Guarded Suspension](../docs/spec/patterns/07_state_coordination/067_guarded_suspension_comparision.en.md)
- [068. Balking](../docs/spec/patterns/07_state_coordination/068_balking_comparision.en.md)
- [069. Thread-Local Storage](../docs/spec/patterns/07_state_coordination/069_thread_local_storage_comparision.en.md)
- [070. Monitor Object](../docs/spec/patterns/07_state_coordination/070_monitor_object_comparision.en.md)

## 08. Objects and composition

Who creates an object and how does the caller get it? Compare receiving a ready object, looking it up by name and borrowing one from an **object pool**. A pool keeps prepared instances: the program takes one for a task and then returns it for reuse.

[Comparison table](../docs/spec/patterns/08_objects_and_composition/LMX_Comparison_08_objects_and_composition.en.md)

- [072. Dependency Injection](../docs/spec/patterns/08_objects_and_composition/072_dependency_injection_comparision.en.md)
- [073. Service Locator](../docs/spec/patterns/08_objects_and_composition/073_service_locator_comparision.en.md)
- [074. Null Object](../docs/spec/patterns/08_objects_and_composition/074_null_object_comparision.en.md)
- [075. Object Pool](../docs/spec/patterns/08_objects_and_composition/075_object_pool_comparision.en.md)
- [076. Simple Factory](../docs/spec/patterns/08_objects_and_composition/076_simple_factory_comparision.en.md)
- [077. Multiton](../docs/spec/patterns/08_objects_and_composition/077_multiton_comparision.en.md)
- [078. Marker Interface](../docs/spec/patterns/08_objects_and_composition/078_marker_interface_comparision.en.md)
- [079. Fluent Interface](../docs/spec/patterns/08_objects_and_composition/079_fluent_interface_comparision.en.md)
- [080. Type Object](../docs/spec/patterns/08_objects_and_composition/080_type_object_comparision.en.md)
- [081. Extension Object](../docs/spec/patterns/08_objects_and_composition/081_extension_object_comparision.en.md)

## 09. Functional computation

A method can be an argument or a result. **Partial application** fixes some arguments and produces a callable result for the remaining ones. **Currying** represents a function of several arguments as a chain of functions that each take one argument. Identify which values are known now and which must wait for the next call.

[Comparison table](../docs/spec/patterns/09_functional_computation/LMX_Comparison_09_functional_computation.en.md)

- [082. Monad](../docs/spec/patterns/09_functional_computation/082_monad_comparision.en.md)
- [083. Trampoline](../docs/spec/patterns/09_functional_computation/083_trampoline_comparision.en.md)
- [084. Execute Around](../docs/spec/patterns/09_functional_computation/084_execute_around_comparision.en.md)
- [085. Currying](../docs/spec/patterns/09_functional_computation/085_currying_comparision.en.md)
- [091. Maybe container and bind implementation](../docs/spec/patterns/09_functional_computation/091_maybe_container_and_bind_implementation_comparision.en.md)
- [092. Trampoline container and runner implementation](../docs/spec/patterns/09_functional_computation/092_trampoline_container_and_runner_implementation_comparision.en.md)
- [098. Execute Around implementation](../docs/spec/patterns/09_functional_computation/098_execute_around_implementation_comparision.en.md)
- [099. General partial-application implementation](../docs/spec/patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.en.md)

## 10. Algorithms

Compare the algorithms one step at a time. What is known initially, what stays true after a step and when is the answer ready?

[Comparison table](../docs/spec/patterns/10_algorithms/LMX_Comparison_10_algorithms.en.md)

- [100. Lower bound / binary boundary search](../docs/spec/patterns/10_algorithms/100_lower_bound_comparision.en.md)
- [101. Breadth-first search](../docs/spec/patterns/10_algorithms/101_breadth_first_search_comparision.en.md)
- [102. Kahn topological sort / dependency order](../docs/spec/patterns/10_algorithms/102_topological_sort_comparision.en.md)
- [103. Union–find / disjoint sets](../docs/spec/patterns/10_algorithms/103_union_find_comparision.en.md)
- [104. Levenshtein distance / edit distance](../docs/spec/patterns/10_algorithms/104_edit_distance_comparision.en.md)
- [105. Dijkstra / shortest weighted paths](../docs/spec/patterns/10_algorithms/105_dijkstra_comparision.en.md)

## 11. State and simulation patterns

When should a change become visible? Compare preparing the next frame, deferring a calculation and advancing a model at fixed intervals.

[Comparison table](../docs/spec/patterns/11_state_and_simulation_patterns/LMX_Comparison_11_state_and_simulation_patterns.en.md)

- [106. Double Buffer](../docs/spec/patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.en.md)
- [107. Dirty Flag](../docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.en.md)
- [108. Fixed Timestep Game Loop](../docs/spec/patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.en.md)
