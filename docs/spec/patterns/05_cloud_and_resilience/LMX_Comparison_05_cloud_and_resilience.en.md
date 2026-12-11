# Cloud, HTTP, and resilience

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Scenario | LMX | Go | C# | Layer |
| --- | --- | --- | --- | --- | --- |
| 038 | [Circuit Breaker](038_circuit_breaker_comparision.en.md) | 216 | 205 | <span style="color:#176233"><u>200</u></span> | Scenario |
| 039 | [Retry](039_retry_comparision.en.md) | 264 | <span style="color:#176233"><u>112</u></span> | 125 | Shared client |
| 097 | [Retry Library — Implementation](097_retry_library_implementation_comparision.en.md) | 747 | <span style="color:#176233"><u>276</u></span> | 420 | Implementation |
| 040 | [Bulkhead](040_bulkhead_comparision.en.md) | <span style="color:#176233"><u>113</u></span> | 238 | 196 | Scenario |
| 042 | [API Gateway](042_api_gateway_comparision.en.md) | 189 | 227 | <span style="color:#176233"><u>175</u></span> | Scenario |
| 043 | [Backends for Frontends](043_backends_for_frontends_comparision.en.md) | 146 | 136 | <span style="color:#176233"><u>130</u></span> | Scenario |
| 044 | [Sidecar](044_sidecar_comparision.en.md) | 132 | <span style="color:#176233"><u>130</u></span> | 204 | Scenario |
| 045 | [Ambassador](045_ambassador_comparision.en.md) | 220 | 177 | <span style="color:#176233"><u>167</u></span> | Shared client |
| 049 | [Cache-Aside](049_cache_aside_comparision.en.md) | <span style="color:#176233"><u>182</u></span> | 234 | 222 | Scenario |
| 052 | [Throttling](052_throttling_comparision.en.md) | 179 | 177 | <span style="color:#176233"><u>170</u></span> | Scenario |
| 053 | [Queue-Based Load Leveling](053_queue_based_load_leveling_comparision.en.md) | <span style="color:#176233"><u>113</u></span> | 189 | 202 | Scenario |
| 054 | [Competing Consumers](054_competing_consumers_comparision.en.md) | 242 | <span style="color:#176233"><u>233</u></span> | 445 | Scenario |
| 056 | [Health Endpoint Monitoring](056_health_endpoint_monitoring_comparision.en.md) | 96 | 84 | <span style="color:#176233"><u>77</u></span> | Scenario |
| 087 | [Backpressure](087_backpressure_comparision.en.md) | 187 | 194 | <span style="color:#176233"><u>166</u></span> | Scenario |

Go and C# provide two familiar styles for network services: functions/channels and .NET delegates/Channel. The comparison concerns the application algorithm over identically described transport/provider contracts; deployment is accounted for separately.

All 12 original patterns in the group and the added Backpressure are retained. Retry and Ambassador use the shared application RetryLibrary; its complete algorithm is shown in a separate implementation example. LMX uses Message and the already defined HTTP profile. HTTP admission, operation execution, and semantic success are distinguished. Shared scaffolding is listed separately and is not treated as free.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
