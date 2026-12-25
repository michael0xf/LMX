# Соседи адресов и вызовов: что отвечает переводчик инструмента 217

Для mac-sonnet (разбор двух тихих ошибок интерпретатора, задача opus, 25 декабря 2026).

Инструмент: `build/mac-haiku/tool217/lmx` — копия из прогона mac-sonnet, ядро 9685b27632. Не пересобирался.
Способ тот же, что у `dev/k3-work/astra-web/books/check.py`: программа лежит как `examples/probe.lm2`,
корень — `Probe\run()`, рецепт — `program: examples` без компонентов ядра (короткий путь). Переводчик пишет C,
C компилируется флагами mac из `lmx.build`, продукт запускается. Запуск:

```sh
python3 -B dev/k3-work/mac-haiku/book-finds/run_finds.py [имя ...]
```

Ответ переводчика — `ок`, если он записал C; иначе код выхода инструмента и его слова.
Значение при запуске — код выхода продукта (то, что вернул `run`). Значения нет там, где переводчик отказал.

## Таблица: файл → ответ переводчика

| файл | ответ переводчика (код и слова) | значение при запуске |
| --- | --- | --- |
| `a01_int_local.lm2` (образец `04b`: `x :int`, `x := @Box`) | 11: the conversion table has no route from the TYPE of the value to the TYPE of the place x in Probe\run | — |
| `a02_double_local.lm2` (`x :double`, `x := @Box`) | 11: the conversion table has no route from the TYPE of the value to the TYPE of the place x in Probe\run | — |
| `a03_bool_local.lm2` (`x :_Bool`, контроль имени) | 11: the TYPE of the place names nothing _Bool in Probe\run | — |
| `a03b_bool_local.lm2` (`x :bool`) | 11: the conversion table has no route from the TYPE of the value to the TYPE of the place x in Probe\run | — |
| `a04_struct_field.lm2` (`Holder\y := @Box`, поле `y :int`) | 11: the conversion table has no route from the TYPE of the value to the TYPE of the place Holder\y in Probe\run | — |
| `a05_method_input.lm2` (`m:` пишет `v := @Box` во вход `required: v :int`) | 11: the conversion table has no route from the TYPE of the value to the TYPE of the place v in Take\m | — |
| `a06_array_element.lm2` (`b :[3]int`, `b[0] := @Box`) | 11: the conversion table has no route from the TYPE of the value to the TYPE of the place in Probe\run | — |
| `a07_group_assign.lm2` (`(x y) := (@Box 0)`) | 11: the conversion table has no route from the TYPE of the value to the TYPE of the place x in Probe\run | — |
| `a08_plus_assign.lm2` (`x :int 0`, `x += @Box`) | 15: an operation whose operands only a conversion joins += in Probe\run | — |
| `a09_decl_int_address.lm2` (`x :int @Box`) | 11: the conversion table has no route from the TYPE of the initial value to the declared TYPE x in Probe\run | — |
| `a10_decl_double_address.lm2` (`x :double @Box`) | 11: the conversion table has no route from the TYPE of the initial value to the declared TYPE x in Probe\run | — |
| `n01_cast_uintptr.lm2` (`x := (cast: (uintptr_t) @Box)`) | ок | 1 (программа возвращает 1, значение x не выводит) |
| `n02_pointer_place.lm2` (`p :@int`, `p := @Box`, `Box: 1`) | 11: the conversion table has no route from the TYPE of the value to the TYPE of the place p in Probe\run | — |
| `n02b_pointer_structure.lm2` (`Box` — структура, `p :@Box`, `p := @Box`) | ок | 1 (программа возвращает 1, значение указателя не выводит) |
| `n03_zero.lm2` (`x := 0`) | ок | 0 |
| `b01_uses_input.lm2` (тело читает `x`, вызов `F\calc()` без входа) | 11: the call does not supply a required input x in Probe\run | — |
| `b02_no_use_input.lm2` (тело не читает `x`, вызов без входа) | 11: the call does not supply a required input x in Probe\run | — |
| `b03_named_actual.lm2` (`F\calc(x := 5)`) | ок | 5 |
| `b04_required_initial.lm2` (`required: x :int 5`, вызов без входа) | 11: the call does not supply a required input x in Probe\run | — |
| `b05_two_required_one_given.lm2` (два входа в одной строке `required: x :int y :int`, дан один) | 15: A name that is not declared here is not written yet. y in F\calc | — |
| `b05b_two_required_lines.lm2` (два `required:` строками, дан один) | 11: the call does not supply a required input y in Probe\run | — |
| `b05c_two_required_block.lm2` (блок `required:` с двумя именами, дан один) | 11: the call does not supply a required input y in Probe\run | — |
| `b06_call_inside_method.lm2` (метод `helper` вызывает `F\calc()` без входа) | 11: the call does not supply a required input x in Probe\helper | — |
| `b07_passed_code.lm2` (`F\calc(Helper\one())`, вход — код) | ок | 4 |

## Что видно

- **Адрес в место любого вида** (`int`, `double`, `bool`, поле структуры, вход метода, элемент массива, групповое
  присваивание, объявление с адресом) переводчик отказывает кодом 11: нет маршрута преобразования из типа значения
  в тип места. Это та же ошибка, что `x :int` + `x := @Box`: интерпретатор кладёт адрес, переводчик отказывает.
- **`+=` с адресом** — не 11, а код 15 («операнды соединяет только преобразование»).
- **Вызов без обязательного входа** отказывает кодом 11 «the call does not supply a required input x»:
  и когда тело читает вход (b01), и когда не читает (b02), и с начальным значением у входа (b04), и изнутри метода (b06).
  Это вторая ошибка: интерпретатор исполняет такой вызов.
- **Два входа:** одной строкой `required: x :int y :int` переводчик не понимает (код 15, «y не объявлено»).
  Двумя строками или блоком оба входа объявлены; при одном данном отказ кодом 11 «does not supply a required input y».
- **Именованный актуал** (`F\calc(x := 5)`) и **переданный код** (`F\calc(Helper\one())`) переводятся, значения 5 и 4.
- **Указатель в место-указатель** переводится, когда цель — структура (n02b). Для `Box: 1`, то есть значения, а не
  структуры, переводчик отказывает кодом 11 (n02).
- **Разрешённые соседи:** `(cast: (uintptr_t) @x)` переводится (n01), `0` переводится (n03).

## Оговорки

- `_Bool` в этом инструменте не имя типа: переводчик отвечает «names nothing _Bool» (a03). Логический тип в книгах и тестах
  называется `bool` (`interpreter_check.lm2:189`); адрес в `bool` тоже отказан кодом 11 (a03b).
- В `n01` и `n02b` программа возвращает 1, а не записанный адрес: код выхода не покажет значение адреса. Ответ переводчика — `ок`.
- Значения при запуске есть только там, где переводчик записал C. Программы, которые он отверг, интерпретатором здесь не запускались.
- Программы прошли синтаксис парсером `kernel-3` (`check_file`, фаза syntax); ответы переводчика — это ответы инструмента 217.
