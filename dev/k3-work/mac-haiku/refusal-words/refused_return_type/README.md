# refused_return_type

Файл: `refused_return_type.lm2 (program, from programs/)`, исходник коммита 6487dcdc4 (ядро 213), правки только в шапке-комментарии, код не менялся.

**Что тест показывает (комментарий и фраза книги).** Comment: `return: int` in CODE is a return of a TYPE and must be refused by name (exit 11). Book: AGENTS.md:82 and the spec: result description in DATA, return action in CODE.

**Что отвечает переводчик 213 сейчас** (поколение 3, собранное продуктом 2; проверка 25 декабря 2026): Exit 11: the conversion table has no route from the TYPE of the value to the TYPE of the result int in RefusedReturnType\run. The comment asks for the refusal by name; the words name another rule.

**Решение.** WRONG REASON. The exit agrees; the words do not. The row keeps the intended expectation (refused:11 with the return-of-a-TYPE words, not yet given). The program is not changed: any change would be a different question.

Строка в `../ROWS.tsv`: `refused_return_type`.
