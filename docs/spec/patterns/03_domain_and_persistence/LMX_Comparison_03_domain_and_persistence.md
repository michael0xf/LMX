# Доменная модель и хранение данных

Числа в таблице показывают, сколько символов занимает каждое решение без учёта пробелов и переносов строк. В одной строке сравниваются решения одной задачи. Минимум выделен зелёным и подчёркнут.

| ID | Сценарий | LMX | Python | C# | Слой |
| --- | --- | --- | --- | --- | --- |
| 016 | [Repository](016_repository_comparision.md) | 258 | <span style="color:#176233"><u>189</u></span> | 227 | Клиент |
| 094 | [FindById — implementation](094_find_by_id_implementation_comparision.md) | 392 | <span style="color:#176233"><u>68</u></span> | 266 | Реализация |
| 017 | [Unit of Work](017_unit_of_work_comparision.md) | <span style="color:#176233"><u>224</u></span> | 233 | 339 | Сценарий |
| 018 | [Data Mapper](018_data_mapper_comparision.md) | <span style="color:#176233"><u>244</u></span> | 260 | 302 | Сценарий |
| 019 | [Active Record](019_active_record_comparision.md) | <span style="color:#176233"><u>158</u></span> | 229 | 300 | Сценарий |
| 020 | [Table Data Gateway](020_table_data_gateway_comparision.md) | <span style="color:#176233"><u>166</u></span> | 214 | 280 | Сценарий |
| 021 | [Row Data Gateway](021_row_data_gateway_comparision.md) | <span style="color:#176233"><u>119</u></span> | 176 | 214 | Сценарий |
| 022 | [DAO — Data Access Object](022_dao_comparision.md) | <span style="color:#176233"><u>197</u></span> | 214 | 349 | Сценарий |
| 023 | [DTO — Data Transfer Object](023_dto_comparision.md) | <span style="color:#176233"><u>137</u></span> | 145 | 197 | Сценарий |
| 024 | [Domain Model](024_domain_model_comparision.md) | <span style="color:#176233"><u>144</u></span> | 179 | 224 | Сценарий |
| 025 | [Transaction Script](025_transaction_script_comparision.md) | 294 | <span style="color:#176233"><u>222</u></span> | 387 | Сценарий |
| 026 | [Table Module](026_table_module_comparision.md) | <span style="color:#176233"><u>131</u></span> | 142 | 224 | Сценарий |
| 027 | [Service Layer](027_service_layer_comparision.md) | 250 | <span style="color:#176233"><u>150</u></span> | 387 | Сценарий |
| 028 | [Identity Map](028_identity_map_comparision.md) | <span style="color:#176233"><u>98</u></span> | 148 | 245 | Сценарий |
| 029 | [Lazy Load](029_lazy_load_comparision.md) | <span style="color:#176233"><u>133</u></span> | 176 | 155 | Сценарий |
| 030 | [Query Object](030_query_object_comparision.md) | <span style="color:#176233"><u>176</u></span> | 254 | 294 | Сценарий |
| 031 | [Specification](031_specification_comparision.md) | 218 | <span style="color:#176233"><u>140</u></span> | 274 | Клиент |
| 095 | [Specification combinator — implementation](095_specification_combinator_implementation_comparision.md) | 1558 | <span style="color:#176233"><u>83</u></span> | 176 | Реализация |
| 032 | [Value Object](032_value_object_comparision.md) | 569 | 213 | <span style="color:#176233"><u>203</u></span> | Клиент |
| 096 | [Money value equality — implementation](096_money_value_equality_implementation_comparision.md) | 295 | <span style="color:#176233"><u>268</u></span> | 335 | Реализация |
| 033 | [Optimistic Offline Lock](033_optimistic_offline_lock_comparision.md) | 112 | <span style="color:#176233"><u>100</u></span> | 242 | Сценарий |
| 034 | [Pessimistic Offline Lock](034_pessimistic_offline_lock_comparision.md) | <span style="color:#176233"><u>194</u></span> | 295 | 438 | Сценарий |

Python показывает компактные функции, dataclass и явные адаптеры; C# — records, интерфейсы и привычную организацию прикладного доступа к данным. LMX сопоставляется с обоими без обязательной иерархии классов.

19 исходных паттернов 16–34 сохранены отдельно. Листинги показывают одинаковую ограниченную задачу. Внешние БД и коллекции с методами, не заданными языком, перечислены как порты: их цена не считается нулевой. Транзакция БД отличается от последовательного turn Message. HTTP-профиль LMX существует; он доставляет запрос к прикладной границе и не создаёт автоматических гарантий хранения. Все листинги авторские; источники использованы для определения паттерна. LMX-фикстура заранее помещает зависимости и начальное состояние в фактический DATA владельца; входы с потенциальной неоднозначностью позиции передаются явно по имени. Например, account\debit(amount := 30). Листинги контролей рассчитаны на Python 3.10+, C# 12, Java 17 и Go 1.18+ там, где соответствующий язык присутствует.

[Как сравнивать примеры](../COMPARISON_METHODOLOGY.ru.md).
