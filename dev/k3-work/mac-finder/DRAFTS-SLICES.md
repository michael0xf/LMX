# Черновики срезов (232): четыре формы

Искал в dev/k3-actors, dev/k3-work/astra-web, lmx-dev/redesign/astra, docs/tasks, docs/spec/examples, html (книга).

1. **срез или строка многомерного Array (slice_row)** — есть: `dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md:208` — «Not written: a slice or an index row of an Array of several axes (slice_row; walk.lm2 :11325)». Черновик считает это незаписанным.
2. **срез Array, владеющего экземплярами Structure** — есть: там же, :208 — «an Array that owns its instances (interpreter.lm2 :4366, :4486)». Не записано.
3. **записанный список или другой срез источником записи в срез** — есть: там же, :208 — «a written list or another slice as the source of a store (walk.lm2 :6785, :6793)». Не записано.
4. **срез в Array записанной длины `b :[3]int a[0:3]`** — частично: там же, :208 — «a slice given to an Array of a written extent (walk.lm2 :11670)» — не записано. Книга: `html/LMX_semantics.ru.md:2522` — «Срез и массив с фиксированной длиной сохраняют размер.» Прямого примера `a[0:3]` с `[3]int` в книге я не нашёл.

Вне этих четырёх: `docs/spec/examples/assignment_forms/README.md:8, :141` — правило среза `.:` (broadcast длины 1); `WALK-NOTES-20261222.md:2636–2637` — `slice(source begin end)` строгий профиль (`0 <= begin <= end <= length`).

Общий вывод: черновики прямо называют все четыре формы незаписанными; примеров записи не нашёл.
