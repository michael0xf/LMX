# Cloud, HTTP, and resilience

Revision of December 2, 2026. Full listing sizes.

## Cloud, HTTP, and resilience

### Comparisons

| ID | Scenario | LMX | Go | C# | Layer |
| --- | --- | --- | --- | --- | --- |
| 038 | Circuit Breaker | 216 | 205 | <span style="color:#176233"><u>200</u></span> | Scenario |
| 039 | Retry | 264 | <span style="color:#176233"><u>112</u></span> | 125 | Shared client |
| 097 | Retry Library — Implementation | 747 | <span style="color:#176233"><u>276</u></span> | 420 | Implementation |
| 040 | Bulkhead | <span style="color:#176233"><u>113</u></span> | 238 | 196 | Scenario |
| 042 | API Gateway | 189 | 227 | <span style="color:#176233"><u>175</u></span> | Scenario |
| 043 | Backends for Frontends | 146 | 136 | <span style="color:#176233"><u>130</u></span> | Scenario |
| 044 | Sidecar | 132 | <span style="color:#176233"><u>130</u></span> | 204 | Scenario |
| 045 | Ambassador | 220 | 177 | <span style="color:#176233"><u>167</u></span> | Shared client |
| 049 | Cache-Aside | <span style="color:#176233"><u>182</u></span> | 234 | 222 | Scenario |
| 052 | Throttling | 179 | 177 | <span style="color:#176233"><u>170</u></span> | Scenario |
| 053 | Queue-Based Load Leveling | <span style="color:#176233"><u>113</u></span> | 189 | 202 | Scenario |
| 054 | Competing Consumers | 242 | <span style="color:#176233"><u>233</u></span> | 445 | Scenario |
| 056 | Health Endpoint Monitoring | 96 | 84 | <span style="color:#176233"><u>77</u></span> | Scenario |
| 087 | Backpressure | 187 | 194 | <span style="color:#176233"><u>166</u></span> | Scenario |

Go and C# provide two familiar styles for network services: functions/channels and .NET delegates/Channel. The comparison concerns the application algorithm over identically described transport/provider contracts; deployment is accounted for separately.

All 12 original patterns in the group and the added Backpressure are retained. Retry and Ambassador use the shared application RetryLibrary; its complete algorithm is shown in a separate implementation example. LMX uses Message and the already defined HTTP profile. HTTP admission, operation execution, and semantic success are distinguished. Shared scaffolding is listed separately and is not treated as free.

All non-whitespace Unicode characters in the complete displayed listing are counted, including declarations, local helper methods, comments, and Throws. Error lists are copied from called methods where doing so preserves the contract; the text of copy and all additional failures is included in the size. The smallest number in a comparable row is underlined in green; in a tie, all winners are marked.

LMX parser/runtime: NOT_RUN for the modified listings. Source and publication checks do not constitute language execution. Code size does not measure speed or memory use.

The same numeric data is used in Markdown, PDF, and XLSX. The machine-readable source is PUBLICATION_DATA.json in the root of the patterns directory; the generator is tools/build_publication_data.py.
