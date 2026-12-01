# Dynamic binding source mirrors

Current canonical fixtures and pending observations remain selected by expectations.pending.json. Earlier source identities are recorded in ../history/binding_revision_2026-11-29/manifest.json; obsolete source bodies have been removed and replaced by structural current counterparts.

## Что проверяется

| Исходник | Наблюдения | Ожидание |
| --- | ---: | --- |
| `001_typed_own.lmx` | 1 | `dynamic: int: x` в DATA принимает 5 от обычного caller; запись собственного x=9 не меняет caller x; результат 95 |
| `002_computed_formal.lmx` | 2 | `dynamic: x` в DATA — один полноценный формал; explicit actual 7 даёт 8, omitted actual с caller x=12 даёт 13 |
| `003_computed_local.lmx` | 1 | `dynamic: x` в CODE — свой локал, не формал/alias; результат 95 |
| `004_external_place.lmx` | 1 | Принимающее x находится выше действительных DATA; caller x помечен dynamic; непосредственная запись видна в caller как 9 |
| `005_lexical_and_default.lmx` | 3 | Непомеченное лексическое x даёт 10; собственный dynamic-default сохраняет 7; explicit actual имеет приоритет и даёт 20 |
| `006_unmarked_missing.lmx` | 1 | Обычный пустой формал не заполняется caller-полем; достигнутый required отказывает |
| `007_source_write_permission.lmx` | 2 | Непомеченный caller разрешает чтение 5, но непосредственная динамическая запись в выбранное место отказывает |
| `008_fused_update.lmx` | 3 | Явные actuals для computed-type scale/bias; `[3 5 7]`, `[2 4 6]`, `[2 3 4]` |
| `009_fused_assignment.lmx` | 1 | Явные actuals для computed-type scale/bias; `[3 5 7]`, identity назначения сохранена |
| `010_matrix_bridge_models.lmx` | 3 | Обычные локальные объявления и явные пути при построении reverse Tensor, planar ComplexBuffer и CSR SparseMatrix |

`dynamic: x` одновременно объявляет поле с вычисляемым типом и разрешает
динамическое связывание. Отдельная не-dynamic форма такого объявления не
предполагается. В DATA это обычная позиция формала; reflection/signature/partial
должны сохранить позицию и исходное объявление. Тип поступает из admitted actual
или выбранного источника по общим правилам, а не заменяется универсальной
ссылкой `@`. В двух fused-примерах все actuals указаны явно, поэтому caller-name
lookup не используется, хотя объявление его допускает.

Matrix bridge fixture загружается вместе с
`docs/core_catalog/types/common_models.lmx`. Он проверяет построение обычных
Structures и их поля; native admission, подключение численной библиотеки
и фактический backend-вызов этим примером не утверждаются.

Принимающий `dynamic` разрешает overlay; обычный caller подходит для чтения и
заполнения собственного места. Для **непосредственной динамической записи**
нужен `dynamic` также у выбранного source-поля и все условия соответствующей
лексической записи, включая admission, const/immutable и lifetime. Собственный
формал или локал остаётся собственным даже при dynamic-source; copy-back нет.
Если source не допускает динамическую запись, запрещено незаметно выбирать
дальний источник, копию либо lexical fallback. Явный путь или явно переданная
ссылка подчиняются обычным правилам записи без дополнительной source-пометки.

## История четырёх L2 state-правок от 29 ноября

В `os/os_walk_values.lm2`, его намеренно испорченном `_const` control и
`os_twins/root_path_read_{os,unit}.lm2` прежнее чтение локального `last` через
`os_mix\last` заменено явным State actual и путём `State\last`. Вызываемый
метод явно записывает `state\last`. Конструкция метода, выбор os-ветви и
существующий протокол L2 entry сохранены. Source `dynamic` здесь не нужен.

В сохранённой L2 форме `fn` запись `State: state` использует тот же model-formal
admission, что существующий [lib_m_bump(Model: m)](../history/call_data_revision_2026-11-30/lib/lib_m.lm2).
[lib_owner::try_m](../history/call_data_revision_2026-11-30/lib/lib_owner.lm2) передаёт p, затем читает исходный p\y;
его ожидание vm=142421910 включает изменение p.y с 2 до 42. Следовательно,
этот договор передаёт admitted Structure с сохранением ссылки на объект,
а не создаёт независимую Structure-копию. Он согласуется с общей нормой:
ordinary passing копирует значение примитива и ссылку Structure/Array.
Это опора на ссылочное поведение старого ABI-договора, не подтверждение
современности fn-header или Model:m и не утверждение нового запуска.

Числовые ожидания сохранены: обычный win witness возвращает 7, default — 8;
unit twin — 7; испорченный win control возвращает 82, поскольку второй вызов
ошибочно даёт 47. Он остаётся отрицательным контролем вычисления. Старые TSV
строки с 7 описывают win-ожидание и сами по себе не доказывают универсальный
результат для любой os-ветви. Эти сохранённые байты не были новым прогоном; для современных замен действуют отдельные pending-записи.

Побайтовые исходники до изменения и прежние TSV сохранены в
[history/binding_revision_2026-11-29](../history/binding_revision_2026-11-29/).
TSV — список ожиданий, не журнал выполнения. Старые датированные утверждения
о прохождении не переносятся на изменённые файлы.

## Как получить действительную расписку

Десять новых sources — DATA-фрагменты с callable-описаниями, а не полные
launch-программы. Обычный уже работающий R0/handler должен получить нужные
данные и зависимости обычным способом и выполнить указанный LMX вызов.
Metadata entrypoint не разрешает пропустить root startup или придумать новый
loader. Использовать production P0/L2/L3 pipeline; не моделировать binder в
Python и не добавлять парсер. Четыре современные L2 замены зарегистрированы в current; исторический
entry/exit протокол к ним не применяется. После интеграции настоящего
production runner проверяются interpreter, native и переходы в обе стороны.

Нужны фактическое дерево P0, результат/диагностика достигнутой операции,
конкретный executable и хэши исходников. Для отрицательных случаев сверяется
именно обычный отказ из ожидания: таймаут, crash, произвольная ошибка синтаксиса
или неподдержанный runtime не означают успешный отрицательный тест. До такого
прогона сохраняется **NOT_RUN**, а найденная несовместимость реализации должна
быть показана, не скрыта изменением expected.

Общий охват и оставленные исторические совпадения описаны в
[аудите tests](../../BINDING_REVISION_2026-11-29.md).
