# Сравнительные примеры реализации на LMX шаблонов проектирования

**Design pattern** — способ решить задачу, которая встречается в разных программах. Например, как сообщить об изменении сразу нескольким получателям? В Observer получатели подписываются на события. Отправитель вызывает подписанные методы, а каждый observer сам решает, что делать с сообщением.

Начните с задачи и результата. Затем сравните, где в каждом языке хранятся данные и кто передаёт управление. В таблицах можно сопоставить размеры конкретных листингов. За 23 базовыми шаблонами идут 112 примеров в 11 тематических разделах.

[Сводка по 135 сравнениям](../docs/spec/patterns/STATISTICS_2026-11-22.md) · [99 сценариев для Haskell, Julia, Perl и Common Lisp](../docs/spec/comparision/README.md) · [Таблицы по языкам](../docs/spec/comparision/STATISTICS.md)

## Базовые шаблоны

Таблицы сравнения: [01–09](../docs/spec/patterns/LMX_Comparison_2026-11-20.md) · [10–18](../docs/spec/patterns/LMX_Comparison_10-18.md) · [19–23](../docs/spec/patterns/LMX_Comparison_19-23.md).

- [01. Iterator](../docs/spec/patterns/01_iterator_comparison.md)
- [02. Strategy](../docs/spec/patterns/02_strategy_comparison.md)
- [03. Factory](../docs/spec/patterns/03_factory_method_node_prototype_comparison.md)
- [04. Adapter](../docs/spec/patterns/04_adapter_comparison.md)
- [05. Observer](../docs/spec/patterns/05_observer_comparison.md)
- [06. Decorator](../docs/spec/patterns/06_decorator_comparison.md)
- [07. Command](../docs/spec/patterns/07_command_comparison.md)
- [08. Template Method](../docs/spec/patterns/08_template_method_comparison.md)
- [09. Visitor](../docs/spec/patterns/09_visitor_comparison.md)
- [10. State](../docs/spec/patterns/10_state_comparison.md)
- [11. Chain of Responsibility](../docs/spec/patterns/11_chain_of_responsibility_comparison.md)
- [12. Composite](../docs/spec/patterns/12_composite_comparison.md)
- [13. Proxy](../docs/spec/patterns/13_proxy_comparison.md)
- [14. Facade](../docs/spec/patterns/14_facade_comparison.md)
- [15. Builder](../docs/spec/patterns/15_builder_comparison.md)
- [16. Prototype](../docs/spec/patterns/16_prototype_comparison.md)
- [17. Memento](../docs/spec/patterns/17_memento_comparison.md)
- [18. Bridge](../docs/spec/patterns/18_bridge_comparison.md)
- [19. Singleton](../docs/spec/patterns/19_singleton_comparison.md)
- [20. Abstract Factory](../docs/spec/patterns/20_abstract_factory_comparison.md)
- [21. Flyweight](../docs/spec/patterns/21_flyweight_comparison.md)
- [22. Mediator](../docs/spec/patterns/22_mediator_comparison.md)
- [23. Interpreter](../docs/spec/patterns/23_interpreter_comparison.md)

## 01. Интерфейс и навигация

Когда пользователь меняет значение на экране, кто обновляет данные и кто перерисовывает представление? В этих решениях **Model** хранит данные и правила их изменения, а **View** показывает их пользователю. **MVC** выделяет Controller для обработки ввода. В **MVP** обмен между Model и View организует Presenter. **MVVM** предоставляет ViewModel — состояние и действия, к которым привязывается View. Сравните путь одного действия в этих трёх вариантах.

[Таблица сравнения](../docs/spec/patterns/01_ui_and_navigation/LMX_Comparison_01_ui_and_navigation.md)

- [001. MVC (Model-View-Controller)](../docs/spec/patterns/01_ui_and_navigation/001_mvc_comparision.md)
- [002. MVP (Model-View-Presenter)](../docs/spec/patterns/01_ui_and_navigation/002_mvp_comparision.md)
- [003. MVVM (Model-View-ViewModel)](../docs/spec/patterns/01_ui_and_navigation/003_mvvm_comparision.md)
- [004. Flux / Redux](../docs/spec/patterns/01_ui_and_navigation/004_flux_redux_comparision.md)
- [035. Front Controller](../docs/spec/patterns/01_ui_and_navigation/035_front_controller_comparision.md)
- [036. Page Controller](../docs/spec/patterns/01_ui_and_navigation/036_page_controller_comparision.md)
- [037. Application Controller](../docs/spec/patterns/01_ui_and_navigation/037_application_controller_comparision.md)

## 02. Архитектура и границы

Проследите путь запроса через приложение. Какие части придётся менять, если заменить источник данных или способ общения с пользователем?

[Таблица сравнения](../docs/spec/patterns/02_architecture_and_boundaries/LMX_Comparison_02_architecture_and_boundaries.md)

- [005. Layered Architecture](../docs/spec/patterns/02_architecture_and_boundaries/005_layered_architecture_comparision.md)
- [006. Hexagonal Architecture (Ports and Adapters)](../docs/spec/patterns/02_architecture_and_boundaries/006_hexagonal_architecture_comparision.md)
- [007. Clean Architecture](../docs/spec/patterns/02_architecture_and_boundaries/007_clean_architecture_comparision.md)
- [008. Onion Architecture](../docs/spec/patterns/02_architecture_and_boundaries/008_onion_architecture_comparision.md)
- [009. Microservices](../docs/spec/patterns/02_architecture_and_boundaries/009_microservices_comparision.md)
- [010. Event-Driven Architecture](../docs/spec/patterns/02_architecture_and_boundaries/010_event_driven_architecture_comparision.md)
- [013. Pipe and Filter](../docs/spec/patterns/02_architecture_and_boundaries/013_pipe_and_filter_comparision.md)
- [014. Blackboard](../docs/spec/patterns/02_architecture_and_boundaries/014_blackboard_comparision.md)
- [015. Microkernel / Plug-in](../docs/spec/patterns/02_architecture_and_boundaries/015_microkernel_comparision.md)
- [046. Anti-Corruption Layer (ACL)](../docs/spec/patterns/02_architecture_and_boundaries/046_anti_corruption_layer_comparision.md)
- [047. Strangler Fig](../docs/spec/patterns/02_architecture_and_boundaries/047_strangler_fig_comparision.md)
- [093. Pipe — implementation](../docs/spec/patterns/02_architecture_and_boundaries/093_pipe_implementation_comparision.md)

## 03. Предметная область и хранение данных

Объект в программе и строка в таблице могут иметь разную форму. Найдите, кто переводит одну в другую и в какой момент изменения попадают в хранилище.

[Таблица сравнения](../docs/spec/patterns/03_domain_and_persistence/LMX_Comparison_03_domain_and_persistence.md)

- [016. Repository](../docs/spec/patterns/03_domain_and_persistence/016_repository_comparision.md)
- [017. Unit of Work](../docs/spec/patterns/03_domain_and_persistence/017_unit_of_work_comparision.md)
- [018. Data Mapper](../docs/spec/patterns/03_domain_and_persistence/018_data_mapper_comparision.md)
- [019. Active Record](../docs/spec/patterns/03_domain_and_persistence/019_active_record_comparision.md)
- [020. Table Data Gateway](../docs/spec/patterns/03_domain_and_persistence/020_table_data_gateway_comparision.md)
- [021. Row Data Gateway](../docs/spec/patterns/03_domain_and_persistence/021_row_data_gateway_comparision.md)
- [022. DAO — Data Access Object](../docs/spec/patterns/03_domain_and_persistence/022_dao_comparision.md)
- [023. DTO — Data Transfer Object](../docs/spec/patterns/03_domain_and_persistence/023_dto_comparision.md)
- [024. Domain Model](../docs/spec/patterns/03_domain_and_persistence/024_domain_model_comparision.md)
- [025. Transaction Script](../docs/spec/patterns/03_domain_and_persistence/025_transaction_script_comparision.md)
- [026. Table Module](../docs/spec/patterns/03_domain_and_persistence/026_table_module_comparision.md)
- [027. Service Layer](../docs/spec/patterns/03_domain_and_persistence/027_service_layer_comparision.md)
- [028. Identity Map](../docs/spec/patterns/03_domain_and_persistence/028_identity_map_comparision.md)
- [029. Lazy Load](../docs/spec/patterns/03_domain_and_persistence/029_lazy_load_comparision.md)
- [030. Query Object](../docs/spec/patterns/03_domain_and_persistence/030_query_object_comparision.md)
- [031. Specification](../docs/spec/patterns/03_domain_and_persistence/031_specification_comparision.md)
- [032. Value Object](../docs/spec/patterns/03_domain_and_persistence/032_value_object_comparision.md)
- [033. Optimistic Offline Lock](../docs/spec/patterns/03_domain_and_persistence/033_optimistic_offline_lock_comparision.md)
- [034. Pessimistic Offline Lock](../docs/spec/patterns/03_domain_and_persistence/034_pessimistic_offline_lock_comparision.md)
- [094. FindById — implementation](../docs/spec/patterns/03_domain_and_persistence/094_find_by_id_implementation_comparision.md)
- [095. Specification combinator — implementation](../docs/spec/patterns/03_domain_and_persistence/095_specification_combinator_implementation_comparision.md)
- [096. Money value equality — implementation](../docs/spec/patterns/03_domain_and_persistence/096_money_value_equality_implementation_comparision.md)

## 04. События и согласованность

Что произойдёт, если одно событие придёт дважды или запись завершится раньше отправки сообщения? Эти примеры показывают, как согласовать изменения в нескольких местах.

[Таблица сравнения](../docs/spec/patterns/04_events_and_consistency/LMX_Comparison_04_events_and_consistency.md)

- [011. CQRS](../docs/spec/patterns/04_events_and_consistency/011_cqrs_comparision.md)
- [012. Event Sourcing](../docs/spec/patterns/04_events_and_consistency/012_event_sourcing_comparision.md)
- [041. Saga](../docs/spec/patterns/04_events_and_consistency/041_saga_comparision.md)
- [048. Transactional Outbox](../docs/spec/patterns/04_events_and_consistency/048_transactional_outbox_comparision.md)
- [050. Materialized View](../docs/spec/patterns/04_events_and_consistency/050_materialized_view_comparision.md)
- [051. Sharding](../docs/spec/patterns/04_events_and_consistency/051_sharding_comparision.md)
- [055. Leader Election](../docs/spec/patterns/04_events_and_consistency/055_leader_election_comparision.md)
- [057. Claim Check](../docs/spec/patterns/04_events_and_consistency/057_claim_check_comparision.md)
- [086. Idempotent Consumer / Transactional Inbox](../docs/spec/patterns/04_events_and_consistency/086_idempotent_consumer_inbox_comparision.md)

## 05. Облачные системы и устойчивость к сбоям

При временном сбое иногда стоит повторить запрос. Сравните этот случай с перегрузкой, когда новые попытки лишь увеличивают очередь.

[Таблица сравнения](../docs/spec/patterns/05_cloud_and_resilience/LMX_Comparison_05_cloud_and_resilience.md)

- [038. Circuit Breaker](../docs/spec/patterns/05_cloud_and_resilience/038_circuit_breaker_comparision.md)
- [039. Retry](../docs/spec/patterns/05_cloud_and_resilience/039_retry_comparision.md)
- [040. Bulkhead](../docs/spec/patterns/05_cloud_and_resilience/040_bulkhead_comparision.md)
- [042. API Gateway](../docs/spec/patterns/05_cloud_and_resilience/042_api_gateway_comparision.md)
- [043. Backends for Frontends](../docs/spec/patterns/05_cloud_and_resilience/043_backends_for_frontends_comparision.md)
- [044. Sidecar](../docs/spec/patterns/05_cloud_and_resilience/044_sidecar_comparision.md)
- [045. Ambassador](../docs/spec/patterns/05_cloud_and_resilience/045_ambassador_comparision.md)
- [049. Cache-Aside](../docs/spec/patterns/05_cloud_and_resilience/049_cache_aside_comparision.md)
- [052. Throttling](../docs/spec/patterns/05_cloud_and_resilience/052_throttling_comparision.md)
- [053. Queue-Based Load Leveling](../docs/spec/patterns/05_cloud_and_resilience/053_queue_based_load_leveling_comparision.md)
- [054. Competing Consumers](../docs/spec/patterns/05_cloud_and_resilience/054_competing_consumers_comparision.md)
- [056. Health Endpoint Monitoring](../docs/spec/patterns/05_cloud_and_resilience/056_health_endpoint_monitoring_comparision.md)
- [087. Backpressure](../docs/spec/patterns/05_cloud_and_resilience/087_backpressure_comparision.md)
- [097. Retry Library — Implementation](../docs/spec/patterns/05_cloud_and_resilience/097_retry_library_implementation_comparision.md)

## 06. Асинхронность и сообщения

У отправки задания и получения результата разные моменты времени. Проследите, кто хранит задание, кто выполняет его и как ответ возвращается отправителю.

[Таблица сравнения](../docs/spec/patterns/06_async_and_messages/LMX_Comparison_06_async_and_messages.md)

- [058. Thread Pool](../docs/spec/patterns/06_async_and_messages/058_thread_pool_comparision.md)
- [059. Producer-Consumer](../docs/spec/patterns/06_async_and_messages/059_producer_consumer_comparision.md)
- [060. Actor Model](../docs/spec/patterns/06_async_and_messages/060_actor_model_comparision.md)
- [061. Active Object](../docs/spec/patterns/06_async_and_messages/061_active_object_comparision.md)
- [062. Reactor](../docs/spec/patterns/06_async_and_messages/062_reactor_comparision.md)
- [063. Proactor](../docs/spec/patterns/06_async_and_messages/063_proactor_comparision.md)
- [064. Future / Promise](../docs/spec/patterns/06_async_and_messages/064_future_promise_comparision.md)
- [071. Half-Sync / Half-Async](../docs/spec/patterns/06_async_and_messages/071_half_sync_half_async_comparision.md)
- [088. Structured Concurrency](../docs/spec/patterns/06_async_and_messages/088_structured_concurrency_comparision.md)
- [089. Supervision Tree](../docs/spec/patterns/06_async_and_messages/089_supervision_tree_comparision.md)
- [090. MapReduce](../docs/spec/patterns/06_async_and_messages/090_map_reduce_comparision.md)
- [109. Request-Response / Ask](../docs/spec/patterns/06_async_and_messages/109_request_response_ask_comparision.md)
- [110. Become / Selective Stash](../docs/spec/patterns/06_async_and_messages/110_become_selective_stash_comparision.md)
- [111. Phased Message Lifecycle](../docs/spec/patterns/06_async_and_messages/111_phased_message_lifecycle_comparision.md)
- [112. External Blocking Adapter](../docs/spec/patterns/06_async_and_messages/112_external_blocking_adapter_comparision.md)

## 07. Координация состояния

Несколько участников хотят изменить одни данные. Сравните, когда приходится ждать, когда можно продолжать чтение и когда достаточно собственной копии.

[Таблица сравнения](../docs/spec/patterns/07_state_coordination/LMX_Comparison_07_state_coordination.md)

- [065. Read-Write Lock](../docs/spec/patterns/07_state_coordination/065_read_write_lock_comparision.md)
- [066. Double-Checked Locking](../docs/spec/patterns/07_state_coordination/066_double_checked_locking_comparision.md)
- [067. Guarded Suspension](../docs/spec/patterns/07_state_coordination/067_guarded_suspension_comparision.md)
- [068. Balking](../docs/spec/patterns/07_state_coordination/068_balking_comparision.md)
- [069. Thread-Local Storage](../docs/spec/patterns/07_state_coordination/069_thread_local_storage_comparision.md)
- [070. Monitor Object](../docs/spec/patterns/07_state_coordination/070_monitor_object_comparision.md)

## 08. Объекты и композиция

Кто создаёт нужный объект и как его получает вызывающий? В одних решениях объект передают готовым, в других выбирают по имени или берут из **object pool**. Такой pool хранит подготовленные экземпляры: программа берёт один для работы, а затем возвращает его для повторного использования.

[Таблица сравнения](../docs/spec/patterns/08_objects_and_composition/LMX_Comparison_08_objects_and_composition.md)

- [072. Dependency Injection](../docs/spec/patterns/08_objects_and_composition/072_dependency_injection_comparision.md)
- [073. Service Locator](../docs/spec/patterns/08_objects_and_composition/073_service_locator_comparision.md)
- [074. Null Object](../docs/spec/patterns/08_objects_and_composition/074_null_object_comparision.md)
- [075. Object Pool](../docs/spec/patterns/08_objects_and_composition/075_object_pool_comparision.md)
- [076. Simple Factory](../docs/spec/patterns/08_objects_and_composition/076_simple_factory_comparision.md)
- [077. Multiton](../docs/spec/patterns/08_objects_and_composition/077_multiton_comparision.md)
- [078. Marker Interface](../docs/spec/patterns/08_objects_and_composition/078_marker_interface_comparision.md)
- [079. Fluent Interface](../docs/spec/patterns/08_objects_and_composition/079_fluent_interface_comparision.md)
- [080. Type Object](../docs/spec/patterns/08_objects_and_composition/080_type_object_comparision.md)
- [081. Extension Object](../docs/spec/patterns/08_objects_and_composition/081_extension_object_comparision.md)

## 09. Функциональные вычисления

Метод можно передать другому методу или получить как результат. **Partial application** фиксирует часть аргументов и даёт вызываемый результат для оставшихся. **Currying** представляет функцию нескольких аргументов как цепочку функций, каждая из которых принимает один аргумент. Проследите, какие значения известны заранее и какие понадобятся при следующем вызове.

[Таблица сравнения](../docs/spec/patterns/09_functional_computation/LMX_Comparison_09_functional_computation.md)

- [082. Monad](../docs/spec/patterns/09_functional_computation/082_monad_comparision.md)
- [083. Trampoline](../docs/spec/patterns/09_functional_computation/083_trampoline_comparision.md)
- [084. Execute Around](../docs/spec/patterns/09_functional_computation/084_execute_around_comparision.md)
- [085. Currying](../docs/spec/patterns/09_functional_computation/085_currying_comparision.md)
- [091. Maybe container and bind implementation](../docs/spec/patterns/09_functional_computation/091_maybe_container_and_bind_implementation_comparision.md)
- [092. Trampoline container and runner implementation](../docs/spec/patterns/09_functional_computation/092_trampoline_container_and_runner_implementation_comparision.md)
- [098. Execute Around implementation](../docs/spec/patterns/09_functional_computation/098_execute_around_implementation_comparision.md)
- [099. General partial-application implementation](../docs/spec/patterns/09_functional_computation/099_integer_partial_application_implementation_comparision.md)

## 10. Алгоритмы

Сравнивайте решения по шагам. Что известно до первого шага, что сохраняется после каждого шага и при каком условии ответ готов?

[Таблица сравнения](../docs/spec/patterns/10_algorithms/LMX_Comparison_10_algorithms.md)

- [100. Lower bound / двоичный поиск границы](../docs/spec/patterns/10_algorithms/100_lower_bound_comparision.md)
- [101. Breadth-first search / поиск в ширину](../docs/spec/patterns/10_algorithms/101_breadth_first_search_comparision.md)
- [102. Kahn topological sort / порядок зависимостей](../docs/spec/patterns/10_algorithms/102_topological_sort_comparision.md)
- [103. Union–find / непересекающиеся множества](../docs/spec/patterns/10_algorithms/103_union_find_comparision.md)
- [104. Levenshtein distance / расстояние редактирования](../docs/spec/patterns/10_algorithms/104_edit_distance_comparision.md)
- [105. Dijkstra / кратчайшие взвешенные пути](../docs/spec/patterns/10_algorithms/105_dijkstra_comparision.md)

## 11. Состояние и моделирование

Здесь важен момент, когда изменение становится видимым. Сравните подготовку следующего кадра, отложенный пересчёт и обновление модели через равные интервалы времени.

[Таблица сравнения](../docs/spec/patterns/11_state_and_simulation_patterns/LMX_Comparison_11_state_and_simulation_patterns.md)

- [106. Double Buffer](../docs/spec/patterns/11_state_and_simulation_patterns/106_double_buffer_comparision.md)
- [107. Dirty Flag](../docs/spec/patterns/11_state_and_simulation_patterns/107_dirty_flag_comparision.md)
- [108. Fixed Timestep Game Loop](../docs/spec/patterns/11_state_and_simulation_patterns/108_fixed_timestep_comparision.md)
