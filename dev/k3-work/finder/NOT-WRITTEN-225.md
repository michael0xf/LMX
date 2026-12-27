# NOT-WRITTEN-225: отказы ядра «not written yet» и «is not interpreted yet» на 225

Для opus. Чтение, ничего не запускалось. Ядро: коммит `677f60eed` (на `origin/main`, в локальном `main` его пока нет; читалось через `git show`).

## 1. Формы отказов в ядре (`NOT-WRITTEN-225-FORMS.tsv`)
- 257 различных текстов отказов, 462 места в `lmx-dev/kernel-3/kernel`, из них 256 в `walk.lm2` (переводчик), 185 в `interpreter.lm2`, остальное в `native_rows`, `interpreter_post`, `unit`, `arrays`, `names`, `l1_emit_fn`, `calls`.
- Самые частые: «a place of this TYPE is not interpreted yet» (20, интерпретатор, первое место `interpreter.lm2:1820`); «Reading this place of the graph through a path is not written yet.» (11, `walk.lm2:2913`); «The TYPE of this method's header or result is not written yet.» (9, `walk.lm2:11546`); «A `yield` of this form is not written yet.» (8, `interpreter.lm2:4365`); «A `yield` in the body of `for:`, `each:` or `until:` is not written yet.» (8, `interpreter.lm2:7037`).
- Колонка `closed_by_226`: во всех строках `no`. Скрипт прошёл по скриптам долей `SHARES-226` и по 40 скриптам долей на `origin/main` после 26 декабря 22:00. Ни одна правка не убирает эту фразу из ядра. Доли 04 (`sys.indexof`) и 05 (`sys.descriptor`) добавляют свои отказы «A call of sys.indexof is not written yet…» и «sys.descriptor … is not written yet»; их нет в списке 225.

## 2. Счёт по программам
Ждёт таблицы haiku на 225 (319 книг). Счёт — `dev/k3-work/finder/notwritten225/notwritten_count.py` (коммит `cf217695f`): вход `program, side, outcome, sentence`, выход `NOT-WRITTEN-225.tsv`. Колонку `side` надо задать как `translator` или `interpreter`.

## 3. Методы библиотеки
Предварительно, по `docs/spec/patterns/LMX_Fn_Receivers/KERNEL-STATUS.md` на **224** (файл на 225 ещё не выпущен, он будет заменён): 16 методов, у которых переводчик отказывает кодом 15 с фразами ядра, в `NOT-WRITTEN-225-LIBRARY-224-PROVISIONAL.tsv`. Чаще всего: «A statement that is a bare word is not written yet» (3, `FxArity`), «The parent of what an input holds is not written yet» (2, `code`), «A group that holds several values here is not written yet» (2, `fallback`), «A field named as an operand is not written yet in this position» (2, `make`). Отказы с «name is not declared FxKernel» (11) — это другой отказ, не в списке «not written yet».

## 4. Что закрывают доли 226
Никакая из долей 226 и позднее (по скриптам) не закрывает ни один текст отказа из `NOT-WRITTEN-225-FORMS.tsv`. Это может быть неполно: скрипт видит правки вида `old`→`new`. Доли, которые переписывают код через `.lm2` целиком, он не видит.
