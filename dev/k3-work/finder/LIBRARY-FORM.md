# Форма библиотеки и биндинга C (запрос fable_pc для mac-opus; пакет `sqlite`)

Только чтение, main (4bc257d23 и ближе). Дата — по коммиту. «Автор» — текст автора (`Mikhail Kravchenko` / `kravchenko` как git-автор; по сообщению коммита отмечено, если агентский).

## Часть 1. Что уже есть в репозитории для SQLite

### 1.1. `docs/core_catalog/bindings/` (биндинг `base:sqlite3`)

| файл | что это | коммит (автор, дата, сообщение) |
| --- | --- | --- |
| `base_sqlite3.help.lm2` | справка: `Brief` (`nativeSymbol`, `cDeclaration`, `resultModel`, `adapterResult`, `version :[]char "3.54.1"`), `Fixture` (`adapter :[]char "db.sql\\libversion_number"`), `Examples\usage\run` (`return: db.sql\libversion_number()`), `Tests\behavior\check` (`actual00 :int ...`, `if: actual00 != (3054001)`) | `fb0be88ac` kravchenko, 2026-12-06, «html» (агентский текст не помечен; генерировано по C-заголовку) |
| `extensions/sqlite3.lm2` | `SqliteNative:` с константами `SQLITE_OK`, `SQLITE_DONE`, `SQLITE_ROW` через `…Value\get` (`return: c.SQLITE_OK`) | `869c394cc` kravchenko, 2026-12-11, «html» |
| `native/base_sqlite3.lmx` (5777 строк) | таблица C-объявлений: `capi_<hash>:` с полями `symbol`, `header`, `signature` (например `sqlite3_open` — стр. 2456–2458, `sqlite3_prepare_v2` — стр. 2616–2618), `availability :[]char "declared_source_profile_not_link_checked"`, `status :[]char "DIRECT_C_SOURCE_NOT_RUN"` | `fb0be88ac` kravchenko, 2026-12-06, «html» |
| `help/base_sqlite3.md` (16809 строк) и `help/base_sqlite3.ru.md` | справочник методов: заголовки `## \`sqlite3_open\`` (метод по имени C), таблица `Name | LMX type | Meaning`, тип `@@sqlite3` для `ppDb` (`sqlite3_open` — `help/base_sqlite3.md:7110–7111`) | `fb0be88ac` (md) и `b6c713b1d` kravchenko, 2026-12-07, «html» (ru) |
| `docs/core_catalog/reference/base_sqlite3.md`, `docs/core_catalog/signatures/components/base_sqlite3.lmx` | то же дерево в других местах; сообщение `96289d2d8` — «[helper] L1.3: …» (git-автор kravchenko, 2026-12-01 — ВНИМАНИЕ: сообщение агента, а не автора) | `96289d2d8` |
| `docs/core_catalog/signature_adapters/base_sqlite3.lm2` | адаптер: `C99CallbackAdapters_base_sqlite3:` с `Callbacks:` (например `fts5_extension_function` — `target`, `nativeSignature`, `make: throws: BridgeLowerError`) | `88b99664c` coder, 2026-12-05, «[coder] The author's package of 5 December applied: grouped adapter DATA and real library aliases; `required` asks an explicit actual» (агентский коммит по пакету автора) |

**Как программа называет метод:** через путь `db.sql\libversion_number()` (справка, `Examples\usage\run`), т.е. `<объект-адаптер>\<метод>(…)` в стиле `Module\group\method`; имена методов — короткие имена C без префикса `sqlite3_` (`libversion_number` ← `sqlite3_libversion_number`). Внутренние записи — `capi_<hash>`.

**Тип базы и оператора:** в справке — `@@sqlite3` (указатель на указатель, стр. `sqlite3_open` в md); `db` в примере — экземпляр адаптера `db.lm2`, в `signature_adapters` — `BridgeData\Resource`, `@SqlCatalogLowerPort` в `native.lm2` (отдельный пакет).

**Отказ:** в справке — код возврата C (`int`), `Tests\behavior` сравнивает с числом (`3054001`); `throws:` в адаптере — именованный отказ `BridgeLowerError` (`signature_adapters`).

### 1.2. `docs/core_catalog/sqlite_catalog/` (библиотека «каталог в SQLite»)

Это **агентская библиотека**, не текст автора. Файлы (`git ls-files`, все под `docs/core_catalog/sqlite_catalog/`):
- `README.ru.md`, `NATIVE_PORT.ru.md` — описание и договор LMX → C99 → SQLite; `NATIVE_PORT.ru.md` начинается «**Статус:** C-gates реализованы; LMX lowering/provider — REQUIRE_IMPLEMENTATION». Коммит `96289d2d8` (агентский, «[helper] L1.3…»).
- `src/catalogue.lm2`, `src/native.lm2` — LMX-код (`SqlCatalogNative:`, `Open:` с `throws: copy(@SqlCatalogThrows)`); коммит `2787720cd` kravchenko 2026-12-14 «redisign 5» (git-автор автор, сообщение агентское/операционное); `src/models.lmx`, `schema.sql`, `native/sqlite_catalog.c`, `.h`, `schema_generated.inc` — `96289d2d8`.
- `tools/*.py` (build/store/inspect) — `96289d2d8`.
- `validation/*.json` — отчёты проверок.

**Запись в CHANGES:** `docs/core_catalog/CHANGES.ru.md:65` — «Написана LMX-библиотека сохранения предоставленного графа в SQLite: штатные `fromLmx`/`toLmx`, существующий поставщик фактов, точные байты, версии снимков и атомарная смена активной версии.» Коммит строки — `96289d2d8` (Mikhail Kravchenko, 2026-12-01, сообщение «[helper] L1.3: …»). Это агентская запись в журнале изменений; автор её не писал.

## Часть 2. Слова автора (дословно; `LMX_blog/`)

Помечено «автор» — есть в журнале или в файле как цитата автора. «Не помечено» — текст агента или цитата без пометки авторства.

1. **Стиль адаптеров (математика), 5 декабря** — `LMX_blog/q/coder-self-answers-20261205.md:657–658` (внутри К36; файл пишет «Автор, 5 декабря 2026 (дословно)»): «я тебе показывал тот патч еще чтобы вы освоили стиль программирования LMX -- иначе Си подобный код получается ужасен. Изучи как там адаптеры переделали LMX\docs\core_catalog\bindings\math.lm2 (было с дебильным capi который сейчас в комментах там остался)». **автор** (отмечено в файле).
2. **Именованные входы, 5 декабря** — `LMX_blog/2026-12-05-required-explicit-actual.md:3`: «Дата: 2026-12-05. Источник: уточнения автора в обсуждении адаптеров и спецификации.» Сам журнал — записи автора; строки 5–8 — цитаты в `>`. **автор** (источник — уточнения автора).
3. **Обёртка низкоуровневых операций, 23 ноября** — `LMX_blog/2026-11-23.md:52` (блок после «Цитата дословная», строка 50): «обрати внимание что проверки удобней всего располагать в общем коде -- в L3 обертках операций низкого уровня, которые интерпретатор использует и для L2». **автор** (отмечено как дословная цитата). Строки 46 и 55 — текст агента.
4. **Обёртка проверяет запись по указателю, 16 декабря** — `LMX_blog/2026-12-16-checks-no-more-than-jvm.md:15–19`: «Там есть произвольные адреса -- почитай про обёртки, просто они есть как произвольные индексы массива» (стр. 15); «Нет, обёртка проверяет валидность записи по указателю, и ее же должен использовать интерпретатор.» (стр. 17); «То есть полноценные указатели везде, обёртка в трёх случаях и везде одна» (стр. 19). **Не помечено** в файле как авторское (цитаты в кавычках; по журналу — ответы автора).
5. **Тип `decimal` и `double`, 23 декабря** — `LMX_blog/2026-12-23-common-type-is-lmx-tables-are-ours.md:13–21`: «устраивает первый вариант, скажи opus» (блок `text`, стр. 17–19). Итог в стр. 21 — «у пары `decimal` и `double` нет строки в таблице общих типов» — **не помечено** (итог файла, вероятно, решение автора, но в файле не назван).
6. **Дробная свёртка и точный десятичный счёт, 17 декабря** — `LMX_blog/2026-12-17-author-numbers-table-overflow.md:38`: «Вопрос про дробную свёртку остаётся за вами: оставить точный десятичный счёт или вернуть long double.» (в блоке `text`, стр. 37–38). **автор** (в файле — ответ автора агентам; слова «за вами» обращены к агентам).
7. **Ресурсы, итераторы, `yield`, `for`/`each`, `throws` против кода ошибки, `decimal` как текст** — в журнале `LMX_blog/2026-11-*` и `2026-12-*.md` по этим словам **не найдено** (поиск по `yield`, `each:`, `for:`, `освобожд`, `release`, `throws`, `код ошибки`, `error code`, `ресурс`). Совпадение только по `decimal` (`2026-12-09-dot-five-and-double-equals.md:16` — цитата из 1.3, «ordinary decimals 1.5»; не про текст).
8. **Адаптеры и провайдеры в журнале** — `grep -i адаптер|adapter|провайдер|provider|библиотек` дал 62 строки (2026-11-23 … 2026-12-23 и `q/`); значимые — выше (1–3). Слов «биндинг» в авторском смысле «binding of a C library» в журнале не найдено; «binding» в журнале — имена связывания (`Stable symbolic type bindings`, T07, отказано автором: «не делать» — `q/t07-symbolic-type-bindings-20261212.md:11`).

## Часть 3. Места в книге (`html/LMX_semantics.en.md`) и справке

| тема | место | текст (начало, дословно) |
| --- | --- | --- |
| 6.5 высокоуровневая обёртка | `html/LMX_semantics.en.md:830` (раздел `### 6.5.` строка 824) | «A high-level wrapper for a low-level routine defines ownership, borrow duration, null policy, bounds, element types, mutation, failures, and result. Raw machine interfaces remain on the L2 side. Numeric providers normally own backend initialization and release; user numeric code works through the declared value operations.» |
| 6.5 числа и контексты | `:826`, `:832` | «They include machine integers and floating-point types, `bigint`, `real`, and `decimal`…» (826); «A `decimal` context additionally specifies exponent limits and quantization.» (832) |
| 15.2 адаптеры | `:2675–2676` (раздел `### 15.2. Adapters and common call rules`) | «Adapters create ordinary callable Structures and use the common rules for types, grouping and argument passing.» |
| 15.2.1 адаптер как вызываемое | `:2682–2684` (`#### 15.2.1. Preserving the chosen callable's inputs`) | «An adapter is a callable that arranges a call to another target F, for example by binding some of its arguments in advance or changing their order.» |
| 15.18 провайдеры (криптография) | `:3299–3301` (`### 15.18. Cryptographic values and providers`) | «A selected provider implements primitives, controlled storage, and platform interfaces. The following names are semantic roles; a profile binds them to actual methods and type descriptions.» |
| 9.2.14 внешний ресурс | `:1539–1541` (`#### 9.2.14. Check an external resource`) | «The resource wrapper checks its lifetime and access rights. The descriptor type describes its representation.» |
| 10.1 `for` и `each` (таблица) | `:1615` (`| \`for\` |`), `:1616` (`| \`each\` |`) | `for`: «Initialize once; then repeat condition, body, and step in that order.» `each`: «Consume container elements or an explicitly selected iterator.» |
| 10.1 итератор | `:1620` | «An iterator produces an element with `yield` and completes through declared `throw: Stop`. `None` may be a genuine element. Other declared failures propagate normally.» |
| 7.7.1 итератор через два аргумента | `:1194–1196`, `:1205–1216` (`throw: Stop` в примере) | «The following example uses a retained declaration to obtain one item and a separate body to process it. `while` repeats the body, `throw: Stop` reports the producer's declared completion, and `catch` handles that exit so `break` can leave the loop.» |
| 10.3.1 отказы операции | `:1690` (`#### 10.3.1. Sharing a failure description`) | «Every selected operation exposes its finite list of recoverable failures at `target\throws`, including operators and system methods.» |
| 10.4 `yield` | `:1789` (`### 10.4. Restarting and suspending work`) | «`yield` returns a produced value while suspending its activation. The activation retains its inputs, namespace, and working values for resumption.» |
| guide: провайдер как DATA | `html/LMX_semantics_guide.en.md:687–696` | `PriorityProvider:` … `priorityCall :@PrioritySignature @(PriorityProvider\lookup)` — пример провайдера как группы |

Русские места: `html/LMX_semantics.ru.md:830` (6.5 — та же фраза по-русски: «Высокоуровневая обёртка низкоуровневой процедуры определяет владение…»), `:2676` и `:2683` (15.2, 15.2.1).

## Оговорки

- Журнал автора не содержит слов о `throws` против кода возврата, о `for:`/`each`/`yield` как источниках, о ресурсах, которые открываются и освобождаются, и о `decimal` как тексте (пункт 7). Это не значит, что их нет в документах — я их не искал вне `LMX_blog/`, `html/` и `docs/core_catalog/`.
- Дата `fb0be88ac` (2026-12-06, «html») — сообщение коммита не говорит, кто писал справку; по C-заголовку она генерирована.
