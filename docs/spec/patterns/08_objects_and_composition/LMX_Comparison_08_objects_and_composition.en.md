# Objects, dependencies, and composition

Revision of December 1, 2026. Complete listing sizes.

## Objects, dependencies, and composition

### Comparisons

| ID | Pattern | LMX | Java | Python | Boundary |
| ---: | --- | ---: | ---: | ---: | --- |
| 072 | [Dependency Injection](072_dependency_injection_comparision.en.md) | 165 / 13 | 246 / 9 | 154 / 7 | Scenario core |
| 073 | [Service Locator](073_service_locator_comparision.en.md) | 224 / 19 | 238 / 8 | 151 / 7 | Scenario core |
| 074 | [Null Object](074_null_object_comparision.en.md) | 139 / 13 | 205 / 9 | 98 / 7 | Scenario core |
| 075 | [Object Pool](075_object_pool_comparision.en.md) | 268 / 22 | 350 / 14 | 280 / 16 | Scenario core |
| 076 | [Simple Factory](076_simple_factory_comparision.en.md) | 211 / 17 | 155 / 5 | 141 / 7 | Scenario core |
| 077 | [Multiton](077_multiton_comparision.en.md) | 246 / 21 | 283 / 13 | 291 / 13 | Scenario core |
| 078 | [Marker Interface](078_marker_interface_comparision.en.md) | 178 / 13 | 238 / 7 | 177 / 10 | Scenario core |
| 079 | [Fluent Interface](079_fluent_interface_comparision.en.md) | 280 / 19 | 251 / 9 | 220 / 11 | Scenario core |
| 080 | [Type Object](080_type_object_comparision.en.md) | 229 / 16 | 283 / 11 | 265 / 14 | Scenario core |
| 081 | [Extension Object](081_extension_object_comparision.en.md) | 257 / 21 | 285 / 12 | 308 / 16 | Scenario core |

Java shows nominal interfaces, classes, and explicit object contracts; Python shows dynamic composition and functions. This comparison does not force every language to copy Java hierarchies and exposes actual nominal/structural differences.

All ten original patterns are retained and reviewed for the usefulness of operands and a separate library. Fluent Interface now shows an actual chain through OPERANDS_TEMPLATE; the other examples retain direct named operations where a new wrapper would only add machinery. The examples run under a single sequential owner; shared mutable state in LMX belongs to Message.

All non-whitespace Unicode characters in the complete listing shown are counted, including declarations, local helper methods, comments, and Throws. Error lists are copied from called methods where this preserves the contract; the copy text and all additional failures are included in the size. Green underlining marks the smallest number in a comparable row; ties highlight all winners.

LMX parser/runtime: NOT_RUN for modified listings. Source and publication checks do not constitute execution of the language. Code size does not measure speed or memory usage.

The same numerical data is used in Markdown, PDF, and XLSX. The machine-readable source is PUBLICATION_DATA.json at the root of the patterns directory; the generator is tools/build_publication_data.py.
