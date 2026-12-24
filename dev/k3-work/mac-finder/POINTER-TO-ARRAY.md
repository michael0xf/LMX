# Указатель на Array: что опирается на «`@[]T` — это `[]T`»

Запрос mac-numbers. Только чтение. Снимок: HEAD `8abd09409` (рабочая копия `lmx-dev/kernel-3/kernel/`; pull в этом сеансе не проходит, номера строк — по файлам на диске).

## Что установлено чтением

1. **Что такое «Array» для walk.** `Walk\arena_type_to_int\array` (`walk.lm2:~4116–4170`) проверяет только семейство `characters`. Массивы чисел — семейство `structure` с осями (`arrays.lm2:633`, `Types\arena_family_…\intern(arena Types\arena_to_ref_lmx\structure(arena) …)`). Поэтому в walk «Array» — это символьный Array, а не любой Array.
2. **Указатель и Array не совмещаются в одном TYPE.** Семейство одно: `pointer` или `characters`/`structure`. Значит условие `array(x) && pointer(x) = 0` равно просто `array(x)`: второе слагаемое ничего не отсекает. Весь «`!pointer`» в 24 местах (таблица C ниже) — мёртвый.
3. **Единственное место, где указатель на Array читается как Array.** `state_view_to_ref_lmx\classify` (`walk.lm2:3397–3412`): голова типа `@[]char` сводится к цели (символьному `[]char`), если семейство цели — `characters`. Комментарий над методом говорит, что `@[]T` — это `[]T` вообще, но код делает это только для символьной цели. Всё, что потом читает голову через `classify`, зависит от этого.
4. **Второе место, где указатель на Array проверяется явно.** `state_slot_text_to_int\array_size` (`walk.lm2:12797–12834`): если цель указателя — Array (`array(behind)`), то `sizeof` записывается как отказ «sizeof of a pointer to an Array». Здесь же комментарий: «a pointer to an Array is a pointer place … the walk reads its TYPE as the Array's». Проверка тоже только символьная.

## Таблица A: места, где указатель читается как Array (то, что придётся менять)

| file:line | метод | что делает | что предполагает |
|---|---|---|---|
| `walk.lm2:3397–3412` | `state_view_to_ref_lmx\classify` | голова `@[]char` → цель | цель — семейство `characters`; `@[]int` не сводится |
| `walk.lm2:12797–12834` | `state_slot_text_to_int\array_size` | отказ на `sizeof(@[]…)` | `array()` = символьный; `@[]int` не ловится |
| `builder.lm2:1194` | `arena_slot_to_int\dense_group` | `array(kind)=0 \|\| pointer(kind)≠0` → группа не плотная | указатель не Array; `!pointer` мёртв |
| `walk.lm2:1097–1100` | `state_element_to_ref_lmx\model` | модель элемента: указатель / Array по `array()` | элемент-указатель не сводится к элементу Array |
| `walk.lm2:1238–1248` | `state_array_lengths_to_int\admits` | допуск длин Array по `array()`/`pointer()` | только символьные Array входят в проверку длин |

Вне walk и builder: `arrays.lm2:81` (`target_fields\family = pointer`) и `admission.lm2:624–631, 678` (пары `wanted/given` семейств `pointer`/`characters`) читают семейство цели указателя и сравнивают с `characters`. Они предполагают ту же вещь: указатель на Array — это символьный Array в `characters`, а не отдельный TYPE.

## Таблица B: все места, которые спрашивают `arena_type_to_int\array` / `\pointer` (walk и builder, 95 строк)

Колонка «форма»: `ARRAY` — спрашивается `array(x)`; `POINTER` — `pointer(x)`; `ARRAY&&!POINTER` — оба в одном условии (см. таблицу C). Колонка «что делает» — по методу, в котором стоит строка.

| file:line | метод | форма условия | что делает (по методу и строке) | что предполагает |
|---|---|---|---|---|
| `walk.lm2:711` | `bare` | POINTER | `while: current != 0 && Walk\arena_type_to_int\pointer(arena current) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1049` | `of_type` | POINTER | `if: type = 0 // Walk\arena_type_to_int\pointer(arena type) = 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1052` | `of_type` | POINTER | `if: target = 0 // Walk\arena_type_to_int\pointer(arena target) != 0 // Walk\state_type_to_int\bare(state type) = 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1097` | `model` | ARRAY | `if: state\wanted != 0 && Walk\state_to_int\find(state) = 1 && state\found != 0 && Walk\arena_type_to_int\array(arena sta` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:1100` | `model` | POINTER | `if: held_one != 0 && Walk\arena_type_to_int\structure(arena held_one) != 0 && Walk\arena_type_to_int\pointer(arena held_` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1238` | `admits` | ARRAY | `if: receiver = 0 // source = 0 // Walk\arena_type_to_int\array(arena receiver) = 0 // Walk\arena_type_to_int\array(arena` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:1244` | `admits` | POINTER | `while: to_element != 0 && from_element != 0 && Walk\arena_type_to_int\pointer(arena to_element) != 0 && Walk\arena_type_` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1248` | `admits` | POINTER | `if: Walk\arena_type_to_int\pointer(arena to_element) != 0 // Walk\arena_type_to_int\pointer(arena from_element) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1287` | `shaped` | ARRAY | `if: receiver = 0 // source = 0 // Walk\arena_type_to_int\array(arena receiver) = 0 // Walk\arena_type_to_int\array(arena` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:1361` | `converts` | ARRAY | `if: into = 0 // from = 0 // Walk\arena_type_to_int\array(arena into) = 0 // Walk\arena_type_to_int\array(arena from) = 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:1367` | `converts` | POINTER | `if: to_element = 0 // from_element = 0 // Walk\arena_type_to_int\pointer(arena to_element) != 0 // Walk\arena_type_to_in` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1538` | `assigned` | POINTER | `if: element = 0 // shape = 0 // Walk\arena_type_to_int\pointer(arena element) != 0 // Walk\arena_type_to_int\structure(a` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1617` | `held` | POINTER | `if: element = 0 // Walk\arena_type_to_int\pointer(arena element) != 0 // Walk\arena_type_to_int\structure(arena element)` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1672` | `written` | ARRAY&&!POINTER | `if: Walk\arena_type_to_int\array(arena found) = 0 && Walk\arena_type_to_int\pointer(arena found) = 0 && Types\arena_type` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:1700` | `valued` | ARRAY&&!POINTER | `if: shown\type != 0 && Walk\arena_type_to_int\array(arena shown\type) = 0 && Walk\arena_type_to_int\pointer(arena shown\` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:1724` | `copied` | ARRAY&&!POINTER | `if: left_type != 0 && Walk\arena_type_to_int\array(arena left_type) != 0 && Walk\arena_type_to_int\pointer(arena left_ty` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:1726` | `copied` | ARRAY&&!POINTER | `if: left_type != 0 && Walk\arena_type_to_int\array(arena left_type) != 0 && Walk\arena_type_to_int\pointer(arena left_ty` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:1741` | `copied` | ARRAY&&!POINTER | `if: into != 0 && (Walk\arena_type_to_int\array(arena into) != 0 // Walk\arena_type_to_int\pointer(arena into) != 0)` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:1743` | `copied` | POINTER | `if: into != 0 && Walk\arena_type_to_int\pointer(arena into) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1745` | `copied` | ARRAY | `if: into != 0 && Walk\arena_type_to_int\array(arena into) != 0 && from = 0 && Walk\state_array_scalar_to_int\valued(stat` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:1747` | `copied` | ARRAY&&!POINTER | `if: into = 0 // from = 0 // Walk\arena_type_to_int\array(arena into) = 0 // Walk\arena_type_to_int\array(arena from) = 0` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:1753` | `copied` | POINTER | `if: held_one != 0 && Walk\arena_type_to_int\structure(arena held_one) != 0 && Walk\arena_type_to_int\pointer(arena held_` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1834` | `written` | POINTER | `if: Printer\arena_place\field(arena met\cell) = Printer\field\record && Walk\arena_type_to_int\pointer(arena met\type) !` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1881` | `written` | POINTER | `if: Walk\arena_type_to_int\pointer(arena met\type) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:1945` | `pointer` | POINTER | `if: held_type != 0 && Walk\arena_type_to_int\pointer(arena held_type) != 0 && Walk\state_to_int\find(state) = 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:2131` | `held` | ARRAY&&!POINTER | `if: Walk\arena_type_to_int\array(arena place_type) != 0 && Walk\arena_type_to_int\pointer(arena place_type) = 0` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:2134` | `held` | POINTER | `if: element != 0 && Walk\arena_type_to_int\structure(arena element) != 0 && Walk\arena_type_to_int\pointer(arena element` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:2237` | `held` | POINTER | `while: base != 0 && Walk\arena_type_to_int\pointer(arena base) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:2518` | `value` | ARRAY&&!POINTER | `if: listed != 0 && Walk\arena_type_to_int\array(arena listed) != 0 && Walk\arena_type_to_int\pointer(arena listed) = 0` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:2906` | `copies` | ARRAY&&!POINTER | `if: listed = 0 // Walk\arena_type_to_int\array(arena listed) = 0 // Walk\arena_type_to_int\pointer(arena listed) != 0` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:3019` | `cell` | ARRAY | `if: held_type != 0 && Walk\arena_type_to_int\array(arena held_type) = 0 && Walk\state_unset_to_int\arrayed(state (cast: ` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:3217` | `arrayed` | ARRAY&&!POINTER | `return: (cast: (int) (kind != 0 && status = 0 && Walk\arena_type_to_int\array(arena kind) != 0 && Walk\arena_type_to_int` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:3304` | `of` | ARRAY&&!POINTER | `if: made != 0 && Walk\arena_type_to_int\array(arena made) != 0 && Walk\arena_type_to_int\pointer(arena made) = 0` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:3314` | `result` | ARRAY&&!POINTER | `if: described != 0 && Walk\arena_type_to_int\array(arena described) != 0 && Walk\arena_type_to_int\pointer(arena describ` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:3405` | `classify` | POINTER | `if: read != 0 && Walk\arena_type_to_int\pointer(arena read) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:3453` | `filling` | ARRAY&&!POINTER | `if: into = 0 // Walk\arena_type_to_int\array(arena into) = 0 // Walk\arena_type_to_int\pointer(arena into) != 0` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:3673` | `spelled` | POINTER | `while: under != 0 && under != Types\arena_to_ref_lmx\lmx_pointer(state\arena) && Walk\state_model_to_ref_lmx\of_type(sta` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:4195` | `comparable` | POINTER | `if: Walk\arena_type_to_int\pointer(arena left) != 0 && Walk\arena_type_to_int\pointer(arena right) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:4200` | `scalars` | POINTER | `if: Walk\arena_type_to_int\number(arena left) = 0 && Walk\arena_type_to_int\pointer(arena left) = 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:4202` | `scalars` | POINTER | `return: (cast: (int) (Walk\arena_type_to_int\number(arena right) != 0 // Walk\arena_type_to_int\pointer(arena right) != ` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:4265` | `takes` | POINTER | `if: cell\integer = 0 // Walk\arena_type_to_int\pointer(arena pointer) = 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:4309` | `placed` | POINTER | `if: Walk\arena_type_to_int\pointer(arena left\type) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:6288` | `else` | POINTER | `if: (place_field = Printer\field\frame // (place_word != 0 && Printer\arena_name\composite(state\arena place_word) != 0)` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:6849` | `written_type` | POINTER | `while: held_type != 0 && Walk\arena_type_to_int\pointer(arena held_type) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:6981` | `own` | ARRAY&&!POINTER | `if: array_of != 0 && Walk\arena_type_to_int\array(arena array_of) != 0 && Walk\arena_type_to_int\pointer(arena array_of)` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:7111` | `else` | ARRAY&&!POINTER | `if: pointers = 0U && described_own != 0 && Walk\arena_type_to_int\array(arena described_own) != 0 && Walk\arena_type_to_` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:7227` | `else` | ARRAY&&!POINTER | `if: array_of != 0 && Walk\arena_type_to_int\array(arena array_of) != 0 && Walk\arena_type_to_int\pointer(arena array_of)` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:8910` | `index` | POINTER | `if: Walk\arena_type_to_int\pointer(arena held) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:8913` | `index` | POINTER | `state\byvalue := (cast: (int) (Walk\arena_type_to_int\structure(arena out\type) != 0 && Walk\arena_type_to_int\pointer(a` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:8917` | `index` | ARRAY | `if: Walk\arena_type_to_int\array(arena held) != 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:8956` | `indexed` | POINTER | `if: Walk\arena_type_to_int\pointer(arena held) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:8960` | `indexed` | ARRAY | `if: Walk\arena_type_to_int\array(arena held) != 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:8988` | `described` | ARRAY&&!POINTER | `if: given = 0 // Walk\arena_type_to_int\array(arena given) = 0 // Walk\arena_type_to_int\pointer(arena given) != 0` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:9043` | `foreign` | ARRAY&&!POINTER | `if: state\wanted != 0 && Walk\state_to_int\find(state) = 1 && state\found != 0 && Walk\arena_type_to_int\array(arena sta` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:9306` | `infix` | ARRAY | `if: outcome = 0 && (Walk\arena_type_to_int\array(arena left\type) != 0 // Walk\arena_type_to_int\array(arena right\type)` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:9316` | `infix` | POINTER | `if: kind != Operations\kinds\comparison // Walk\lmx_text_to_int\among(name "= !=") = 0 // (nothing = 0 && Walk\arena_typ` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:9349` | `else` | POINTER | `if: made = 0 // (Walk\arena_type_to_int\pointer(arena made) != 0 && Walk\arena_type_to_int\pointer(arena left\type) = 0)` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:9377` | `prefix` | ARRAY | `if: outcome = 0 && Walk\arena_type_to_int\array(arena held\type) != 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:9409` | `suffix` | ARRAY | `if: outcome = 0 && Walk\arena_type_to_int\array(arena held\type) != 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:9435` | `conditional` | ARRAY | `if: outcome = 0 && (Walk\arena_type_to_int\array(arena tested\type) != 0 // Walk\arena_type_to_int\array(arena first\typ` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:9448` | `conditional` | POINTER | `if: tested\type != 0 && Walk\arena_type_to_int\number(arena tested\type) = 0 && Walk\arena_type_to_int\pointer(arena tes` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:9482` | `member` | POINTER | `while: container != 0 && Walk\arena_type_to_int\pointer(arena container) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:9884` | `spelling` | POINTER | `while: taken != 0 && Walk\arena_type_to_int\pointer(arena taken) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:9914` | `merged` | POINTER | `if: Walk\arena_type_to_int\pointer(arena held) != 0 // Walk\arena_type_to_int\pointer(arena given) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:11445` | `else` | POINTER | `while: shape_type != 0 && Walk\arena_type_to_int\pointer(arena shape_type) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:11500` | `else` | ARRAY&&!POINTER | `if: formal_array != 0 && Walk\arena_type_to_int\array(arena formal_array) != 0 && Walk\arena_type_to_int\pointer(arena f` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:11526` | `else` | POINTER | `if: Walk\arena_type_to_int\pointer(arena given) = 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:11631` | `indexed` | POINTER | `if: Walk\arena_type_to_int\pointer(arena held) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:11634` | `else` | ARRAY | `if: Walk\arena_type_to_int\array(arena held) = 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:11651` | `else` | POINTER | `state\byvalue := (cast: (int) (Walk\arena_type_to_int\structure(arena element) != 0 && Walk\arena_type_to_int\pointer(ar` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:11754` | `asked` | POINTER | `while: type != 0 && Walk\arena_type_to_int\pointer(arena type) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:11875` | `opened` | POINTER | `if: met\hits = 1 && met\type != 0 && Walk\arena_type_to_int\pointer(arena met\type) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:11882` | `opened` | POINTER | `if: met\hits = 1 && met\type != 0 && Walk\arena_type_to_int\pointer(arena met\type) = 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:11931` | `spot` | POINTER | `if: state\root_cell = 0 && state\method != 0 && state\method\parent != 0 && state\root_used != 0 && Walk\arena_type_to_i` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:12182` | `square` | ARRAY | `if: base_seen = 1 && state\found != 0 && Walk\arena_type_to_int\array(arena state\found) != 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:12193` | `square` | POINTER | `if: held_element != 0 && Walk\arena_type_to_int\structure(arena held_element) != 0 && Walk\arena_type_to_int\pointer(are` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:12246` | `two_axes` | ARRAY | `if: held = 0 // Walk\arena_type_to_int\array(arena held) = 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:12524` | `framed` | ARRAY | `if: state\wanted != 0 && Walk\state_to_int\find(state) = 1 && state\found != 0 && Walk\arena_type_to_int\array(arena sta` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:12527` | `framed` | POINTER | `if: held_one != 0 && Walk\arena_type_to_int\structure(arena held_one) != 0 && Walk\arena_type_to_int\pointer(arena held_` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:12594` | `through_call` | POINTER | `while: shape != 0 && Walk\arena_type_to_int\pointer(arena shape) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:12826` | `else` | POINTER | `if: read != 0 && reading = 0 && Walk\arena_type_to_int\pointer(arena read) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:12828` | `else` | ARRAY | `if: behind != 0 && Walk\arena_type_to_int\array(arena behind) != 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:12834` | `else` | ARRAY&&!POINTER | `if: held != 0 && status = 0 && Walk\arena_type_to_int\array(arena held) != 0 && Walk\arena_type_to_int\pointer(arena hel` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:12856` | `else` | ARRAY&&!POINTER | `if: outcome != 0 // shown\type = 0 // Walk\arena_type_to_int\array(arena shown\type) = 0 // Walk\arena_type_to_int\point` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:12865` | `else` | POINTER | `if: Walk\arena_type_to_int\structure(arena element) != 0 && Walk\arena_type_to_int\pointer(arena element) = 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:13472` | `path` | ARRAY | `if: state\wanted != 0 && Walk\state_to_int\find(state) = 1 && state\found != 0 && Walk\arena_type_to_int\array(arena sta` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:13476` | `path` | POINTER | `if: element_model = 0 && element_type != 0 && Walk\arena_type_to_int\structure(arena element_type) != 0 && Walk\arena_ty` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:13966` | `else` | ARRAY&&!POINTER | `if: wanted_array != 0 && Walk\arena_type_to_int\array(arena wanted_array) != 0 && Walk\arena_type_to_int\pointer(arena w` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:14028` | `else` | ARRAY | `if: at < 64U && hidden_type != 0 && Walk\arena_type_to_int\array(arena hidden_type) = 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:14093` | `else` | ARRAY&&!POINTER | `if: formal_type != 0 && Walk\arena_type_to_int\array(arena formal_type) != 0 && Walk\arena_type_to_int\pointer(arena for` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |
| `walk.lm2:16050` | `row` | ARRAY | `if: word = 0 && kind != 0 && Printer\arena_place\field(arena valued) = Printer\field\literal && Walk\arena_type_to_int\a` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:16054` | `row` | ARRAY | `graphic :int (cast: (int) (Walk\arena_type_to_int\array(arena kind) != 0 // Walk\arena_type_to_int\link(arena kind) != 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `walk.lm2:16055` | `row` | POINTER | `if: graphic = 0 && Walk\arena_type_to_int\pointer(arena kind) != 0` | pointer(x) — семейство pointer; цель указателя не читается |
| `walk.lm2:16057` | `row` | ARRAY | `graphic := (cast: (int) (Walk\arena_type_to_int\array(arena aimed) != 0 // Walk\arena_type_to_int\link(arena aimed) != 0` | array(x) — только символьные Array (семейство characters); числовые Array (семейство structure, arrays.lm2:633) сюда не попадают |
| `builder.lm2:1194` | `dense_group` | ARRAY&&!POINTER | `if: Walk\arena_type_to_int\array(arena kind) = 0 // Walk\arena_type_to_int\pointer(arena kind) != 0` | array(x) — семейство characters; pointer(x) — семейство pointer; оба не бывают истинны сразу, поэтому «!pointer» здесь ничего не отсекает |


## Таблица C: спрашивают «array и не pointer» вместе (24 строки)

Все 24 строки — это подмножество таблицы B с формой `ARRAY&&!POINTER` (например, `walk.lm2:1672, 1700, 1724, 1726, 1741, 1747, 2131, 2518, 2906, 3217, 3304, 3314, 3453, 6981, 7111, 7227, 8988, 9043, 11500, 12834, 12856, 13966, 14093` и `builder.lm2:1194`). Предположение у каждой одно: `array(x)` истинно только для символьного Array, а указатель его не даёт, так что `!pointer` ничего не добавляет.

## Таблица D: сравнения семейства `pointer` вне walk и builder, которые читают цель

| file:line | что делает | что предполагает |
|---|---|---|
| `arrays.lm2:81` | цель указателя — семейство `pointer`? | указатель на Array читается через цель |
| `admission.lm2:624–631, 678` | пары `wanted/given` семейств `pointer`/`characters` | указатель на символьный Array совместим с `characters` |
| `types.lm2:1874, 1885` | указатель с размером указателя; цель — не `pointer`, не `structure` | цель указателя может быть Array (сравнение с `structure`/`pointer` семейств) |
| `graph_transfer.lm2:484, 510, 653, 666` | перенос указателя и его элементов между арен | семейство цели — `pointer`, размер `sizeof(@)` |
| `printer.lm2:298, 457, 888`, `writer.lm2:576`, `l1_emit_expr.lm2:744, 886`, `l1_graph.lm2:383, 398` | печать и запись указателя | указатель печатается как `@`-запись; Array за ним не разбирается |

## Что придётся менять, если у указателя на Array будет свой TYPE

1. `classify` (`walk.lm2:3397`): голову `@[]T` сводить к `[]T` для всех `T`, а не только символьных, или читать указатель как отдельный TYPE.
2. `array_size` (`walk.lm2:12797`): проверять «указатель на Array» по новому TYPE, а не через `array(behind)`.
3. `arena_type_to_int\array` (`walk.lm2:4116`): решить, что значит «Array» — символьный (как сейчас) или любой. От этого зависят все 95 строк таблицы B.
4. Условия `array && !pointer` (таблица C): если TYPE указателя на Array появится, `!pointer` станет значимым, и его надо проверить отдельно.
5. Места таблицы D, которые сравнивают цель указателя с `characters`/`structure`: они должны будут учитывать новый TYPE цели.

## Чего не сделано

- Не разобрал каждое из 95 условий по телу метода; описания колонки «что делает» — по имени метода и самой строке.
- Не проверял, какие места читают TYPE через `Types\item_to_ref_lmx\numeric` и `Records\value\type_of` для указателя на Array (в них указатель видно как `pointer`).
