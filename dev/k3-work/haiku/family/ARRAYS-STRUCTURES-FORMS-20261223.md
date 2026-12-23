# Таблица форм для массивов и структур (haiku, 23 декабря 2026)

Источник: `html/LMX_semantics.en.md` (разделы 11.2, 11.3, 12.1, 13.1, 14.1.1). Генератор ещё не написан: таблица для Опуса до генератора.
Ожидаемое значение в каждой ячейке выведено из цитаты; если цитаты нет, ячейка помечена как открытый вопрос.

| Форма | int (`[]int`, `[3]int`) | pointer (`@int`, `@[]int`) | Structure (`[]Point`) |
|---|---|---|---|
| Объявление | `arr :[3]int`: «an Array place requiring three int elements» (12.1.1). Ожидание: длина 3; значения не заданы, «does not guarantee zero-filled storage», поэтому тест пишет перед чтением. | `p :@[]int`: «a pointer place … without constructing the pointed Array» (12.1.1). Ожидание: массив не создан, пока нет цели. | «A structural element is nested under its Array» (12.1.1). Ожидание: каждый элемент — структура, вложенная в массив. |
| Чтение элемента | `arr[k]`: «check the final index once against 0 <= k < length» (12.1.5). Ожидание: элемент k; при k = length отказ индекса. | `p@` при `p :@int @arr[k]`: указатель «stores the descriptor reference and an explicit index» (12.1.5). Ожидание: `p@` равно `arr[k]`, в том числе после переноса хранилища. | `arr[k]\x`: «Indexing a[i] selects an array element» (13.1). Ожидание: поле x элемента k. |
| Запись | `arr[k] := v`: «Array assignment changes only elements» (12.1.4). Ожидание: элемент k равен v, длина не меняется. | `p@ := v` (разыменование, 13.1). `p := q` меняет адрес, не элемент: «checks address 16384; it does not store the integer» (11.3). Ожидание: `arr[k]` меняется только через `p@`. | `arr[k]\x := v`: «change the value in that existing typed source record» (14.1.1). Ожидание: меняется только поле x элемента k. |
| Адрес | `p :@int @arr[k]` (12.1.5). Ожидание: `p@` равно `arr[k]`. | `pp :@@int @p`: «pointer depth is arbitrary and finite» (12.1.5, 11.2). Ожидание: `pp@@` равно элементу. | `@arr[k]`: префикс `@` берёт адрес «a variable's place» (13.1). Ожидание: открыт, см. вопрос 3. |
| Копирование | `u := b`: «An actual Array copy has separate backing» (12.1.3). Ожидание: `u` равно `b`; позже `b[0] := 0` не меняет `u`. | `q := p`: «Store the admitted address in the pointer place» (11.3). Ожидание: `p` и `q` указывают на один элемент. | `s := t`, если имя структуры с любой стороны: «Its fields are assigned by position» (11.3). Ожидание: поля копируются по позиции, не по имени. |
| Список | `arr :[]int [1 2 3]`: «A named initialized instance» (12.1.1). Ожидание: длина 3, `arr[1]` равно 2. | `[]@` хранит «raw void-pointer addresses» (12.1). Ожидание: открыт, см. вопрос 1. | `[]Point: [...]`: «An anonymous initialized instance» (12.1.1). Ожидание: длина n; каждый элемент — структура с заданными полями. |
| Рост | Только динамический: `sys.resize(S,n)` меняет длину и сохраняет дескриптор; «Capacity is at least length» (12.1.4). Ожидание: `sys.capacity` не меньше длины; у `[3]int` ёмкости нет. | `p@` после роста: «follows relocated backing … without pointer repair» (12.1.5). Ожидание: `p@` равно `arr[k]` при k < новой длины. | Открыт, см. вопрос 2. |

Открытые вопросы для Опуса:
1. Форма списка указателей (`[]@int [...]`) в 12.1 не описана; `[]@` даёт сырые адреса.
2. Рост массива структур: какие значения получают новые элементы (в 12.1 не сказано).
3. `@arr[k]`: сказано «a variable's place» (13.1); считается ли элемент массива местом, которое можно адресовать.
4. Значения элементов нового фиксированного массива не заданы (12.1.1): тест пишет перед чтением — подтвердить.
