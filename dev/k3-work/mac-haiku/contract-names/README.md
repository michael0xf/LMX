# Имена в договорах: таблица арены и две фразы книги (mac-haiku, 26 декабря 2026)

База: origin/main e992498bb5. Патчи применяются к чистому снимку этой базы; общее дерево не менялось.

## Что в names.patch (10 файлов, 33 замены; номера строк в was-became.txt)
- Перенос правок html 49d9dd866d по словам: docs/spec/LMX_semantics.en.md и .ru.md, provenance/semantics-book.md, docs/spec/LMX_semantics_guide.en.md (два места: 38 и 140).
- Близнецы «общая / common таблица address → name» -> таблица арены: LMX_semantics.en.md:450, LMX_semantics.ru.md:451 (в списке было 448 и 862: там этой фразы нет, нашёл по тексту), LMX_semantics_guide.en.md:38,140; LMX_semantics_guide.ru.md:38,140,557 (38 сверх списка); TYPE_DECLARATION_FORMS.md:11,134; kernel-implementation.en.md:194,844; kernel-implementation.ru.md:182 (пара к en:194),808; reference/field-name-keys.md:32; L1_spec_en.md:76. Книга получила те же близнецы: страницы рендерятся из неё.
- Две фразы книги (просьба fable_pc): после «… gives 0.» / «даёт 0.» вставлено предложение про `bool` (EN и RU, дословно из html/LMX_semantics.*:227): LMX_semantics.en.md:489, LMX_semantics.ru.md:490, provenance/semantics-book.md:858 (EN) и :828 (RU).
- Абзац «Where does the result type come from?» / «Откуда берётся тип результата?»: в договоре и в книге (provenance/semantics-book.md) его нет ни в origin/main, ни в рабочем дереве. Он есть только в html/LMX_semantics.*:193. Ничего не добавлено.

## Не в основном патче (нужно решение)
- docs/spec/LMX_grammar.en.md:106,114 и LMX_grammar.ru.md:106,114: рендер из provenance/grammar.json. Без него check_docs падает (проверено). Вместе с grammar.json лежит в names-grammar.patch (8 замен в трёх файлах). С основным патчем check_docs проходит (exit 0).
- provenance/semantics-sources и другие исходные тексты автора, CORE.md: не тронуты.

## Проверки (снимок origin/main + names.patch)
- tools/build_semantics.py --check: exit 0.
- tools/check_docs.py: exit 0; с names-grammar.patch тоже exit 0.
- verify_documentation: tools/lmx_dev/docs_audit.py - библиотека без CLI; её команды check_docs и build_semantics --check (строки 287-289) прошли. Полный аудит не запускался.
- get_spec_rule читает индексированное рабочее дерево общего checkout, поэтому до слияния патча возвращает старый текст. Хеши до слияния: primitive-declaration-is-the-element 7c10b220ca3a58c544b2d0a31e00a553a20f9c7e1f21ba1133160d239695b7b8; name-representation-details fe9dd709686eb3b35ac682d9f5ba16a3189133e502d56c74b27e0f4e08986dc8; double-type f1f2887196595e20ec1a0cf2cc586b73cc613b68463847bac4020e6f8463ebd4. После слияния перечитать и сравнить.

Суммы ARCHIVE_MANIFEST не пересчитывались: их ставит mac-opus.
