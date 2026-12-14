# UI and navigation

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Pattern | LMX | TypeScript | C# | Scope |
| ---: | --- | ---: | ---: | ---: | --- |
| 001 | [MVC (Model-View-Controller)](001_mvc_comparision.en.md) | <span style="color:#176233"><u>206</u></span> | 302 | 422 | Scenario core |
| 002 | [MVP (Model-View-Presenter)](002_mvp_comparision.en.md) | <span style="color:#176233"><u>253</u></span> | 390 | 478 | Scenario core |
| 003 | [MVVM (Model-View-ViewModel)](003_mvvm_comparision.en.md) | <span style="color:#176233"><u>198</u></span> | 268 | 463 | Scenario core |
| 004 | [Flux / Redux](004_flux_redux_comparision.en.md) | <span style="color:#176233"><u>260</u></span> | 402 | 366 | Scenario core |
| 035 | [Front Controller](035_front_controller_comparision.en.md) | <span style="color:#176233"><u>115</u></span> | 147 | 153 | Protocol and ports |
| 036 | [Page Controller](036_page_controller_comparision.en.md) | <span style="color:#176233"><u>99</u></span> | 128 | 160 | Protocol and ports |
| 037 | [Application Controller](037_application_controller_comparision.en.md) | <span style="color:#176233"><u>132</u></span> | 165 | 177 | Scenario core |

TypeScript shows a typical browser style with functions and objects; C# shows explicit contracts and standard .NET notifications. Both languages support UI without tying the comparison to a specific toolkit.

MVC, MVP, MVVM, and Redux differ in the direction of state updates; Front/Page/Application Controller differ in their scope of responsibility. The HTTP examples use LMX's existing transport profile and compare the receiving core, rather than a complete web host.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
