# Массив элементом списка типизированного массива: вопрос до кода (233, 29 декабря)

`a :[3][2]int [1 2 3 4 5 6]`, затем `xs :[1][3][2]int [a]`. Что должно быть?

## Что сейчас
Обе дороги отказывают одними словами: «the Array does not take that shape: its written extents and the source's differ» (элементов в списке 1, а мест 6).

## Что сказано в книге (поиск mac-finder, `mac-finder/ARRAY-LIST-ELEMENT-20261229.md`)
- ARRAY_EXPRESSIONS:83: «`[arr2]` contains one whole arr2 reference. It does not flatten or copy arr2, … or add a dimensional claim to its element. … A typed rectangle `[2][2]int: [1 2; 3 4]` instead constructs one flat backing and validates equal row lengths. Both `[1 2; 3 4]` and `[[1 2] [3 4]]` are admitted row forms in that typed constructor.»
- ARRAY_STORAGE:750: «The grouping of a written list is its nested groups; the grouping of a typed Array is its axes.»
- Имя массива строкой типизированного конструктора нигде не названо.

## Варианты
- **А. Не берётся, слова точнее.** Строка типизированного конструктора это написанная группа или значение элемента; имя массива ни то ни другое. Отказ: «an Array is no element of a typed list: write its elements, or assign the row». Книгу не меняет.
- **Б. Берётся как строка.** Имя массива, чья форма равна оставшимся осям (`[3][2]`), даёт одну строку: элементы копируются, форма сверяется тем же правилом, что присваивание. Тогда `[a]` и `[[1 2] [3 4] [5 6]]` строят одно и то же. Это новое предложение в книге (ARRAY_EXPRESSIONS:83, про «typed constructor»).
- **В. Только `:[]@[]int`.** Список ссылок держит `a` как есть (уже сказано книгой, ARRAY_STORAGE:24); типизированный прямоугольник имён не берёт, как в А.

Моя рекомендация: **Б**, если книга может получить это предложение: копия в плоскую подложку это то же, что делают `:=` и объявление со значением, и отличать имя массива от написанной группы той же формы незачем. Если предложения в книге не будет, то **А**.

## От чего зависит
Без ответа код не пишу. Пункты 1 (указатели в интерпретаторе) и 3 (слова отказа) идут дальше.
