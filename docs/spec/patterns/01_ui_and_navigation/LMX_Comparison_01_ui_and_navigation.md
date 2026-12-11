# Интерфейс и навигация

Числа в таблице показывают, сколько символов занимает каждое решение без учёта пробелов и переносов строк. В одной строке сравниваются решения одной задачи. Минимум выделен зелёным и подчёркнут.

| ID | Сценарий | LMX | TypeScript | C# | Слой |
| --- | --- | --- | --- | --- | --- |
| 001 | [MVC (Model-View-Controller)](001_mvc_comparision.md) | <span style="color:#176233"><u>210</u></span> | 302 | 422 | Сценарий |
| 002 | [MVP (Model-View-Presenter)](002_mvp_comparision.md) | <span style="color:#176233"><u>254</u></span> | 390 | 478 | Сценарий |
| 003 | [MVVM (Model-View-ViewModel)](003_mvvm_comparision.md) | <span style="color:#176233"><u>208</u></span> | 268 | 463 | Сценарий |
| 004 | [Flux / Redux](004_flux_redux_comparision.md) | <span style="color:#176233"><u>272</u></span> | 402 | 366 | Сценарий |
| 035 | [Front Controller](035_front_controller_comparision.md) | <span style="color:#176233"><u>119</u></span> | 147 | 153 | Сценарий |
| 036 | [Page Controller](036_page_controller_comparision.md) | <span style="color:#176233"><u>99</u></span> | 128 | 160 | Сценарий |
| 037 | [Application Controller](037_application_controller_comparision.md) | <span style="color:#176233"><u>148</u></span> | 165 | 177 | Сценарий |

TypeScript показывает типичный браузерный стиль с функциями и объектами; C# — явные контракты и стандартные уведомления .NET. Оба языка допускают UI без привязки сравнения к конкретному toolkit.

MVC, MVP, MVVM и Redux различаются направлением обновления состояния; Front/Page/Application Controller различаются областью ответственности. HTTP-примеры используют существующий транспортный профиль LMX и сравнивают принимающее ядро, а не полный web-host.

[Как сравнивать примеры](../COMPARISON_METHODOLOGY.ru.md).
