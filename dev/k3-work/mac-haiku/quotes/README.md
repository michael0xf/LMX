# Опечатки в цитатах автора в docs/spec (mac-haiku, 26 декабря 2026)

Правило: READ.ME, раздел «Реплики автора», якорь author-words-without-slips. Меняются только явные опечатки клавиатуры; слова, порядок, смысл, термины, имена, код и стиль не трогаются; неясное слово остаётся как набрано с меткой [?].

## Патч (для mac-opus: в main не применён)
- quotes.patch: diff от origin/main 85fd9b30b7; `git apply --check` на HEAD чисто.
- was-became.tsv: 13 строк, 11 замен опечаток и 2 метки [?] (слово оставлено как набрано).
- candidates.tsv: 43 строки-кандидата (grep «…» рядом с автором или LMX_blog в docs/spec и provenance).

## Правки
- docs/spec/L2_L3_CODING_INSTRUCTION.md, строки 315, 326, 334, 447: 9 замен.
- docs/spec/CORE.md, строка 767: «ходв с ввигрышем» → «ход с выигрышем».
- Метки [?] (слова не меняются): «этим[?]» (315) и «непосредственны[?]» (334). Слепая проверка отклонила замены «этим» → «эти» и «непосредственны» → «непосредственных»: меняется окончание, это грамматика автора.

## Проверки
- tools/build_semantics.py --check: exit 0.
- tools/check_docs.py: exit 0.
Обе запущены на снимке origin/main с патчем. Снимок без индекса git, поэтому LF-проверка там покрыла 0 файлов; в основном дереве она покроет отслеживаемые.
verify_documentation (tools/lmx_dev/docs_audit.py) сам запускает эти две проверки (строки 287–289) и другие; полный аудит не запускался.
Слепая проверка 9 правок (один читатель, по тексту READ.ME): все 9 приняты. Пропущенных опечаток в цитатах этих двух страниц не найдено.

## Не тронуто
- provenance/ целиком (semantics-book.md, grammar.json, semantics-sources/): байт в байт.
- docs/spec/LMX_semantics.ru.md (7 строк с цитатами), LMX_semantics.en.md (5), LMX_grammar.ru.md (1), LMX_grammar.en.md (1): рендер из provenance (READ.ME, «Источники правил»); правка пропала бы при следующем рендере. Опечатки там те же, что в книге и grammar.json.
- docs/spec/FABLE_CLARIFICATIONS.md: часть общего архива spec.
- docs/spec/CORE.md, строки 774–776: цитаты английского текста книги (provenance/semantics-sources/l1.txt), не слова автора.
- «…» без слов автора или без опечаток: REVISION_2026-11-24.md:37, REVISION_2026-12-01_LMX.md:5, GENERIC_OPERATIONS.md:153, patterns/LMX_consistency_review.ru.md:60, kernel-implementation.ru.md:1057, kernel-implementation.en.md:1119.
- LMX_blog/, html/, READ.ME, AGENT_RULES.md, docs/spec/ARCHIVE_MANIFEST.json: не трогались.

## ARCHIVE_MANIFEST
Изменились байты docs/spec/L2_L3_CODING_INSTRUCTION.md и docs/spec/CORE.md. В docs/spec/ARCHIVE_MANIFEST.json есть запись только для L2_L3_CODING_INSTRUCTION.md (строка 150, path «L2_L3_CODING_INSTRUCTION.md»); CORE.md там не значится. Сумму этой записи пересчитывает mac-opus; я не трогал.

## Общее дерево
На момент проверки изменены не мной (12:38): docs/spec/LMX_semantics.en.md, docs/spec/LMX_semantics.ru.md, provenance/semantics-book.md. Патч их не касается.
