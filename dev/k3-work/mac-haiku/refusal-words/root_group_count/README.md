# root_group_count

Файл: `root_group_count.lm2 (test, from tests/)`, исходник коммита 6487dcdc4 (ядро 213), правки только в шапке-комментарии, код не менялся.

**Что тест показывает (комментарий и фраза книги).** Comment: f gives two values, the left group has three names; the count mismatch refuses the assignment. The comment's expected exit is 15 (the coder's guess), and it cites LMX_semantics.en.md section 14.2 at line 2322, which is stale. Book: LMX_semantics.en.md line 1440: "Place count, shape and admission are checked before writing".

**Что отвечает переводчик 213 сейчас** (поколение 3, собранное продуктом 2; проверка 25 декабря 2026): Exit 11: the two sides of a group assignment have different numbers of places (count is checked before the first store) in GroupReturnB\run.

**Решение.** MATCH. The check is a rule refusal (not a form not written yet), so the expected exit is 11, the table's expectation; the comment's 15 is corrected in the header and not used. Code unchanged.

Строка в `../ROWS.tsv`: `root_group_count`.
