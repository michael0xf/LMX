# INDEXOF-WORD-20261228 (finder, для fable_pc через sonnet; только чтение)

Где искал: lmx-dev/kernel-3/tests, lmx-dev/kernel-3/programs, docs/runtime_server (*.lm2, *.lmx, *.md). Папки `examples` в репозитории нет. В tests/ вызовов `sys.indexof(` нет. Поиск `sys.indexof` без скобки дал 26 строк: 23 со скобкой (вызовы) и 3 комментария в начале файлов (sys_indexof.lm2:1, sys_indexof_absent.lm2:1, sys_indexof_book.lm2:1).

Правило классификации: «голое слово» — первый аргумент `@Word` (одно имя без пути `\` и без скобок). Путь `@(A\b)` — не голое слово. Повтор — в том же родителе (второй или третий аргумент) слово стоит как поле-ссылка больше одного раза (считаются ссылки-поля родителя, в том числе несколько ссылок в одном поле).

| файл:строка | первый аргумент | родитель | голое слово | повтор в родителе |
|---|---|---|---|---|
| programs/sys_indexof.lm2:10 | `@(Group\y)` | `@Group` | нет (путь) | — |
| programs/sys_indexof.lm2:11 | `@(Group\Inner)` | `@Group` | нет (путь) | — |
| programs/sys_indexof.lm2:12 | `@(Group\x)` | `@Group` | нет (путь) | — |
| programs/sys_indexof_absent.lm2:9 | `@(Other\y)` | `@Group` | нет (путь) | — |
| programs/sys_indexof_book.lm2:17 | `@IdxBookOne` | `@IdxBookGroup` | да | да: поля c и f ссылаются на IdxBookOne (2) |
| programs/sys_indexof_book.lm2:19 | `@IdxBookOne` | `@IdxBookGroup` | да | да (2) |
| programs/sys_indexof_book.lm2:21 | `@IdxBookOne` | `@IdxBookList` | да | да: поля a и b (2) |
| programs/sys_indexof_book_interpreted.lm2:17 | `@IdxBookLetterOne` | `@IdxBookLetterGroup` | да | да (2) |
| programs/sys_indexof_book_interpreted.lm2:19 | `@IdxBookLetterOne` | `@IdxBookLetterGroup` | да | да (2) |
| programs/sys_indexof_book_interpreted.lm2:21 | `@IdxBookLetterOne` | `@IdxBookLetterList` | да | да (2) |
| programs/sys_indexof_interpreted.lm2:10 | `@(Group\y)` | `@Group` | нет (путь) | — |
| programs/sys_indexof_interpreted.lm2:11 | `@(Group\Inner)` | `@Group` | нет (путь) | — |
| programs/sys_indexof_interpreted.lm2:12 | `@(Group\x)` | `@Group` | нет (путь) | — |
| programs/sys_indexof_names.lm2:20 | `@IdxNamesOne` | `@IdxNamesOther` | да | нет (1: поле c) |
| programs/sys_indexof_names.lm2:22 | `@IdxNamesOne` | `@IdxNamesTwins` | да | нет (1: поле b) |
| programs/sys_indexof_names.lm2:24 | `@IdxNamesOne` | `@IdxNamesTypes` | да | да: поле c (1) и поле d (2), всего 3 |
| programs/sys_indexof_names.lm2:26 | `@IdxNamesOne` | `@IdxNamesTypes` | да | да (3) |
| programs/sys_indexof_names_interpreted.lm2:20 | `@IdxNamesLetterOne` | `@IdxNamesLetterOther` | да | нет (1) |
| programs/sys_indexof_names_interpreted.lm2:22 | `@IdxNamesLetterOne` | `@IdxNamesLetterTwins` | да | нет (1) |
| programs/sys_indexof_names_interpreted.lm2:24 | `@IdxNamesLetterOne` | `@IdxNamesLetterTypes` | да | да (3) |
| programs/sys_indexof_names_interpreted.lm2:26 | `@IdxNamesLetterOne` | `@IdxNamesLetterTypes` | да | да (3) |
| programs/sys_indexof_nearer.lm2:11 | `@IdxNearOne` | `@IdxNearGroup` | да | нет (1: поле c; вложенная Structure IdxNearOne — не ссылка) |
| programs/sys_indexof_path.lm2:11 | `@(IdxPathOne\inner)` | `@IdxPathGroup` | нет (путь) | — |

## Три числа
- всего вызовов `sys.indexof(`: **23** (это все строки с `sys.indexof`; 3 строки-комментария без скобки не считаны
- по голому слову (первый аргумент `@Word`): **15**
- из них с повтором слова в родителе: **10** (sys_indexof_book 3, sys_indexof_book_interpreted 3, sys_indexof_names 2, sys_indexof_names_interpreted 2)

## Оговорки
- Классификация «голое слово» — моя, по записи первого аргумента; книги этого термина не определяют.
- Повтор считал по ссылкам-полям родителя так, как они записаны в файле; `d :@IdxNamesOne @IdxNamesOne` дает два вхождения в одном поле.
- Программы-пары (`*_interpreted`, `*_letter`) повторяют те же вызовы — они включены в счёт.
