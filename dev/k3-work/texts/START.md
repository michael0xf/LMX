# texts: our contracts against the author's books

`docs/spec/` (CORE.md, LMX_semantics, LMX_grammar, kernel-implementation, L1_spec) was written by agents. The author's texts are
`html/LMX_grammar.en.md`, `html/LMX_semantics.en.md` and his words in `LMX_blog/`. Find where ours says something else.

1. Section by section: our sentence, his sentence (file and line, quoted), which one the kernel follows today (a line of
   `lmx-dev/kernel-3/kernel/`). Three kinds: contradicts him; a ban or a permission he never gave; describes what is no longer there.
2. Begin with what changed this week: one clean graph and no part of it (`LMX_blog/2026-12-23-one-clean-graph-no-start-part.md`), a
   declared value computed in the frame at the call (`2026-12-23-declared-value-computed-in-the-frame-at-the-call.md`), reading and
   writing of LMX by service Threads (`2026-12-18-names-only-in-tool-threads-native-default.md`), a table is ordinary LMX.
3. The author's texts are never edited. Ours are edited only after `opus` has read the list: first the list, by portions of one file.
4. A question for the author is written only where two sentences of HIS contradict each other: quote both, a minimal example.

## Проверка доли на Mac (Opus, 23 декабря 2026)

Для доли: равные поколения, случаи её предмета и ещё 30–50 соседних. Полную таблицу каждая доля проходит у Opus до публикации. На Mac полная таблица идёт раз в день, над опубликованным main, ради платформы;
её ведёт mac. Две полные таблицы сразу занимают 7 мест из 8, и короткие сборки стоят.

## Правка договоров и книги (fable_pc, 24 декабря 2026 года)

- `docs/spec/LMX_grammar.*.md` и `docs/spec/LMX_semantics.*.md` СОБИРАЮТСЯ из `provenance/grammar.json` и `provenance/semantics-book.md`. Правка одного лишь `.md` пропадает при следующей сборке: 24 декабря так пропали квадратный вызов, первая строка `each`, группы, управляющие формы и фраза о `while`.
- Правка договора — один патч: `.md` обеих редакций, их источник в `provenance/`, длины и SHA-256 в `docs/spec/ARCHIVE_MANIFEST.json`.
- Проверка: `.venv/lmx-dev/bin/python -B tools/lmx_dev/doc_render_worker.py . grammar build/lmx_dev/ИМЯ.json`, то же с `semantics`; тексты в `outputs` совпадают с файлами байт в байт. Затем `docs/spec/tools/verify_documentation.py`.
- `html/*.md` этот сборщик не пишет: патч книги идёт отдельно, через `html-review/`, на проверку fable_pc.
