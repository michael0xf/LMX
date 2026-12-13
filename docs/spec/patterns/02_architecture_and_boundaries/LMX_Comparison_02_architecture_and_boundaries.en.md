# Architecture and component boundaries

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Pattern | LMX | Java | Go | Scope |
| ---: | --- | ---: | ---: | ---: | --- |
| 005 | [Layered Architecture](005_layered_architecture_comparision.en.md) | <span style="color:#176233"><u>195</u></span> | 274 | 217 | Scenario core |
| 006 | [Hexagonal Architecture (Ports and Adapters)](006_hexagonal_architecture_comparision.en.md) | <span style="color:#176233"><u>183</u></span> | 264 | <span style="color:#176233"><u>183</u></span> | Scenario core |
| 007 | [Clean Architecture](007_clean_architecture_comparision.en.md) | 292 | 341 | <span style="color:#176233"><u>268</u></span> | Scenario core |
| 008 | [Onion Architecture](008_onion_architecture_comparision.en.md) | <span style="color:#176233"><u>236</u></span> | 363 | 308 | Scenario core |
| 009 | [Microservices](009_microservices_comparision.en.md) | <span style="color:#176233"><u>186</u></span> | 241 | 211 | Protocol and ports |
| 010 | [Event-Driven Architecture](010_event_driven_architecture_comparision.en.md) | <span style="color:#176233"><u>213</u></span> | 263 | 241 | Protocol and ports |
| 013 | [Pipe and Filter](013_pipe_and_filter_comparision.en.md) | 309 | 374 | <span style="color:#176233"><u>246</u></span> | Library use |
| 093 | [Pipe — implementation](093_pipe_implementation_comparision.en.md) | 376 | 215 | <span style="color:#176233"><u>111</u></span> | Library implementation |
| 014 | [Blackboard](014_blackboard_comparision.en.md) | 397 | 351 | <span style="color:#176233"><u>325</u></span> | Scenario core |
| 015 | [Microkernel / Plug-in](015_microkernel_comparision.en.md) | 363 | 356 | <span style="color:#176233"><u>326</u></span> | Scenario core |
| 046 | [Anti-Corruption Layer (ACL)](046_anti_corruption_layer_comparision.en.md) | 165 | 177 | <span style="color:#176233"><u>162</u></span> | Scenario core |
| 047 | [Strangler Fig](047_strangler_fig_comparision.en.md) | 328 | 309 | <span style="color:#176233"><u>227</u></span> | Protocol and ports |

Java represents explicit interfaces, classes, and modular server development; Go represents function composition and small service contracts. The pair makes it possible to check whether a pattern requires a class hierarchy or whether matching boundaries and effects suffice.

Layered, Hexagonal, Clean, and Onion overlap in their techniques but differ in their emphasis on dependency directions. Message owns mutable state. Microservices/EDA/Strangler account for the documented HTTP and Message transport; their listings show the core and precise ports, rather than promising implemented infrastructure.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
