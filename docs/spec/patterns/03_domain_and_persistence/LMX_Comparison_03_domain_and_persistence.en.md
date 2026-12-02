# Domain model and data persistence

Revision of December 2, 2026. Full listing sizes.

## Domain model and data persistence

### Comparisons

| ID | Scenario | LMX | Python | C# | Layer |
| --- | --- | --- | --- | --- | --- |
| 016 | Repository | 258 | <span style="color:#176233"><u>189</u></span> | 227 | Client |
| 094 | FindById — implementation | 414 | <span style="color:#176233"><u>68</u></span> | 266 | Implementation |
| 017 | Unit of Work | <span style="color:#176233"><u>226</u></span> | 233 | 339 | Scenario |
| 018 | Data Mapper | <span style="color:#176233"><u>245</u></span> | 260 | 302 | Scenario |
| 019 | Active Record | <span style="color:#176233"><u>159</u></span> | 229 | 300 | Scenario |
| 020 | Table Data Gateway | <span style="color:#176233"><u>169</u></span> | 214 | 280 | Scenario |
| 021 | Row Data Gateway | <span style="color:#176233"><u>121</u></span> | 176 | 214 | Scenario |
| 022 | DAO — Data Access Object | <span style="color:#176233"><u>198</u></span> | 214 | 349 | Scenario |
| 023 | DTO — Data Transfer Object | <span style="color:#176233"><u>137</u></span> | 145 | 197 | Scenario |
| 024 | Domain Model | <span style="color:#176233"><u>144</u></span> | 179 | 224 | Scenario |
| 025 | Transaction Script | 294 | <span style="color:#176233"><u>222</u></span> | 387 | Scenario |
| 026 | Table Module | <span style="color:#176233"><u>131</u></span> | 142 | 224 | Scenario |
| 027 | Service Layer | 250 | <span style="color:#176233"><u>150</u></span> | 387 | Scenario |
| 028 | Identity Map | <span style="color:#176233"><u>98</u></span> | 148 | 245 | Scenario |
| 029 | Lazy Load | <span style="color:#176233"><u>133</u></span> | 176 | 155 | Scenario |
| 030 | Query Object | <span style="color:#176233"><u>178</u></span> | 254 | 294 | Scenario |
| 031 | Specification | 218 | <span style="color:#176233"><u>140</u></span> | 274 | Client |
| 095 | Specification combinator — implementation | 1580 | <span style="color:#176233"><u>83</u></span> | 176 | Implementation |
| 032 | Value Object | 569 | 213 | <span style="color:#176233"><u>203</u></span> | Client |
| 096 | Money value equality — implementation | 319 | <span style="color:#176233"><u>268</u></span> | 335 | Implementation |
| 033 | Optimistic Offline Lock | 114 | <span style="color:#176233"><u>100</u></span> | 242 | Scenario |
| 034 | Pessimistic Offline Lock | <span style="color:#176233"><u>200</u></span> | 295 | 438 | Scenario |

Python shows compact functions, dataclasses, and explicit adapters; C# shows records, interfaces, and conventional organization of application data access. LMX is compared with both without requiring a class hierarchy.

The 19 original patterns 16–34 are retained separately. The listings show the same bounded task. External databases and collections with methods not specified by the language are listed as ports: their cost is not treated as zero. A database transaction differs from a sequential Message turn. The LMX HTTP profile exists; it delivers a request to the application boundary without creating automatic persistence guarantees. All listings are the author's own; sources were used to define the pattern. The LMX fixture places dependencies and initial state in the owner's actual DATA in advance; inputs with potentially ambiguous positions are passed explicitly by name. For example, account\debit(amount := 30). The reference listings target Python 3.10+, C# 12, Java 17, and Go 1.18+ wherever the corresponding language appears.

All non-whitespace Unicode characters in the complete displayed listing are counted, including declarations, local helper methods, comments, and Throws. Error lists are copied from called methods where doing so preserves the contract; the text of copy and all additional failures is included in the size. The smallest number in a comparable row is underlined in green; in a tie, all winners are marked.

LMX parser/runtime: NOT_RUN for the modified listings. Source and publication checks do not constitute language execution. Code size does not measure speed or memory use.

The same numeric data is used in Markdown, PDF, and XLSX. The machine-readable source is PUBLICATION_DATA.json in the root of the patterns directory; the generator is tools/build_publication_data.py.
