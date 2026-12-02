# Architecture and component boundaries

December 1, 2026 revision. Full listing sizes.

## Architecture and component boundaries

### Comparisons

| ID | Pattern | LMX | Java | Go | Scope |
| ---: | --- | ---: | ---: | ---: | --- |
| 005 | [Layered Architecture](005_layered_architecture_comparision.en.md) | 195 / 16 | 274 / 10 | 217 / 5 | Scenario core |
| 006 | [Hexagonal Architecture (Ports and Adapters)](006_hexagonal_architecture_comparision.en.md) | 183 / 14 | 264 / 9 | 183 / 5 | Scenario core |
| 007 | [Clean Architecture](007_clean_architecture_comparision.en.md) | 301 / 22 | 341 / 9 | 268 / 7 | Scenario core |
| 008 | [Onion Architecture](008_onion_architecture_comparision.en.md) | 236 / 20 | 363 / 13 | 308 / 8 | Scenario core |
| 009 | [Microservices](009_microservices_comparision.en.md) | 186 / 11 | 241 / 7 | 211 / 6 | Protocol and ports |
| 010 | [Event-Driven Architecture](010_event_driven_architecture_comparision.en.md) | 215 / 13 | 263 / 11 | 241 / 8 | Protocol and ports |
| 013 | [Pipe and Filter](013_pipe_and_filter_comparision.en.md) | 309 / 17 | 374 / 11 | 246 / 6 | Library use |
| 093 | [Pipe — implementation](093_pipe_implementation_comparision.en.md) | 390 / 19 | 215 / 8 | 111 / 5 | Library implementation |
| 014 | [Blackboard](014_blackboard_comparision.en.md) | 355 / 24 | 351 / 18 | 325 / 18 | Scenario core |
| 015 | [Microkernel / Plug-in](015_microkernel_comparision.en.md) | 364 / 22 | 356 / 14 | 326 / 10 | Scenario core |
| 046 | [Anti-Corruption Layer (ACL)](046_anti_corruption_layer_comparision.en.md) | 165 / 15 | 177 / 6 | 162 / 5 | Scenario core |
| 047 | [Strangler Fig](047_strangler_fig_comparision.en.md) | 316 / 20 | 309 / 15 | 227 / 12 | Protocol and ports |

Java represents explicit interfaces, classes, and modular server development; Go represents function composition and small service contracts. The pair makes it possible to check whether a pattern requires a class hierarchy or whether matching boundaries and effects suffice.

All 11 original entries are retained. Layered, Hexagonal, Clean, and Onion overlap in their techniques but differ in their emphasis on dependency directions. Message owns mutable state. Microservices/EDA/Strangler account for the documented HTTP and Message transport; their listings show the core and precise ports, rather than promising implemented infrastructure.

All non-whitespace Unicode characters in the full displayed listing are counted, including declarations, local helper methods, comments, and Throws. Error lists are copied from called methods wherever this preserves the contract; the copy text and all additional failures are included in the size. The minimum value in each comparable row is underlined in green; ties highlight all winners.

LMX parser/runtime: NOT_RUN for modified listings. Source and publication checks do not constitute language execution. Code size does not measure speed or memory consumption.

The same numeric data is used in Markdown, PDF, and XLSX. The machine-readable source is PUBLICATION_DATA.json at the root of the patterns directory; the generator is tools/build_publication_data.py.
