# Для fable_pc

## Границы решения

1. Способ сборки библиотек из нескольких файлов под одним именем `number` остаётся за ядром. В документах сохранены обращения `number.decimal` и `number.bigint`. Способ сборки из них не выводится.
2. Правило выбора между одноимёнными подключёнными файлами из разных каталогов не вводилось.
3. Главный файл программы и внутренние корневые структуры общего графа ядра не переименовывались. В `html/textbook/Kukushka_Martyshka.md` около строк 928–934 и `html/textbook/textbook.ru.md` около строки 1955 показан путь `Application\Launch\start`. Подключения файла в этом примере нет. Путь сохранён как локальный.
4. Вопрос о `Standard:` в исходном задании снят последующим уточнением Opus в репозитории. Вызовы теперь начинаются с `standard.`. Сам файл относится к исходным материалам каталога. В текущем `build_c_catalog.py` нет шаблона `Standard:`. Однократное преобразование этого файла и расширений делает `apply_package_notation_docs.py --file-roots`, а генерация 26 остальных файлов использует `render_package`.

## Ожидания тестов

Тесты и сохранённые свидетельства не изменены. Для согласования с новой записью полезно отдельно проверить следующие места в `docs/core_catalog/tools`.

| Набор | Наблюдение |
|---|---|
| `test_package_notation.py` | Четыре несовпадения. После `include` ожидается `math\transform`. В двух случаях вымышленное имя `GumboNative` считается пакетом по суффиксу. Ещё один пример требует переписывать `result.kind` в локальное обращение. Теперь точка остаётся точкой. |
| `test_type_source_links.py` | Две проверки одного метода для `float_complex` и `double_complex` ожидают `typed/polynomial.lm2`. Объявления теперь в `typed/audio.lm2`. |
| `test_refresh_binding_aliases.py` | Три ошибки воспроизводятся также на инструментах исходного коммита. Фикстуры содержат старую обёртку `math:` и старую запись ссылок. Ошибки возникают в `test_group_removal_preserves_library_references_and_recomputes_coordinates`, `test_refresh_preserves_bodies_and_recalculates_every_location` и `test_type_refresh_does_not_invalidate_alias_outputs_when_keys_are_reordered`. На настоящем каталоге обновление 162 ссылок прошло с сохранением DATA и тел. |

В первом запуске 55 тестов участвовали также `test_typed_adapters`, `test_reading_examples` и `test_refresh_readable_types`. Отдельно прошли все 30 проверок `test_reading_links`, `test_signature_package_notation` и `test_build_method_help`. При чтении старых указателей справки учитываются координаты, записанные относительно файла.

При переносе примеров в `tests/doc_examples` следует сверить их с обновлёнными исходниками каталога. Список Finder пригоден для сверки страниц сайта.

## Другая диагностика

В `tools/check_docs.py` остаётся одна ранее существовавшая битая ссылка. Строка 815 файла `steps/docs-edits-log.md` ссылается на отсутствующий `LMX_blog/2026-12-17-waiting-endturn-short-sleep-no-wake.md`. Изменение журнала оставлено Opus.
