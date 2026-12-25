# bigint_into_pointer

Файл: `bigint_into_pointer.lm2 (test, from tests/)`, исходник коммита 6487dcdc4 (ядро 213), правки только в шапке-комментарии, код не менялся.

**Что тест показывает (комментарий и фраза книги).** Comment: a bigint field read into a pointer place of an Array of uint32_t is refused by the admission (exit 15), with no conversion row for these TYPEs. Book: LMX_semantics.en.md:181: pointer admission through the existing conversion table.

**Что отвечает переводчик 213 сейчас** (поколение 3, собранное продуктом 2; проверка 25 декабря 2026): Exit 15, a form is not written yet: a view is taken of a Structure or an Array 0 in BigintIntoPointer\run. The view is in the question itself, so the text cannot be made to reach it.

**Решение.** OBSTRUCTED: the admission is not reached; exit 15 kept; the row names the words.

Строка в `../ROWS.tsv`: `bigint_into_pointer`.
