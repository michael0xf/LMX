# Расписка 2: пункт 2, static_check.py на L2, после замечаний Sonnet (LMX-PORTS-HAIKU-RECEIPT-20261129-SONNET-01, пункт 2)

Пункт 2 не принят, Sonnet прислал 11 расхождений. Исправлено всё, кроме кириллического корня (пункт 8), который требует таблиц Unicode; по вашему указанию приближение не придумывал.

## Хеши (SHA-256)

- app/static_check.exe: 3c21c49bc691f4b653eae033cae2d916b7cf9bdae2d2f010df845268c88ade11
- app/static_check.lm2 (= sc_core.lm2 без переопределённых функций + sc_tail.lm2 без них + sc_v2.lm2 + sc_v3.lm2 + os_block_static.lm2): 1d02317fc42dacc29196272fec4f06425a12bcec2ce79f87490c065d3488f817
- app/sc_core.lm2: 7bb381c8a6942d32b3b217272e63b51951adb2b9babccea19a99e8faf78cd951
- app/sc_tail.lm2: da52f6599a81551cd4abde4310b84d2cfbf8565b08543eebdb2efc958b52e333
- app/sc_v2.lm2: d95a2d38adda882c09f11691b92597abe63044091334bf54ff8eb20e9c3bb13f
- app/sc_v3.lm2: fa4125f12af3edc3ae211c2ba7c0b6b868a064006893d587cde357f12de3c704
- app/os_block_static.lm2: 01ef112073181ea758c4e581270f3fc6c9c0fdd75c7e226bc9870a210a67b6d1
- app/assemble_static.py: e765b0f08c08f0831cac489787694ae3903c0acd3c0ff65a62f8d454569b9a65

Сборка: lmx-dev sandbox-build, completed, passed (второй раунд). Журнал: build2/lmx_dev/runs/sandbox-builds/20261129-061849-c41df5f2bd7a/output.log (строка built с SHA-256 3c21c49b…). Сборку Sonnet этой расписке не приписываю.

## Исправления по замечаниям Sonnet

1. Регистр расширений (`upper_ext_lmx`, `upper_ext_md`): поиск `.lmx` и `.md` без учёта регистра. Совпало.
2. Процентное кодирование с невалидным UTF-8 (`percent_invalid`): декодирование с заменой на U+FFFD; существование только для файла или каталога (kind 1 или 2). Совпало.
3. Разделители и пробелы (`lmx_formfeed`, `lmx_fs_space`, `lmx_nbsp_blank`): строки делятся по \n, \x0b, \x0c, \x1c–\x1e, U+0085, U+2028, U+2029; пробелы по фиксированному списку Python (9–13, 28–32, U+0085, U+00A0, U+1680, U+2000–U+200A, U+2028, U+2029, U+202F, U+205F, U+3000). Отступ считается в символах. Совпало.
4. `chain_steps`: поиск `owner\field` без перекрытия, как `re.findall`. Совпало.
5. `trailing_slash_file`: хвостовая косая черта отбрасывается. Совпало.
6. `md_order`: сортировка путей по частям (как pathlib на Windows, без учёта регистра по частям). Совпало.
7. `percent_nul`: NUL в ссылке даёт имя с U+0000 в сообщении (как \u0000 в JSON), путь считается отсутствующим. Совпало.
8. `lmx_cyr_root`: НЕ совпадает (см. ниже).

Прочее:
- `generated_utc` берётся из FILETIME с микросекундами; доля опускается при нулевых микросекундах (как Python). Формат проверен Sonnet-скриптом.
- Битый манифест: сообщение в stderr называет файл (`java_original_manifest.json: not one JSON object` и т. п.).
- Отказы по памяти: `static_run` возвращает 1 во всех случаях (`mask_code` и `stack_check` внутри возвращают 2, и их результат переводится в 1). Самой ситуации нехватки памяти не воспроизводил.
- Вывод JSON: собственный писатель строк (кавычка, обратная косая, управляющие символы, NUL-сентинел); совпадает с `json.dumps(ensure_ascii=False)` на всех случаях матрицы.

## Результаты

1. Матрица Sonnet (`sonnet-ports-20261129/matrix_p02.py`, без изменений, на моём шаблоне и моём exe): 34 случая, 33 SAME, 1 DIFF (`lmx_cyr_root`). Запуск через lmx-dev sandbox-build, журнал build2/lmx_dev/runs/sandbox-builds/20261129-061916-a62b10374b63/output.log.
2. Моя матрица `port_static_matrix.py` (26 случаев, на той же копии эталона): 26 PASS. Журнал build2/lmx_dev/runs/sandbox-builds/20261129-061948-2998b0ca1b7f/output.log.

## Блокер: пункт 8, `lmx_cyr_root` (нужно решение)

Python считает `\w` буквами и цифрами любых письменностей (`str.isalnum()` или `_`). Корень `MapЯ::` в эталоне даёт `project_definitions` 517, порт даёт 516 и STATIC_CHECKS_FAIL из-за неизвестных имён и ошибок разбора. Порт сейчас считает `\w` только ASCII.

Что есть в принятых инструментах: `selfbuild/tools/docs_unicode.lm2` содержит только `dt_decimal` (таблица Nd, Unicode 16.0.0, из UnicodeData.txt). Таблиц букв L* и цифр N* (для `isalnum`) нет. Приближения (например, «любой не-ASCII символ — буква») не делаю: они дадут ложные результаты для пунктуации и пробелов.

Варианты, решение за вами (и Sonnet):
(а) добавить по образцу `docs_unicode.lm2` ненадзорный помощник с таблицами категорий L* и N* (Unicode 16, из UnicodeData.txt с SHA-256 файла) и использовать его для `\w`, границ слов и идентификаторов;
(б) принять расхождение для не-ASCII идентификаторов и записать в расписке.

Тот же вопрос касается сортировки путей (сравнение без учёта регистра только для ASCII) и `\w` в идентификаторах child-строк.

## Подмена (то же предложение, но после решения по пункту 8)

Не предлагаю подменять до решения по `lmx_cyr_root`. Если выбран вариант (б): `static_check.lm2` и `static_check.exe` в `validation`; строка 26 `validation/README.md` → `docs/com.mtk.map/validation/static_check.exe`; `static_check.py` не удалять до приёмки на L3.

Основное дерево не менял; не коммитил и не пушил.
