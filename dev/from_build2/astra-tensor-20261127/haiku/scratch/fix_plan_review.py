# Exact-match corrections of plan-review.md (haiku, stage B). Writes only the review file.
import sys

P = 'C:/Nyasha_Planet/LMX/build2/astra-tensor-20261127/haiku/plan-review.md'
s = open(P, 'rb').read().decode('utf-8')


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit('FAIL: %r found %d, expected %d' % (old[:60], n, count))
    s = s.replace(old, new)


rep('(1.24) | ✔ |', '(стр. 24) | ✔ |')
rep('3907–3920, 4133–4139) (1.26, 4.2) |', '3907–3920, 4133–4139) (стр. 26; раздел 4.2) |')
rep('| `lm_graph_emit_tree` (1.26) |', '| `lm_graph_emit_tree` (стр. 26) |')
rep('| `lmx_expr_row` (1.26) |', '| `lmx_expr_row` (стр. 26) |')
rep('`select_call`, `call_selected`) (5) |', '`select_call`, `call_selected`) (раздел 5) |')
rep('1729–1815` (1.28, 4, 5) |', '1729–1815` (стр. 28; разделы 4, 5) |')
rep('`lmx_graph_run.lm2:6066–6276` (1.27) |', '`lmx_graph_run.lm2:6066–6276` (стр. 27) |')
rep('(4.1) | ✔ | Ожидаемые функции', '(раздел 4.1) | ✔ | Ожидаемые функции')
rep('`selfbuild/tools/build.lm2:4511–4534` (экспорты) (4.1) |', '`selfbuild/tools/build.lm2:4511–4534` (экспорты) (раздел 4.1) |')
rep('`tools/suite.lm2:1–27, 1745–1846` (3) |', '`tools/suite.lm2:1–27, 1745–1846` (раздел 3) |')
rep('| `tests/full-suite.tsv` (3) |', '| `tests/full-suite.tsv` (раздел 3) |')
rep('регистрация не найдена (3) |', 'регистрация не найдена (раздел 3) |')
rep('| `expr_p17` (3) |', '| `expr_p17` (раздел 3) |')
rep('(`tools/lmx_dev/catalogue.json`, 25 записей) — все 25 существуют', '(`tools/lmx_dev/catalogue.json`, 24 записи) — все 24 существуют')
rep('Пункт 11.6 и раздел 12: «Первый сквозной результат» включает', 'Раздел 12 плана («Первый сквозной результат», строка 172) включает')
rep('Этапы 5 и 6 в тексте плана сами по себе не зависят от ядра; зависимость от ядра задаёт только §29.10.',
    'В тексте плана этапы 5–6 к ядру не привязаны; привязку задаёт только §29.10.')

open(P, 'wb').write(s.encode('utf-8'))
print('corrected')
