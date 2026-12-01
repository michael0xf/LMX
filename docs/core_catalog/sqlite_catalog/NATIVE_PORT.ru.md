# Договор LMX → C99 → SQLite

**Статус:** C-gates реализованы; LMX lowering/provider — REQUIRE_IMPLEMENTATION.
`native/sqlite_catalog.h` описывает C-only `lmx_sqlcat_call`, в котором первым
полем находится существующий `lmx_catalog_frame`. Это transport frame,
а не reinterpret_cast хранилища графа LMX и не новое физическое представление
`TypeRef`.

## Операции и позиционные аргументы

| operation | Gate | Аргументы |
|---|---|---|
| 0 | `lmx_sqlcat_open` | `file: UTF8 span`, `table: UTF8 span` |
| 1 | `lmx_sqlcat_begin` | `session`, `snapshot`, `ownerKey`, `sourceMode`, `graphLmx`, `coverageJSON`, `sourceDigest`, `createdUTC` |
| 2 | `lmx_sqlcat_fact` | `session`, `recordKey`, `kind`, `subjectKey`, `predicate`, `objectKey?`, `ordinal?`, `name?`, `typeLmx?`, `valueLmx?`, `evidence` |
| 3 | `lmx_sqlcat_commit` | `session` |
| 4 | `lmx_sqlcat_rollback` | `session` |
| 5 | `lmx_sqlcat_close` | `session` |

`operation` выбирает заранее известный descriptor преобразования. В LMX каждой
операции соответствует собственный прямой `c.lmx_sqlcat_*` вызов. Диспетчера
нативных функций по строковому имени нет.

`(copy(Model))` собирает поток полей в отдельный контейнер и не становится
лексическим владельцем скопированных методов. Поэтому binders получают
настоящего владельца через `parent(service\Open)` и `parent(projection\Next)`
и записывают `lower/source/project` непосредственно в поля этого владельца.
Эти поля объявлены без `dynamic`: обычное лексическое связывание не допускает
их подмены одноимённой переменной caller. Старый модификатор `private` удалён
из языка вместе со своей обёрткой в исходном графе; поэтому пути здесь имеют
вид `owner\lower`, `owner\source`, `owner\project`. Явная запись по этим путям
при сборке сохраняет прежние правила. Ссылки на методы сохраняют
своих настоящих родителей. Обычные DATA-результаты без методов (Receipt, Next,
набор ссылок порта) заполняются непосредственно через их собранные поля.
Изменяемые поля этих копируемых объектов имеют инициализаторы в существующих
объявлениях. Неинициализированные формалы остаются местами кадра; запись
native-результата не публикует их значения в исходный граф.

Именованные сигнатуры реальных DATA этих методов собраны в
[sqlite_catalog.lmx](../signatures/sqlite_catalog.lmx). Они описывают порядок
входов и результат; `SqlCatalogSqlPort` и `SqlCatalogFactsPort` по-прежнему
требуют свои интерфейсы из `models.lmx`. Совпадение сигнатур не реализует
непредоставленный lowering и не подтверждает исполнение LMX.

Для commit аргументный вектор из одного session создаётся через
`(copy(()); session)` через общий коллектор значений. Форма `(session)`
прозрачна в Expression и не подменяет такой вектор из одного поля.

Методы сохраняют выбранный lower в собственной CODE-local `activeLower`
перед его вызовом. Завершение и finally используют тот же provider даже
после повторного входа и изменения общего DATA обычной передачей аргументов.

В операции 2 `SqlCatalogOptionalBytes.present=0` и optional ordinal с present=0
превращаются в `LMXC_NONE`, затем SQL NULL. При present=1 bytes превращаются
в pinned/materialized `LMXC_SPAN`; ordinal — в проверенный `LMXC_SIGNED` int64.
Иное значение present отклоняется до входа в C. `name/typeLmx/valueLmx` — BLOB,
включая пустой BLOB. `objectKey` — UTF-8 индексный ключ, а не сырые байты имени.
В операции 1 runtime-graph требует присутствующий graph BLOB; host importer
пишет другой source mode через тот же SQL schema.

Вся span-память и generation cells удерживаются до возврата gate, в том числе
при возможных чужих callbacks в иных адаптерах. Этот gate callbacks не вызывает.
`SQLITE_TRANSIENT` копирует BLOB/TEXT до возврата bind. Указатель NULL с нулевой
длиной заменяется непустым адресом служебного байта **только для bind пустого
значения**: это предотвращает ошибочную замену пустого BLOB/TEXT на SQL NULL.
Перед bind длина проверяется относительно `INT_MAX`; преобразования с потерей
старших битов нет. Metadata TEXT имеет проверку UTF-8, overlong, surrogate,
диапазона кодовой точки и запрет NUL. BLOB такой проверки не имеет.

## Ресурс и ошибки

`open` возвращает `LMXC_RESOURCE` с native type `LMX.SqliteCatalogue.v1`.
`resource.native` адресует private C context, не опубликованный граф.
`owner` совпадает с frame owner. `result_generation` предоставляется managed
registry до вызова, удерживается всеми aliases/borrows и не лежит на временном
стеке. Проверка поколения сама по себе память не удерживает.

До успешного `finish` новый C context остаётся в `frame.acquired`. `finish`
переносит его managed Resource ровно один раз и обнуляет acquired. При любой
ошибке преобразования `release` вызывает `lmx_sqlcat_destroy(acquired)`.
После переноса `release` освобождает только frame и его leases.

`close` закрывает SQLite и оставляет context-tombstone живым, пока существуют
aliases. Повторный close допустим. Вызовы через закрытый context возвращают
SQLite MISUSE, а не читают освобождённую память. Managed registry вызывает
`lmx_sqlcat_destroy` ровно один раз после последней ссылки/lease. Этот destructor
также способен очистить незавершённую private transaction при неудачном finish.

Код возврата gate описывает admission/frame (`LMXC_*`). Отдельный
`frame.sqlite_status` — настоящий результат SQLite. **Оба** проверяются до
возврата успешного LMX значения; `LMXC_OK` при `SQLITE_BUSY` не означает успешную
запись. `frame.diagnostic` — скопированный текст; caller не удерживает указатель
на память уже закрытого SQLite handle. В успешных begin/append/commit нет
выдуманного результата данных: normal completion отражает выполненную операцию.

`finishCommit` имеет специальное обязательство: после SQLite OK он не выделяет
память, не допускает заново аргументы и не вызывает fallible пользовательский
код. Нативный gate уже сохранил status, а LMX receipt подготовлен до commit.
Ошибочный статус допускает обычный failure path, с повторным чтением состояния
БД при неопределённом результате I/O.

`cleanupOpen` получает заранее зарезервированный frame для session, поэтому
finally не начинает новую fallible admission/аллокацию. `cleanup` не бросает
новую recoverable ошибку поверх основной; оно сохраняет diagnostics на ресурсе
и завершает native lifetime через его штатный registry. Операторы L3
`synchronized`, блокирующее ожидание Message и скрытая замена callback на
Message здесь не используются.

## Graph provider

`SqlCatalogFactsBind` переиспользует cursor/open/next/close runtime-сервера,
но требует explicit ordinary `project` для преобразования `fact.fields`.
Старые nullable SQL fields не становятся новым presence envelope автоматически.
`basis` подтверждает настоящую root reference, owner/revision и полноту
graph/facts. `verify` возвращает 1 только для прежнего неизменившегося observation.

Канонический `sys\toLmx` и этот поток фактов наблюдают один граф. Закрытие cursor
освобождает его собственные удержания, но не делает уже опубликованный SQL
payload зависимым от cursor stack. IDs в таблицах локальны для snapshot;
все процессные адреса TypeRef, canonical-name pointers и native entry pointers
релокируются/представляются по существующему codec contract, не сохраняются
как долговечные числовые IDs.

Гарантия factsComplete требует перечисления всех полей, типов, ссылок,
повторений имён, комментариев/источников, retained grouping и выбранных tables
L3Thread. Отсутствующие resolution/call facts явно обозначаются unavailable
или not-analysed; каталогизация не запускает компилятор, чтобы «доказать» их.
Для большого графа поток может идти частями, но budget refusal отменяет
публикацию целиком. Прототип не публикует многопоточное глобальное состояние
под видом одного owner snapshot.
