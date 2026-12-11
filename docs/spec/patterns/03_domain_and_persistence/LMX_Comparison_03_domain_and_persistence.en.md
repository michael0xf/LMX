# Domain model and data persistence

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Scenario | LMX | Python | C# | Layer |
| --- | --- | --- | --- | --- | --- |
| 016 | [Repository](016_repository_comparision.en.md) | 258 | <span style="color:#176233"><u>189</u></span> | 227 | Client |
| 094 | [FindById — implementation](094_find_by_id_implementation_comparision.en.md) | 414 | <span style="color:#176233"><u>68</u></span> | 266 | Implementation |
| 017 | [Unit of Work](017_unit_of_work_comparision.en.md) | <span style="color:#176233"><u>226</u></span> | 233 | 339 | Scenario |
| 018 | [Data Mapper](018_data_mapper_comparision.en.md) | <span style="color:#176233"><u>245</u></span> | 260 | 302 | Scenario |
| 019 | [Active Record](019_active_record_comparision.en.md) | <span style="color:#176233"><u>159</u></span> | 229 | 300 | Scenario |
| 020 | [Table Data Gateway](020_table_data_gateway_comparision.en.md) | <span style="color:#176233"><u>169</u></span> | 214 | 280 | Scenario |
| 021 | [Row Data Gateway](021_row_data_gateway_comparision.en.md) | <span style="color:#176233"><u>121</u></span> | 176 | 214 | Scenario |
| 022 | [DAO — Data Access Object](022_dao_comparision.en.md) | <span style="color:#176233"><u>198</u></span> | 214 | 349 | Scenario |
| 023 | [DTO — Data Transfer Object](023_dto_comparision.en.md) | <span style="color:#176233"><u>137</u></span> | 145 | 197 | Scenario |
| 024 | [Domain Model](024_domain_model_comparision.en.md) | <span style="color:#176233"><u>144</u></span> | 179 | 224 | Scenario |
| 025 | [Transaction Script](025_transaction_script_comparision.en.md) | 294 | <span style="color:#176233"><u>222</u></span> | 387 | Scenario |
| 026 | [Table Module](026_table_module_comparision.en.md) | <span style="color:#176233"><u>131</u></span> | 142 | 224 | Scenario |
| 027 | [Service Layer](027_service_layer_comparision.en.md) | 250 | <span style="color:#176233"><u>150</u></span> | 387 | Scenario |
| 028 | [Identity Map](028_identity_map_comparision.en.md) | <span style="color:#176233"><u>98</u></span> | 148 | 245 | Scenario |
| 029 | [Lazy Load](029_lazy_load_comparision.en.md) | <span style="color:#176233"><u>133</u></span> | 176 | 155 | Scenario |
| 030 | [Query Object](030_query_object_comparision.en.md) | <span style="color:#176233"><u>178</u></span> | 254 | 294 | Scenario |
| 031 | [Specification](031_specification_comparision.en.md) | 218 | <span style="color:#176233"><u>140</u></span> | 274 | Client |
| 095 | [Specification combinator — implementation](095_specification_combinator_implementation_comparision.en.md) | 1580 | <span style="color:#176233"><u>83</u></span> | 176 | Implementation |
| 032 | [Value Object](032_value_object_comparision.en.md) | 569 | 213 | <span style="color:#176233"><u>203</u></span> | Client |
| 096 | [Money value equality — implementation](096_money_value_equality_implementation_comparision.en.md) | 319 | <span style="color:#176233"><u>268</u></span> | 335 | Implementation |
| 033 | [Optimistic Offline Lock](033_optimistic_offline_lock_comparision.en.md) | 114 | <span style="color:#176233"><u>100</u></span> | 242 | Scenario |
| 034 | [Pessimistic Offline Lock](034_pessimistic_offline_lock_comparision.en.md) | <span style="color:#176233"><u>200</u></span> | 295 | 438 | Scenario |

Python shows compact functions, dataclasses, and explicit adapters; C# shows records, interfaces, and conventional organization of application data access. LMX is compared with both without requiring a class hierarchy.

The 19 original patterns 16–34 are retained separately. The listings show the same bounded task. External databases and collections with methods not specified by the language are listed as ports: their cost is not treated as zero. A database transaction differs from a sequential Message turn. The LMX HTTP profile exists; it delivers a request to the application boundary without creating automatic persistence guarantees. All listings are the author's own; sources were used to define the pattern. The LMX fixture places dependencies and initial state in the owner's actual DATA in advance; inputs with potentially ambiguous positions are passed explicitly by name. For example, account\debit(amount := 30). The reference listings target Python 3.10+, C# 12, Java 17, and Go 1.18+ wherever the corresponding language appears.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
