# UI and navigation

Each number counts the non-whitespace characters in one solution. Read across a row to compare solutions to the same task. The smallest count is underlined in green.

| ID | Pattern | LMX | TypeScript | C# | Scope |
| ---: | --- | ---: | ---: | ---: | --- |
| 001 | [MVC (Model-View-Controller)](001_mvc_comparision.en.md) | 210 / 19 | 302 / 14 | 422 / 21 | Scenario core |
| 002 | [MVP (Model-View-Presenter)](002_mvp_comparision.en.md) | 254 / 20 | 390 / 17 | 478 / 21 | Scenario core |
| 003 | [MVVM (Model-View-ViewModel)](003_mvvm_comparision.en.md) | 208 / 17 | 268 / 16 | 463 / 20 | Scenario core |
| 004 | [Flux / Redux](004_flux_redux_comparision.en.md) | 273 / 19 | 402 / 14 | 366 / 14 | Scenario core |
| 035 | [Front Controller](035_front_controller_comparision.en.md) | 120 / 12 | 147 / 6 | 153 / 8 | Protocol and ports |
| 036 | [Page Controller](036_page_controller_comparision.en.md) | 99 / 9 | 128 / 7 | 160 / 9 | Protocol and ports |
| 037 | [Application Controller](037_application_controller_comparision.en.md) | 148 / 11 | 165 / 8 | 177 / 10 | Scenario core |

TypeScript shows a typical browser style with functions and objects; C# shows explicit contracts and standard .NET notifications. Both languages support UI without tying the comparison to a specific toolkit.

MVC, MVP, MVVM, and Redux differ in the direction of state updates; Front/Page/Application Controller differ in their scope of responsibility. The HTTP examples use LMX's existing transport profile and compare the receiving core, rather than a complete web host.

[How to compare the examples](../COMPARISON_METHODOLOGY.en.md).
