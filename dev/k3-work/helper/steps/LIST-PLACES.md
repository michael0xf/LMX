# Список мест контейнера (helper, 22 декабря 2026; шаг 4 «одного вопроса к клетке»)

Версия 2: учтены замечания fable_pc (четыре пункта) и ответ Фифса (его кадр от списка не зависит). Код пишу после этой записи.

## Что это

Для одного контейнера — массив записей PlaceEntry, по одной на место, в порядке объявления (позиция = size[0], как у before).
Строит его тело `before`, переделанное в построитель: один проход вперёд, те же проверки в том же порядке,
рекурсия по модификаторам пишет в тот же список. Из ScopeIndex список не строится: его порядок обратный (fill идёт
от последней клетки к первой), предикат другой (declaring по словам), а get отвечает 0 при kind = 0 и wanted = 0.

    PlaceEntry (этот шаг)
        name :@KernelLmx        имя, которое объявляет место
        cell :@@                клетка, которая объявляет место
        holder :@KernelLmx      контейнер, который держит клетку (то, что пишет state want_holder)
        head :@KernelLmx        голова объявления (state want_head)
        required, const, context :int   модификаторы (аргументы построителя, стартуют с 0)
        levels :size_t          кадры над клеткой (только у члена; у записи и объявления = 0)

- TYPE в записи на этом шаге нет (fable_pc, п. 3): block, open и before его не читают. Его пишет Q1, когда он переедет,
  вместе с полем state\found и known.
- Фифс: его кадр от списка не зависит, а объявленный TYPE (тот, что даёт Types\arena_spelling\system от головы) и
  cell ему нужны, когда он захочет общий список; holder и head ему не нужны.

## Копирование в state (пункт 2 fable_pc)

Ветка записи или объявления: head = 0, want_levels не трогается (как сейчас, :2077-2083). Ветка члена кадра: пишет
want_levels := levels (:2135). Так конечное состояние полей совпадает с последовательным циклом побайтно, без аргументов.

## Где лежит и ключ

- Таблица состояний обхода — своя: строки выделяются по одной и не переносятся (таблица хранит их адреса); ищутся по
  хешу адреса контейнера, корзины растут; освобождаются там же, где освобождается state\scopes. Нехватка памяти —
  «память коротка» для всего перевода, не молчаливый возврат к обходу.
- Ключ — контейнер. Модификатор, взятый как контейнер сам (флаги 0), — другой список, чем его клетки внутри владельца
  (флаги заданы). Внутренний список внешнему не переиспользуется.
- Флаги модификаторов — аргументы построителя, стартуют с 0, не со state\mod_* (каждый верхний вызов before начинает с 0).

## Чистота (проверить первым, пункт 4 fable_pc)

before не функция одного контейнера. structure(state head) ищет имя от state\method или state\origin вверх (место
обхода, а не место объявления) и оставляет state\named, state\rule, state\ambiguous. Поэтому:
(i) построитель сохраняет и возвращает эти три поля, чтобы не оставлять следов;
(ii) проверочная сборка на каждом вопросе считает старый ответ и сравнивает со списком: число мест и для нужной
позиции cell, holder, name, head, levels и три флага; отдельно сравнивает три поля state после старого вызова с их
значениями после нового;
(iii) при расхождении — остановиться и послать fable_pc: контейнер, метод спрашивающего и оба ответа.

## Порядок

1. Построитель, таблица и проверочная сборка. Ни один читатель не переведён, C тот же по построению. Расхождения
   списка с именами индекса печатаются для каждого контейнера: каждое — находка fable_pc, не сглаживать.
2. block и open читают список (имена по порядку; конечное состояние — из записи, без повторных вызовов).
3. before (позиционный вопрос = запись want_at; вопрос о клетке и рекурсия остаются).
4. Q1, Q3, Q4, Q5, Q7 по одному, с проверочной сборкой, которая считает оба ответа.

## Проверка каждого шага

- C побайтно тем же (хеш продукта против базы той же процедурой); счёт обращений — после каждого следующего куска.

## Stopped: the readers Q5 and Q1 on the list (helper, 23 December 2026, after the stage-1 check)

- **The cycle.** `occurrence` is called from `state_name_to_ref_lmx\structure` (walk.lm2, the `structure` method: the count of
  the name at each level, for the holders `state\method`, `state\origin` and their parents). The list builder
  `state_places_build` reaches `structure` through `state_view_to_ref_lmx\classify` and `state_head_to_ref_lmx`
  (`base`, `pointed`, `structure`). So if `occurrence` asked `state_places_ensure` for its holder, a holder whose list is still
  being built would build it again inside itself, and `state\named`, `state\origin`, `state\method` change in the middle of
  the build. The old scan has no such path.
- **The estimate.** The cell reads of `occurrence` (`Graph\cell_asked\fill`, each a name search through the name index)
  were about 16 % of the name searches made by the callers of `cell_asked` (helper's count, 22 December); on the profile of
  the head-e2 tree (10 673 samples) `cell_asked_fill` is 2.63 % of the time and its name searches are about 11 % of it. So the
  two readers together are on the order of 2–3 % of a translation, not more.
- **Stage 1 (kept in the work folder only, not shared):** the list holds every named cell with its kind, a disabled mark, and
  the old mark `included`; the four consumers skip the entries that are not included, and `want_at` stays an ordinal. The
  product of the stage-1 tool on the head-e2 input equals the standing tool's (36a0086a35da4d51). It adds entries and gains
  nothing by itself.
- **Decision (Opus, 23 December):** stop. Stage 1 is thrown away; Q5 and Q1 stay as they are; no second road for the
  re-entry. The finding is recorded here.

## The chain from the builder to occurrence (walk.lm2 on HEAD d132b46da; the lines of that file)

- `state_places_build\build` (2121): `classify(state head …, base(state head))` → `state_head_to_ref_lmx\base` (6771) →
  `state_head_to_ref_lmx\structure` (6790).
- `state_places_build\build` (2124, a head with `@` levels): `state_head_to_ref_lmx\structure` (6722).
- `state_places_build\build` (2126, no levels): `state_head_to_ref_lmx\pointed` (6793) → `structure` (6798).
- `state_head_to_ref_lmx\structure` (6722): `state_name_to_ref_lmx\structure(state tail)` (6734, 6762).
- `state_name_to_ref_lmx\structure` (6041): for each holder from `state\method` (or `state\origin`) upward through the parents:
  `state_holder_name_to_size_t\occurrence(state holder name -1 0 1 0 0)` (6062): the count of the Structures named `name` in
  that holder (frames 1); above one, the name is ambiguous at that level. Then `state_holder_name_to_ref_lmx\level`.

What the builder wants there: the TYPE that the head word of a frame names, as the walk sees it from its place (`state\method`,
`state\origin` and their parents), and whether that name is a single Structure on each of those levels. The record that the
builder is handed (the cell's name and kind) holds neither: both depend on the scope the walk stands in and on the other cells
of those levels. So the making of a list needs, for each level, the count of the Structures of that name, and it can take that
count from the cells of the level in its own pass over them (the pass it already makes), not by asking a list.
