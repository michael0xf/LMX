# refused_eq

Файл: `refused_eq.lm2 (test, from tests/)`, исходник коммита 6487dcdc4 (ядро 213), правки только в шапке-комментарии, код не менялся.

**Что тест показывает (комментарий и фраза книги).** Comment: LMX `:=` matches C `=`, LMX `=` matches C `==`; `==` is not an LMX operation and the translator refuses it. Book: LMX_semantics.en.md line 1162: "`==` itself is not an LMX operation, and the translator refuses it".

**Что отвечает переводчик 213 сейчас** (поколение 3, собранное продуктом 2; проверка 25 декабря 2026): Exit 9 at line 7: an expression that the rules of the operations refuse. Line 7 is `return: x == 1`.

**Решение.** MATCH on the place (line 7). The words are generic and do not name ==; a row that names == would need the translator to say it, which it does not yet. Row kept (exit 9).

Строка в `../ROWS.tsv`: `refused_eq`.
