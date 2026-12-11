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

Original IDs 11,12,41,48,50,51,55,57 are retained; 86 is added. LMX handlers reside in executable Messages with a single write lane and their own arenas. Communication between owners uses post/send/receive and the already documented HTTP profile §32: endpoint+route, application/lmx, intake/admission, synchronous reply or replyTo/correlation. The transport/db/store/coordinator names in the listings are explicitly enumerated adapter contracts, not new built-in receivers. Their implementations are equally excluded from all three listings and code lengths. A serial turn is no substitute for a database transaction, consensus, a durable log, or deduplication. The code is original; sources define the meaning and limitations of the patterns. The LMX fixture places dependencies and initial state in the owner's actual DATA in advance; inputs with potentially ambiguous positions are passed explicitly by name. For example, account\debit(amount := 30). The reference listings target Python 3.10+, C# 12, Java 17, and Go 1.18+ wherever the corresponding language appears.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
