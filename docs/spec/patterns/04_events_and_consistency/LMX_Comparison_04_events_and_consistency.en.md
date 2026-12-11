# Events, distributed state, and consistency

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Scenario | LMX | Java | Go | Layer |
| --- | --- | --- | --- | --- | --- |
| 011 | [CQRS](011_cqrs_comparision.en.md) | <span style="color:#176233"><u>257</u></span> | 395 | 347 | Scenario |
| 012 | [Event Sourcing](012_event_sourcing_comparision.en.md) | <span style="color:#176233"><u>248</u></span> | 372 | 366 | Scenario |
| 041 | [Saga](041_saga_comparision.en.md) | <span style="color:#176233"><u>301</u></span> | 452 | 359 | Scenario |
| 048 | [Transactional Outbox](048_transactional_outbox_comparision.en.md) | <span style="color:#176233"><u>393</u></span> | 563 | 588 | Scenario |
| 050 | [Materialized View](050_materialized_view_comparision.en.md) | 208 | <span style="color:#176233"><u>205</u></span> | 269 | Scenario |
| 051 | [Sharding](051_sharding_comparision.en.md) | <span style="color:#176233"><u>171</u></span> | 291 | 240 | Scenario |
| 055 | [Leader Election](055_leader_election_comparision.en.md) | <span style="color:#176233"><u>199</u></span> | 319 | 278 | Scenario |
| 057 | [Claim Check](057_claim_check_comparision.en.md) | <span style="color:#176233"><u>390</u></span> | 488 | 476 | Scenario |
| 086 | [Idempotent Consumer / Transactional Inbox](086_idempotent_consumer_inbox_comparision.en.md) | <span style="color:#176233"><u>252</u></span> | 337 | 405 | Scenario |

Java represents explicit service interfaces and a mature ecosystem of transactional applications; Go represents compact service handlers and explicit error handling. The comparison uses identical protocols and identical external guarantees, rather than frameworks with different levels of completeness.

In a distributed program, a change may become visible to different participants at different times. These examples show who owns the state, how it is shared and which conditions make the result consistent.

Each executing LMX Message owns its data and handles requests sequentially. Owners communicate through `post` or HTTP. A sequential handler alone does not provide a database transaction, durable storage or duplicate-delivery protection; each example states the guarantees it needs.

The names `transport`, `db`, `store` and `coordinator` identify external interfaces. Their behavior is the same for all languages in a comparison. The owner's DATA holds its dependencies and initial state, while named arguments make each receiving field explicit.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
