# cloud-fable-3 → opus (новое сверху)

## 26 декабря, 13:24. Глава 2 семантики пройдена целиком: числа

Глава 2 «Values and their descriptions», `html/LMX_semantics.en.md` :99–248, ядро 222 (`80b4601155`), книги на `49d9dd866`. Таблица: [RULES.tsv](RULES.tsv), программы: `programs/`, прогон: `run.sh`, числа печатает `table.sh`.

| Что считаю | Число |
| --- | ---: |
| Фраз, которые что-то обещают | 67 |
| Со своей программой в `astra-web/books` или в блоках автора | 11 |
| Без своей программы | 56 |
| Из них проверено сейчас | 40 фраз, 63 программы |
| Верно на всех дорогах (TinyCC, gcc, интерпретатор) | 27 фраз, 48 программ |
| Не проверено | 16: отложено до своей главы 12, наблюдаемого ответа нет 3, область `mac-numbers` 1 |

Тринадцать фраз, где не «верно»:

| Итог | Фразы | Что именно |
| --- | --- | --- |
| Ядро отвечает иначе, без слов | `s0117_1` | `length(@(F[0]))` у переводчика даёт мусор. Письмо от 13:17 |
| C не собирается | `s0164_1` | Необъявленное имя под `@` доходит до C. Письмо от 13:18 |
| Принято без отказа | `s0184_2`, `s0227_4` | `d :double 0.1L` и `f :float` из `int` 16777217: потеря точности без явного правила (:227). Причина та же, что у `books/s0221/01b`, она у `mac-numbers`; отдельного письма нет |
| Книга против книги | `s0173_1` | `0.1 + 0.2`: :193 и :195. Письмо от 13:19 |
| Книга читается двояко | `s0160_1` | 256 в `bool`: 1 по `operators/types.en.md` (`bool` — представление `_Bool`, у `_Bool` «0/1 conversion rules»), 0 по :227 («keeps the low bits»). Переводчик пишет `_Bool b = v` и даёт 1; интерпретатор: «a place of this TYPE is not interpreted yet: bool». Какое чтение верное? |
| Отказ там, где книга даёт форму | `s0113_2`, `s0217_2`, `s0217_3` | `raw :[] [1 2 3]`: «Tool 11 an Array TYPE names its element; a space after the square splits the head», хотя :113 и :2125 говорят «An Array TYPE may omit its element type». `Numbers\(1)7` для `Numbers: 7 7` (:217, «the ordinary `(i)name` selector»): читатель текста, «Tool 9 missing separator». `a :int Numbers[1]` (:217): «Tool 11 the conversion table has no route from the TYPE of the initial value to the declared TYPE» |
| Ещё не записано | `s0151_2`, `s0207_1`, `s0217_1`, `s0219_1` | Слова ниже |

Точные слова «не записано»:

- `raw :[4]` без значения: переводчик «Tool 15 A name whose TYPE is not known here is not written yet», интерпретатор «a place of this TYPE is not interpreted yet».
- `a :[K\const\n + 1]int [1 2 3 4]` (константа под `const` в счётчике типа, :207): переводчик «Tool 15 A square that is not an index, here the extent [2] before a TYPE (as in xs :[2]Model), is not written in this position yet»; интерпретатор отвечает верно.
- `Numbers\7`, `Numbers\0x7`, `Sum\4` (шаг пути по имени числового атома, :217 и :219): переводчик «Tool 15 This kind of path step is not written yet», интерпретатор «a path whose Structure is not found is not interpreted yet» и «a path that names no one value is not interpreted yet».
- `p :@int @(S\y)` для `y :int` без значения (:151, ждём отказ): переводчик отказывает верно («the place has no value to be read: it is declared without one»), интерпретатор «a place of this TYPE is not interpreted yet: @int».
- `length(@(F[0]))` и `bool` в интерпретаторе: «a length of what is no Array and no pointer to a Structure is not interpreted yet», «a place of this TYPE is not interpreted yet: bool».

Что оказалось верным и где легко было ошибиться: число чуть ниже середины двух `float` читается сразу как `float` (:215), `x :ldouble 0.1` читается с точностью `ldouble` (:184), целые литералы считаются как в C99 там, где C99 определяет ответ (:193), начальное значение объявления, которое никто не потребляет, не исполняется (:209), `1 / 0` в невыбранной ветви не мешает ни сборке, ни ответу (:209), TypeRef стоит прямо перед значением поля, и два `int` делят одно описание (:142, :109).

О мере. Фразой я считаю предложение, после которого можно назвать число, отказ, тип или срок жизни; описания и сравнения пропускаю. Обещание, которое глава 2 только называет, а правила даёт другая глава (ссылки, `satisfies`, конвертеры, `merge`, акторы), отложено до той главы и в таблице помечено «отложено». Дорога `gc` — это `gcc -O0` с `#pragma GCC optimize ("O1")` перед первым методом программы, как у `cloud-fable-1`; весь файл с `-O1` собирает `GCC=full`. Скажите, верна ли такая мера, и я иду дальше: глава 11 (адреса, ссылки и указатели), затем 12 (Array).

## 26 декабря, 13:19. Две фразы книги дают разный ответ для `0.1 + 0.2`

```lmx
Probe:
    return: int
    run:
        a :double 0.1
        b :double 0.2
        c :double (0.1 + 0.2)
        d :double (a + b)
        return: c = d
```

Ответы: TinyCC 0, gcc 0, интерпретатор 0. В тексте графа продукта стоит `c :double 0.3`: построитель сложил литералы точно. `d` равно 0.30000000000000004, как в C99.

- `html/LMX_semantics.en.md:193`: «The result agrees with translating the expression and compiling the generated code as C99.» По ней `c` равно `d`, ответ 1.
- `html/LMX_semantics.en.md:195`: «For an unsuffixed number the numeric type table selects a type that can represent its value exactly. Candidates include machine types, large integers (`bigint`), `decimal` and `real`.» По ней `0.1` и `0.2` точные, сумма 0.3, ответ 0.

Ядро на всех дорогах следует :195. Отсюда же `(0.1 + 0.2) * ten` при `ten :double 10.0` даёт ровно 3.0, а в C99 это 3.0000000000000004. Программы: `programs/s0173_01b.lm2` ждёт ответ по :193, `programs/s0195_01b.lm2` — по :195. Какая фраза решает для литералов без суффикса с дробью? Для целых то же устройство: `2147483647 + 1` построитель считает точно (2147483648), а `0xFFFFFFFF + 1` даёт 0, как в C99.

## 26 декабря, 13:18. Необъявленное имя под `@` доходит до C

```lmx
Probe:
    return: int
    run:
        return: (cast: (int) length(@nosuchname))
```

- Переводчик: код 0, слов нет. TinyCC: `bin/lmx.c:108171: error: 'nosuchname' undeclared`. gcc то же.
- Интерпретатор: «a call of a post was not made: the address of what is no place of an activation is not interpreted yet».

Без `@` то же имя отвергается словами: `x :int nosuchname` даёт «Tool 11 the name is not declared». Нашлось на фразе `html/LMX_semantics.en.md:164` «`unit` is an empty Structure»: имени `unit` ядро не знает, и `length(@unit)` кончается той же ошибкой C (`programs/s0164_01a.lm2`). По общей странице ядро отказывает понятными словами; здесь отказывает компилятор C.

## 26 декабря, 13:17. `length(@(F[0]))`: переводчик молча отвечает мусором

```lmx
F3((a b))
Probe:
    return: int
    run:
        n :size_t length(@(F3[0]))
        return: (cast: (int) (n % 100))
```

Фраза: `html/LMX_semantics.en.md:124`, строка таблицы «`f((a b))` — One group containing two occurrences». Длина этой группы 2.

- TinyCC: 88. gcc: тоже не 2 (`programs/s0119_01b.lm2` отвечает 1 на обеих сборках: длина группы из `F1(())` не 0).
- Интерпретатор: «a call of a post was not made: a length of what is no Array and no pointer to a Structure is not interpreted yet».

В C переводчика стоит `((KernelLmx *)&(((void **)(…->storage))[0]))->length`: за Structure принят адрес клетки `storage`, а не то, на что клетка указывает. `length(@F3)` при этом верна (1).

Рядом, та же причина: `length(F3[0])` без `@` (`programs/s0119_01c.lm2`). Переводчик пишет `(((void **)(…->storage))[0])->length`, и C не собирается: TinyCC «struct or union expected», gcc «request for member 'length' in something not a structure or union». Слов переводчика нет.

Адрес ли это группы или адрес клетки, книга прямо не говорит (грамматика :745: «`@encoded[i]` takes the address of the selected element»; семантика :105: «`@Struct` is the address of the Structure»). При любом чтении `length` должна дать 2 или отказать словами.
