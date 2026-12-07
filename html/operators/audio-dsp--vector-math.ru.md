# Векторные и матричные вычисления

Векторные и матричные вычисления — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Скалярное произведение сводит пару векторов к одному значению; векторная арифметика сохраняет набор элементов; матричное умножение суммирует произведения по общей размерности. Размеры и вещественный или комплексный тип задаются выбранным семейством.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3835) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

### Шаблон нативного умножения матриц

Здесь используется `matrixf_mul` из liquid-dsp. Вызывающий подготавливает три нативных буфера `float` и удерживает их до возврата.

| Аргументы | Смысл |
| --- | --- |
| `x` | Входная матрица `rows × inner` элементов. |
| `y` | Входная матрица `inner × columns` элементов. |
| `z` | Отдельный изменяемый буфер для `rows × columns` элементов результата. |
| `rows`, `inner`, `columns` | Размеры матриц в элементах; общая размерность совпадает по построению вызова. |

```lm2
MatrixProduct:
    @float: x
    @float: y
    @float: z
    unsigned: rows
    unsigned: inner
    unsigned: columns
    return: int
    run:
        return: audio\dsp\liquid_dsp\matrixf_mul(_x := x, _rx := rows, _cx := inner, _y := y, _ry := inner, _cy := columns, _z := z, _rz := rows, _cz := columns)
```

Шаблон передаёт указатели и размеры непосредственно в DATA адаптера и возвращает его нативный `int`; буферы здесь не выделяются. Статус исполнения: `NOT_RUN`.

[`audio\dsp\liquid_dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L27108) · [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87521c170ed40a54).

<a id="purpose-vector-math"></a>
## Векторные и матричные вычисления


<a id="family-dsp-dotprod"></a>
### Скалярные произведения

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_v`, `_x`, `_n` | Два входных вектора длины `_n`; объект `dotprod` хранит коэффициенты `_v` и применяет их к `_x`. |
| `_y` | Место для одного скалярного или комплексного результата произведения. |
| `_select` | Выбор реализации вычисления скалярного произведения. |

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5024)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5024):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1378](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1378) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_16df1114383b8a79).

- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24619)

  Создать object векторного скалярного произведения

  **Форма вызова [`dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24619):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_create(input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1345) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1840aa0da0d828df).

- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L24626)

  Создайте векторный object скалярного произведения с коэффициентами, обращенными во времени

  **Форма вызова [`dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L24626):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_create_rev(input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1351](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1351) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b5e517f46d0f72e).

- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5034)

  Уничтожить object dotprod, освободив всю внутреннюю memory.

  **Форма вызова [`dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5034):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1381](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1381) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b6e015e7c706ab4b).

- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13374)

  Выполнить скалярное произведение во входном array

  **Форма вызова [`dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13374):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1396) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8361ba040c1555a4).

- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5040)

  Распечатать внутренние данные object dotprod на стандартный вывод

  **Форма вызова [`dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5040):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1384](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1384) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb5999d1b628cdac).

- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13390)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается.

  **Форма вызова [`dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13390):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_recreate(input__q input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1357](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1357) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9eb97515cfbed8f0).

- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L13400)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается. Коэффициенты фильтра сохраняются в обратном порядке.

  **Форма вызова [`dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L13400):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_recreate_rev(input__q input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1367](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1367) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33073f3205bfebe1).

- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L24445)

  Запустите скалярное произведение без создания object. Это менее эффективно, чем создание object, поскольку это неоптимизированная переносимая реализация, которая не использует преимущества расширений процессора. Он предназначен для обеспечения основы для сравнения производительности и удобного способа вызова операции скалярного произведения, когда быстрая операция не требуется.

  **Форма вызова [`dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L24445):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_run(input__v input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1318](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1318) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_979b227a12150fa8).

- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L24455)

  Это обеспечивает ту же неоптимизированную операцию, что и описанный выше method run(), но с развертыванием цикла в 4. Это немного быстрее, чем «run()», без развертывания цикла.

  **Форма вызова [`dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L24455):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_run4(input__v input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1333) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40a580315d5c6e74).

- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L13359)

  Выберите method выполнения во время выполнения. Это устанавливается автоматически во время создания object; однако перенос этого method в общедоступный позволяет пользователю отменить автоматический выбор и упрощает внутреннее тестирование.

  **Форма вызова [`dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L13359):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_runtime_select(input__q input__select)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1387](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1387) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b616cdacc792dcba).

- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5051)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5051):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1378](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1378) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0032745630d27d54).

- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26349)

  Создать object векторного скалярного произведения

  **Форма вызова [`dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26349):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_create(input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1345) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef6d869a62afc307).

- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L26356)

  Создайте векторный object скалярного произведения с коэффициентами, обращенными во времени

  **Форма вызова [`dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L26356):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_create_rev(input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1351](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1351) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0b5ef877b6b0997).

- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5061)

  Уничтожить object dotprod, освободив всю внутреннюю memory.

  **Форма вызова [`dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5061):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_crcf.av.c:163](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_crcf.av.c#L163) · [liquid.h:1381](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1381)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e8e6bc4b05a633b).

- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13429)

  Выполнить скалярное произведение во входном array

  **Форма вызова [`dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13429):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1396) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8e2fee70fa7e729).

- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5067)

  Распечатать внутренние данные object dotprod на стандартный вывод

  **Форма вызова [`dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5067):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_crcf.av.c:176](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_crcf.av.c#L176) · [liquid.h:1384](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1384)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9233f959dd955eaf).

- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13445)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается.

  **Форма вызова [`dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13445):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_recreate(input__q input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_crcf.av.c:143](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_crcf.av.c#L143) · [liquid.h:1357](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1357)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f8915aa98a9e6c6).

- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L13455)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается. Коэффициенты фильтра сохраняются в обратном порядке.

  **Форма вызова [`dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L13455):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_recreate_rev(input__q input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_crcf.av.c:153](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_crcf.av.c#L153) · [liquid.h:1367](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1367)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9d97e342ae911170).

- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L26000)

  Запустите скалярное произведение без создания object. Это менее эффективно, чем создание object, поскольку это неоптимизированная переносимая реализация, которая не использует преимущества расширений процессора. Он предназначен для обеспечения основы для сравнения производительности и удобного способа вызова операции скалярного произведения, когда быстрая операция не требуется.

  **Форма вызова [`dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L26000):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_run(input__v input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1318](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1318) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e960950f551d829).

- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L26010)

  Это обеспечивает ту же неоптимизированную операцию, что и описанный выше method run(), но с развертыванием цикла в 4. Это немного быстрее, чем «run()», без развертывания цикла.

  **Форма вызова [`dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L26010):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_run4(input__v input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1333) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ef32b98218276df).

- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L13414)

  Выберите method выполнения во время выполнения. Это устанавливается автоматически во время создания object; однако перенос этого method в общедоступный позволяет пользователю отменить автоматический выбор и упрощает внутреннее тестирование.

  **Форма вызова [`dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L13414):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_runtime_select(input__q input__select)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1387](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1387) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eba4b0b00f45d77b).

- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5078)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5078):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1378](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1378) · [liquid.h:1404](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e4e75e441f82f02).

- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26368)

  Создать object векторного скалярного произведения

  **Форма вызова [`dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26368):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_create(input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1345) · [liquid.h:1404](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d295cb8a00e0ea5a).

- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L26375)

  Создайте векторный object скалярного произведения с коэффициентами, обращенными во времени

  **Форма вызова [`dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L26375):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_create_rev(input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1351](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1351) · [liquid.h:1404](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e705c36ff6dbbef6).

- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5088)

  Уничтожить object dotprod, освободив всю внутреннюю memory.

  **Форма вызова [`dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5088):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_rrrf.av.c:158](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L158) · [liquid.h:1381](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1381)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9bff66a4df54e604).

- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13484)

  Выполнить скалярное произведение во входном array

  **Форма вызова [`dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13484):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_rrrf.av.c:181](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L181) · [liquid.h:1396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1396)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87056c5558d16768).

- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5094)

  Распечатать внутренние данные object dotprod на стандартный вывод

  **Форма вызова [`dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5094):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_rrrf.av.c:171](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L171) · [liquid.h:1384](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1384)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f28f782731669b4d).

- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13500)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается.

  **Форма вызова [`dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13500):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_recreate(input__q input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_rrrf.av.c:138](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L138) · [liquid.h:1357](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1357)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6859450607f3560e).

- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L13510)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается. Коэффициенты фильтра сохраняются в обратном порядке.

  **Форма вызова [`dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L13510):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_recreate_rev(input__q input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_rrrf.av.c:148](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L148) · [liquid.h:1367](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1367)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5c9352b7995f355).

- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L26199)

  Запустите скалярное произведение без создания object. Это менее эффективно, чем создание object, поскольку это неоптимизированная переносимая реализация, которая не использует преимущества расширений процессора. Он предназначен для обеспечения основы для сравнения производительности и удобного способа вызова операции скалярного произведения, когда быстрая операция не требуется.

  **Форма вызова [`dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L26199):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_run(input__v input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_rrrf.av.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L34) · [liquid.h:1318](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_17e2ef6d4be10e1c).

- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L26209)

  Это обеспечивает ту же неоптимизированную операцию, что и описанный выше method run(), но с развертыванием цикла в 4. Это немного быстрее, чем «run()», без развертывания цикла.

  **Форма вызова [`dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L26209):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_run4(input__v input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dotprod_rrrf.av.c:54](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L54) · [liquid.h:1333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ff2a63206b27bc4).

- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L13469)

  Выберите method выполнения во время выполнения. Это устанавливается автоматически во время создания object; однако перенос этого method в общедоступный позволяет пользователю отменить автоматический выбор и упрощает внутреннее тестирование.

  **Форма вызова [`dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L13469):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_runtime_select(input__q input__select)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1387](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1387) · [liquid.h:1404](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_78d09da735df6c4f).

- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L30803)

  вычислить двоичное скалярное произведение двух целых чисел

  **Форма вызова [`liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L30803):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod(input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [byte_utilities.c:101](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L101) · [liquid.h:10894](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10894)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_09a6e609b2a7237b).

- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L11217)

  вычислить двоичные скалярные произведения на битовых словах 16

  **Форма вызова [`liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L11217):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint16(input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [byte_utilities.c:114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L114) · [liquid.h:10901](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10901)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_18630e5c9d395cf2).

- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L11246)

  вычислить двоичные скалярные произведения на битовых словах 32

  **Форма вызова [`liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L11246):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint32(input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [byte_utilities.c:120](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L120) · [liquid.h:10904](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10904)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e52df5fd3a811ba8).

- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L11275)

  вычислить двоичные скалярные произведения на битовых словах 8

  **Форма вызова [`liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L11275):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint8(input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [byte_utilities.c:108](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L108) · [liquid.h:10898](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10898)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_865ac4845101a6c2).

- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L24637)

  **Форма вызова [`liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L24637):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sumsqcf(input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1426](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1426)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87b9825e8babf609).

- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L26387)

  method суммы квадратов

  **Форма вызова [`liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L26387):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sumsqf(input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1419](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1419) · [liquid.h:1423](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1423)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a66b900dca35d11c).

<a id="family-dsp-vector"></a>
### Векторные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Входной вектор и второй вектор/выход выбранной операции; `_n` задаёт число компонентов. |
| `_z` | Выходной вектор для бинарных операций, имеющих отдельное назначение. |
| `_c`, `_a`, `_b` | Скалярный множитель, добавка или ограничивающие значения. |
| `_theta` | Угол поворота комплексных отсчётов в радианах. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L7983)

  сравнить два значения (например, qsort), float single precision

  **Форма вызова [`liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L7983):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_compare_float(input__a input__b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utility.c:69](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/utility.c#L69) · [liquid.h:11005](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11005)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9121422902cac25e).

- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L25041)

  Вычислите абсолютное значение каждого элемента: y[i] = |x[i]|

  **Форма вызова [`liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L25041):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_abs(input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11069](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11069) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd5653cc988c683b).

- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L24486)

  Добавляем каждый элемент поточечно: z[i] = x[i] + y[i]

  **Форма вызова [`liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L24486):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_add(input__x input__y input__n input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11035](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11035) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8b6341e8910f27c1).

- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L24699)

  Добавьте скаляр к каждому элементу: y[i] = x[i] + c

  **Форма вызова [`liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L24699):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_addscalar(input__x input__n input__c input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11041](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11041) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_781d34dbc0d3cb06).

- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L25028)

  Вычислите угол каждого элемента: theta[i] = arg{ x[i] }

  **Форма вызова [`liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L25028):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_carg(input__x input__n input__theta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11064](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11064) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94d4002bc95c88d1).

- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L26542)

  Вычислите комплексное вращение фаз: x[i] = exp{j theta[i]}

  **Форма вызова [`liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L26542):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_cexpj(input__theta input__n input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11059](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11059) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_49ac8f4b1ab95aaf).

- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0bb096e16acb95b)

  Инициализировать вектор скаляром: x[i] = c (скаляр)

  **Форма вызова `liquid_vectorcf_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11030](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11030) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0bb096e16acb95b).

- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L24495)

  Умножьте каждый элемент поточечно: z[i] = x[i] * y[i]

  **Форма вызова [`liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L24495):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_mul(input__x input__y input__n input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11047](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11047) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ed74104fefa79e68).

- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L24708)

  Умножьте каждый элемент на скаляр: y[i] = x[i] * c

  **Форма вызова [`liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L24708):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_mulscalar(input__x input__n input__c input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11053](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11053) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a3570462ca467e6).

- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L24649)

  Вычислите норму l-2: sqrt{ sum{ |x|^2 } }

  **Форма вызова [`liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L24649):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_norm(input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11078](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11078) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1cf4ca3c91befaf).

- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L24894)

  Масштабируйте элементы вектора по норме l-2: y[i] = x[i]/norm(x)

  **Форма вызова [`liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L24894):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_normalize(input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11087) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de4128be233ea05d).

- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e38ab058af05a89)

  Вычислить норму l-p: { sum{ |x|^p } }^(1/p)

  **Форма вызова `liquid_vectorcf_pnorm`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11082) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e38ab058af05a89).

- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a4efd7a166ac5e4)

  Вычислите сумму квадратов: sum{ |x|^2 }

  **Форма вызова `liquid_vectorcf_sumsq`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11074](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11074) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4a4efd7a166ac5e4).

- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L26627)

  Вычислите абсолютное значение каждого элемента: y[i] = |x[i]|

  **Форма вызова [`liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L26627):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_abs(input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11069](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11069) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebeec61c07fb2ebf).

- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L26240)

  Добавляем каждый элемент поточечно: z[i] = x[i] + y[i]

  **Форма вызова [`liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L26240):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_add(input__x input__y input__n input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11035](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11035) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48270a75d9ad3854).

- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L26473)

  Добавьте скаляр к каждому элементу: y[i] = x[i] + c

  **Форма вызова [`liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L26473):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_addscalar(input__x input__n input__c input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11041](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11041) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a72f24db67ad1bb).

- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L26600)

  Вычислите угол каждого элемента: theta[i] = arg{ x[i] }

  **Форма вызова [`liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L26600):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_carg(input__x input__n input__theta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11064](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11064) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fcc577c7b14c1103).

- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L26587)

  Вычислите комплексное вращение фаз: x[i] = exp{j theta[i]}

  **Форма вызова [`liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L26587):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_cexpj(input__theta input__n input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11059](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11059) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33fafbad0159dd81).

- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a8644c103975aab8)

  Инициализировать вектор скаляром: x[i] = c (скаляр)

  **Форма вызова `liquid_vectorf_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11030](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11030) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a8644c103975aab8).

- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L26249)

  Умножьте каждый элемент поточечно: z[i] = x[i] * y[i]

  **Форма вызова [`liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L26249):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_mul(input__x input__y input__n input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vectorf_mul.avx.c:23](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/vector/src/vectorf_mul.avx.c#L23) · [liquid.h:11047](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11047)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3ea0357c334a08d).

- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L26482)

  Умножьте каждый элемент на скаляр: y[i] = x[i] * c

  **Форма вызова [`liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L26482):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_mulscalar(input__x input__n input__c input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vectorf_mul.avx.c:62](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/vector/src/vectorf_mul.avx.c#L62) · [liquid.h:11053](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11053)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5dfa8bdf4f503c6f).

- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L26399)

  Вычислите норму l-2: sqrt{ sum{ |x|^2 } }

  **Форма вызова [`liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L26399):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_norm(input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11078](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11078) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4678e89c9d02f646).

- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L26635)

  Масштабируйте элементы вектора по норме l-2: y[i] = x[i]/norm(x)

  **Форма вызова [`liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L26635):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_normalize(input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:11087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11087) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e61095eec668d64).

- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ef07890663f7be8)

  Вычислить норму l-p: { sum{ |x|^p } }^(1/p)

  **Форма вызова `liquid_vectorf_pnorm`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11082) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ef07890663f7be8).

- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97972fa471d7d59d)

  Вычислите сумму квадратов: sum{ |x|^2 }

  **Форма вызова `liquid_vectorf_sumsq`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11074](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11074) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97972fa471d7d59d).

<a id="family-audio-log"></a>
### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Уровень, исходная позиция, формат и подготовленный список аргументов сообщения. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L18239)

  добавить сообщение журнала в регистратор с переменными argument

  **Форма вызова [`liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L18239):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vlog(input__q input__level input__file input__line input__format input__ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:779](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L779) · [liquid.h:507](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7816f04ef38903c7).

<a id="family-dsp-matrix-real"></a>
### Плотные вещественные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L25418)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L25418):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_add(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8250) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54464142d746be0b).

- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L25902)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L25902):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8406) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d686bf44992b7d6).

- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L25632)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L25632):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8496) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cee4b1914f291825).

- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L25583)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L25583):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_chol(input__a input__n input__l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8562](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8562) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b25736fd29780de7).

- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L25678)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L25678):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_det(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8337](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8337) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_275e59b6d458e644).

- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L25397)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L25397):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_div(input__x input__y input__z input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8326](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8326) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_77c553f7b090b5b3).

- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L25537)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L25537):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_eye(input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8430](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8430) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83a9d221ea2e64ab).

- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L25692)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L25692):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_gjelim(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8452) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d49e4b65a8a5891).

- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L25757)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L25757):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_gramschmidt(input__A input__r input__c input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8536) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e110ba7761635e8c).

- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L25700)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L25700):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_hermitian(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8353) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ba7f0c2c5023831).

- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L25773)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L25773):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8394) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f09900be6d119dfc).

- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L25708)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L25708):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_inv(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8422](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8422) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4b4e2baf0467e1b).

- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L25642)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L25642):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_linsolve(input__A input__n input__b input__x input__opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8484) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e7b679af76fcbe8).

- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L25863)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L25863):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8508) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40f3cf52a5e1fbd3).

- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L25874)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L25874):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8522) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f892a67023096289).

- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L25917)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L25917):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8310](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8310) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7da86d9a23845db).

- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L25805)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L25805):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8383) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5ae939da9a9bada6).

- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L25821)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L25821):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul_transpose(input__x input__m input__n input__xxT)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8361) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ffec1aca72e6e39e).

- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L25716)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L25716):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ones(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8436](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8436) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b82b7fbbed7fe41).

- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L25430)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L25430):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pdiv(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8295) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9303a2a0bd25df00).

- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L25936)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L25936):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pivot(input__x input__r input__c input__i input__j)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8460) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fedd017d9e428bec).

- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L25442)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L25442):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pmul(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8280) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_372cdcc67fb59b91).

- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L25724)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L25724):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_print(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8242) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_456525146de2a45a).

- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L25842)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей. Примечание: все матрицы квадратные.

  **Форма вызова [`matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L25842):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8546](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8546) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f66d44f000861fa8).

- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L25454)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L25454):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_sub(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8265](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8265) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ee78711518f7084a).

- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L25954)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L25954):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8472) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_893e6947463f6256).

- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L25732)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L25732):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_trans(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8345) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a467724517213f7).

- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L25789)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L25789):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_transpose_mul(input__x input__m input__n input__xTx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8372) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be8756c1f5f64743).

- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L25740)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L25740):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_zeros(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8444](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8444) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1fcf848f8f1174d).

- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L23666)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L23666):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_add(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8250) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8270dab30131d625).

- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L24032)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L24032):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8406) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae79ab88286b53f2).

- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L23857)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L23857):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8496) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1facc4a600332ddb).

- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L23883)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L23883):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_chol(input__a input__n input__l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8562](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8562) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_af6e525a65c118dc).

- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L23942)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L23942):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_det(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8337](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8337) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dab45e2cb5c36bc8).

- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L23719)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L23719):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_div(input__x input__y input__z input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8326](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8326) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4087956fb5a971f).

- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L23802)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L23802):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_eye(input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8430](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8430) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7cd63aa22e6d1d68).

- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L23956)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L23956):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_gjelim(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8452) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_474603aeeb9be99e).

- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L24117)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L24117):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_gramschmidt(input__A input__r input__c input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8536) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_424e5a062f7b1320).

- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L23964)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L23964):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_hermitian(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8353) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83f1b9dc71e6c2b8).

- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L24133)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L24133):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8394) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93bb39d6ceba58a6).

- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L23972)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L23972):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_inv(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8422](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8422) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55953d0dadbe7c13).

- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L23867)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L23867):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_linsolve(input__A input__n input__b input__x input__opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8484) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1351b8ce2e39422).

- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L24068)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L24068):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8508) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b4ce95a194257b8).

- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L24079)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L24079):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8522) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f31c1a8b1dc3284c).

- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L24047)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L24047):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8310](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8310) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67d2368662684c08).

- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L24165)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L24165):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8383) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e0787d116d6e2627).

- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L24181)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L24181):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul_transpose(input__x input__m input__n input__xxT)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8361) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1414a4be3666664).

- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L23980)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L23980):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ones(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8436](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8436) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c44fc2c07111a00f).

- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L23678)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L23678):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pdiv(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8295) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae9144f525a37f44).

- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L24200)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L24200):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pivot(input__x input__r input__c input__i input__j)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8460) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3271e53fa21c7d70).

- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L23690)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L23690):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pmul(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8280) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_714ba7c1d778672a).

- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L23988)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L23988):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_print(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8242) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_74030588e78fb5a5).

- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L24100)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей. Примечание: все матрицы квадратные.

  **Форма вызова [`matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L24100):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8546](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8546) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f85826402a8461a).

- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L23702)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L23702):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_sub(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8265](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8265) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_225ac6c4f8f00655).

- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L24218)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L24218):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8472) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9c5c6ccaecb10701).

- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L23996)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L23996):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_trans(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8345) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c698c194561361db).

- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L24149)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L24149):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_transpose_mul(input__x input__m input__n input__xTx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8372) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57d6965e56c78b3d).

- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L24004)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L24004):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_zeros(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8444](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8444) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ffe3ed2062a8e7ad).

- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L26067)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L26067):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_add(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8250) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ac2d74b0dcc123b).

- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L27093)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L27093):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8406) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_faebb9dba3ac5ba4).

- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L26670)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L26670):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8496) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b2cb4660495fa62c).

- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L26558)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L26558):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_chol(input__a input__n input__l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8562](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8562) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_161f9ed06a5a5dc2).

- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L26835)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L26835):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_det(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8337](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8337) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a19c979deb90f7fb).

- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L26046)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L26046):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_div(input__x input__y input__z input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8326](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8326) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37a11dd1133c2953).

- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L26411)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L26411):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_eye(input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8430](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8430) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8bee327f37a5bc6e).

- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L26849)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L26849):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_gjelim(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8452) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_010b11ef36d54aa6).

- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L26914)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L26914):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_gramschmidt(input__A input__r input__c input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8536) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb1ae5451a6c93ad).

- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L26857)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L26857):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_hermitian(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8353) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_112a18910136784b).

- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L26930)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L26930):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8394) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b884ae9613635a05).

- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L26865)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L26865):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_inv(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8422](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8422) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ade29b8d2f82910).

- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L26680)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L26680):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8484) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c104110be70d6fe6).

- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L27054)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L27054):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8508) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_603a45281c305d22).

- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L27065)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L27065):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8522) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_64a8c78ebfcd1e99).

- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L27108)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L27108):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8310](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8310) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87521c170ed40a54).

- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L26962)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L26962):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8383) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_617222a9ff42f4af).

- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L26978)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L26978):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8361) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b1728a238459221).

- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L26873)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L26873):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ones(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8436](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8436) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f45ab0a56e206cc1).

- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L26079)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L26079):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pdiv(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8295) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4da8c59793c4bc37).

- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L27127)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L27127):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pivot(input__x input__r input__c input__i input__j)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8460) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b4dbf5084ae2dbc).

- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L26091)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L26091):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pmul(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8280) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04ad95e0ce082cd5).

- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L26881)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L26881):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_print(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8242) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fb5f6b05255f0fe).

- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L26999)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей. Примечание: все матрицы квадратные.

  **Форма вызова [`matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L26999):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8546](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8546) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b4789db6bcda72a).

- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L26103)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L26103):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_sub(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8265](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8265) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d78966d4c41bec8).

- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L27145)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L27145):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8472) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03a24f038e1182a9).

- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L26889)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L26889):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_trans(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8345) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_81b40cd27a01b698).

- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L26946)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L26946):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8372) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7680d6edef7e79f7).

- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L26897)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L26897):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_zeros(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8444](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8444) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f39e0c555a55828).

<a id="family-dsp-matrix-complex"></a>
### Плотные комплексные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L24286)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L24286):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_add(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8250) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1199e78b589a246d).

- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L25160)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L25160):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8406) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_344705fa8146be57).

- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L24913)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L24913):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8496) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48f337d506b2d836).

- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L24837)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L24837):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_chol(input__a input__n input__l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8562](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8562) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d98902c7b94b546).

- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L25070)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L25070):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_det(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8337](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8337) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48612305da25cd1b).

- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L24246)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L24246):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_div(input__x input__y input__z input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8326](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8326) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5f6a6a0e5ec27ae).

- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L24668)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L24668):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_eye(input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8430](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8430) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd014f0618f5aa3c).

- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L25084)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L25084):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_gjelim(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8452) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be75e8908ae65210).

- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L25245)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L25245):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_gramschmidt(input__A input__r input__c input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8536) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8b24dfdda1a86bc8).

- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L25092)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L25092):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_hermitian(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8353) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d8dd7fe3c46e2d91).

- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L25261)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L25261):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8394) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c570e7fe646f459).

- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L25100)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L25100):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_inv(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8422](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8422) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99134ada36a24ae0).

- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L24923)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L24923):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8484) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37f0b004b0488dc1).

- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L25217)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L25217):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8508) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f110efaed94e8a5).

- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L25228)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L25228):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8522) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f62811ee96a05f14).

- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L25175)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L25175):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8310](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8310) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_edcdcde08c9ff7da).

- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L25293)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L25293):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8383) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c95c0465f3731922).

- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L25309)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L25309):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8361) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63aec61ead08fb3a).

- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L25108)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L25108):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ones(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8436](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8436) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ec45c1b49c5ce163).

- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L24298)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L24298):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pdiv(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8295) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_631b3cdbae9dbe3b).

- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L25328)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L25328):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pivot(input__x input__r input__c input__i input__j)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8460) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a53148b2c6fbf85d).

- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L24310)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L24310):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pmul(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8280) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8161fb55ae580d2).

- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L25116)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L25116):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_print(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8242) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6095a1968d7cf7f9).

- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L25196)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей. Примечание: все матрицы квадратные.

  **Форма вызова [`matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L25196):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8546](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8546) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d3c14d7615305f8).

- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L24322)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L24322):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_sub(input__x input__y input__z input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8265](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8265) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82481dbcbbf53fed).

- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L25346)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L25346):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8472) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_285a09891566887a).

- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L25124)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L25124):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_trans(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8345) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7fb3578f2bf1f43).

- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L25277)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L25277):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8372) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72fb0d8a790e98cd).

- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L25132)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L25132):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_zeros(input__x input__r input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8444](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8444) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50fd403890c9778d).

<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_p`, `_poly`, `_k` | Коэффициенты по возрастанию степени; `_k` — их число, степень равна `_k−1`. При fit сюда записывается результат. |
| `_x`, `_y`, `_n`, `_x0` | Для fit/interpolation — `_n` точек и их значений; `_x0` — точка вычисления. Для `val` `_x` — одно значение аргумента. |
| `_w`, `_roots` | Барицентрические веса либо выходной массив `_k−1` корней. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Множимые полиномы с указанными порядками и массив коэффициентов результата. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L25567)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L25567):**

  ```lm2
  audio\dsp\liquid_dsp\poly_findroots(input__poly input__n input__roots)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8114) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f576b3ea87632e0).

- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_809342120ac699ce)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `poly_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8131) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_809342120ac699ce).

- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L25524)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L25524):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit(input__x input__y input__n input__p input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8011](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8011) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd5b1d45060f4a21).

- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L25505)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L25505):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit_lagrange(input__x input__y input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8023) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_036f868b93a35203).

- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L25613)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L25613):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8044) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1650ad6935fb1bf0).

- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L25663)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L25663):**

  ```lm2
  audio\dsp\liquid_dsp\poly_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8139](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8139) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac1fed1f493bb0fc).

- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/audio.lm2#L25552)

  Оценить полином _p по значению _x

  **Форма вызова [`poly_val`](../../docs/core_catalog/bindings/audio.lm2#L25552):**

  ```lm2
  audio\dsp\liquid_dsp\poly_val(input__p input__k input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8003](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8003) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_43017aeaa47925be).

- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L25380)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L25380):**

  ```lm2
  audio\dsp\liquid_dsp\poly_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8052](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8052) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff0ae96918722192).

- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L23897)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L23897):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_findroots(input__poly input__n input__roots)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8114) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f239ea60204cfff).

- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9dc111f7a461d871)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `polyc_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8131) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9dc111f7a461d871).

- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L23789)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L23789):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit(input__x input__y input__n input__p input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8011](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8011) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d885bda9c32de807).

- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L23753)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L23753):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit_lagrange(input__x input__y input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8023) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37030a40ee66ec68).

- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L23927)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L23927):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8044) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ae61c8b1fd9b617).

- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L23838)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L23838):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8139](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8139) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59e6d02b775be6b9).

- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L23817)

  Оценить полином _p по значению _x

  **Форма вызова [`polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L23817):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_val(input__p input__k input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8003](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8003) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_10cd2ea244a3f13d).

- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L23645)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L23645):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8052](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8052) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3b9eee1387ed3a3).

- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L24851)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L24851):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_findroots(input__poly input__n input__roots)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8114) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ccf30ed172ca587).

- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_117a5fcd194c62d6)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `polycf_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8131) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_117a5fcd194c62d6).

- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L24388)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L24388):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit(input__x input__y input__n input__p input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8011](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8011) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d9223843401eeb1).

- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L24471)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L24471):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit_lagrange(input__x input__y input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8023) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f1c4cf1e7a0cc04).

- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L24881)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L24881):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8044) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9444b83676434cc).

- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L24944)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L24944):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8139](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8139) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cabf675dd9b10c5b).

- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L24683)

  Оценить полином _p по значению _x

  **Форма вызова [`polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L24683):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_val(input__p input__k input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8003](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8003) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7d2644cf478e213).

- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L24265)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L24265):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8052](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8052) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1837eb1b7c4a8a16).

- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L26529)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L26529):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_findroots(input__poly input__n input__roots)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8114) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d4e935a3d8c9142).

- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fa607c128c66e8e)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `polyf_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8131) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fa607c128c66e8e).

- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L26268)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L26268):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit(input__x input__y input__n input__p input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8011](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8011) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e8e11cb4effe24f2).

- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L26225)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L26225):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit_lagrange(input__x input__y input__n input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8023) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_923019241c376bac).

- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L26614)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L26614):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8044) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd502b9c925a006c).

- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L26778)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L26778):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8139](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8139) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d4d77a5214ed0fc).

- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L26440)

  Оценить полином _p по значению _x

  **Форма вызова [`polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L26440):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_val(input__p input__k input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8003](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8003) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9dcec2ee6af086c).

- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L26029)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L26029):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8052](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8052) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff5ec97ec5ee673a).

<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Числа строк и столбцов; в операциях доступа `_m`, `_n` задают индексы строки и столбца. |
| `_v` | Значение записываемого элемента разреженной матрицы. |
| `_x`, `_y`, `_z`, `_A` | Матрицы или векторы выбранной операции: `_z` — результат бинарных матричных операций, `_y` — выход произведения с вектором. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L10143)

  Обнулить все элементы и сохранить выделенную memory

  **Форма вызова [`smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L10143):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_clear(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8628](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8628) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7c5a778653cc24c).

- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L30216)

  Создайте \(M \times N\) разреженную матрицу, инициализированную нулями.

  **Форма вызова [`smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L30216):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_create(input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8597) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0182e72f5048510c).

- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L18662)

  Создайте \(M \times N\) разреженную матрицу, инициализированную в array.

  **Форма вызова [`smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L18662):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_create_array(input__x input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8603](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8603) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b3c588ae3cb6d786).

- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L21341)

  Удалить элемент по index, освободив memory

  **Форма вызова [`smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L21341):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_delete(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8652](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8652) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7daf54773f282a7).

- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10149)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10149):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8611](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8611) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab26e166cb604331).

- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L10156)

  Инициализировать единичную матрицу; установите для всех диагональных элементов значение 1, для всех остальных — 0. Это делается как с квадратными, так и с неквадратными матрицами.

  **Форма вызова [`smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L10156):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_eye(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8679](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8679) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b12f6bc836f4773).

- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L21327)

  Получить значение из матрицы в указанной строке и столбце

  **Форма вызова [`smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L21327):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_get(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8671](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8671) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82124228f6ad1c45).

- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L21366)

  Вставьте элемент по index, выделив memory по мере необходимости.

  **Форма вызова [`smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L21366):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_insert(input__q input__m input__n input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8642](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8642) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_510fd53c524602a4).

- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L21349)

  Определите, установлено ли значение (выделенная memory)

  **Форма вызова [`smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L21349):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_isset(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8634](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8634) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ba5a95e1b2e6b514).

- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L10188)

  Умножьте две разреженные матрицы, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Форма вызова [`smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L10188):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_mul(input__x input__y input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8683) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e319bc16af95a957).

- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L21312)

  матричные перекрестные method

  **Форма вызова [`smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L21312):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_mulf(input__A input__x input__mx input__nx input__y input__my input__ny)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [smatrixb.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/matrix/src/smatrixb.c#L51) · [liquid.h:8703](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e83531e0e63cdff3).

- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L10162)

  Распечатать разреженную матрицу в компактной форме на стандартный вывод

  **Форма вызова [`smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L10162):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8614](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8614) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb6bcc2ab788476a).

- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L10174)

  Обнулить все элементы и очистить memory

  **Форма вызова [`smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L10174):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8631) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e426dfb98f9d626d).

- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L21375)

  Установите значение в матрице в указанной строке и столбце, при необходимости выделив memory.

  **Форма вызова [`smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L21375):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_set(input__q input__m input__n input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8660](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8660) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_80f1fb90bff5e4e6).

- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L21274)

  Получить размер разреженной матрицы (количество строк и столбцов)

  **Форма вызова [`smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L21274):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_size(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8620](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8620) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2a8b7d1bfef5641).

- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L21259)

  Умножьте разреженную матрицу на вектор

  **Форма вызова [`smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L21259):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_vmul(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8691](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8691) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ca61a76027ce187a).

- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L21289)

  умножить разреженную двоичную матрицу на вектор с плавающей запятой

  **Форма вызова [`smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L21289):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_vmulf(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [smatrixb.c:92](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/matrix/src/smatrixb.c#L92) · [liquid.h:8719](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8719)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_753999ae9ac5ecaf).

- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10199)

  Обнулить все элементы и сохранить выделенную memory

  **Форма вызова [`smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10199):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_clear(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8628](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8628) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dcb1cc4f78a4782c).

- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L30228)

  Создайте \(M \times N\) разреженную матрицу, инициализированную нулями.

  **Форма вызова [`smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L30228):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_create(input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8597) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0761970ee4e2413).

- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L26821)

  Создайте \(M \times N\) разреженную матрицу, инициализированную в array.

  **Форма вызова [`smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L26821):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_create_array(input__x input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8603](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8603) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e16a7d29b2a01ee4).

- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L21434)

  Удалить элемент по index, освободив memory

  **Форма вызова [`smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L21434):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_delete(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8652](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8652) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c5ecd1e6d156e0b).

- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10205)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10205):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8611](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8611) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86ad3355cc3c36e6).

- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L10212)

  Инициализировать единичную матрицу; установите для всех диагональных элементов значение 1, для всех остальных — 0. Это делается как с квадратными, так и с неквадратными матрицами.

  **Форма вызова [`smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L10212):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_eye(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8679](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8679) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_644190645869b92f).

- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L21420)

  Получить значение из матрицы в указанной строке и столбце

  **Форма вызова [`smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L21420):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_get(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8671](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8671) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a4ef8b11d5030aca).

- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L21459)

  Вставьте элемент по index, выделив memory по мере необходимости.

  **Форма вызова [`smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L21459):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_insert(input__q input__m input__n input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8642](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8642) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cff0817c1690102e).

- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L21442)

  Определите, установлено ли значение (выделенная memory)

  **Форма вызова [`smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L21442):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_isset(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8634](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8634) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da91c52dcc479ff2).

- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L10244)

  Умножьте две разреженные матрицы, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Форма вызова [`smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L10244):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_mul(input__x input__y input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8683) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5beb434ac33243f9).

- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L10218)

  Распечатать разреженную матрицу в компактной форме на стандартный вывод

  **Форма вызова [`smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L10218):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8614](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8614) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6eb3f640b5efda54).

- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10230)

  Обнулить все элементы и очистить memory

  **Форма вызова [`smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10230):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8631) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb0a4772bd381253).

- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L21468)

  Установите значение в матрице в указанной строке и столбце, при необходимости выделив memory.

  **Форма вызова [`smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L21468):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_set(input__q input__m input__n input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8660](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8660) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3251d28d68f9f2a6).

- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L21390)

  Получить размер разреженной матрицы (количество строк и столбцов)

  **Форма вызова [`smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L21390):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_size(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8620](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8620) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59834059c01a684d).

- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L21405)

  Умножьте разреженную матрицу на вектор

  **Форма вызова [`smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L21405):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_vmul(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8691](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8691) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e5f89fc45fc3e7f).

- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L10255)

  Обнулить все элементы и сохранить выделенную memory

  **Форма вызова [`smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L10255):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_clear(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8628](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8628) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e69ba1d94ab516d7).

- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L30240)

  Создайте \(M \times N\) разреженную матрицу, инициализированную нулями.

  **Форма вызова [`smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L30240):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_create(input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8597) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd0cd7c49521cf0e).

- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L18326)

  Создайте \(M \times N\) разреженную матрицу, инициализированную в array.

  **Форма вызова [`smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L18326):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_create_array(input__x input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8603](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8603) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3ca74b94f7684e58).

- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L21527)

  Удалить элемент по index, освободив memory

  **Форма вызова [`smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L21527):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_delete(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8652](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8652) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b3d96e2feae023c).

- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10261)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10261):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8611](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8611) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d67baeb7ff6b684).

- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L10268)

  Инициализировать единичную матрицу; установите для всех диагональных элементов значение 1, для всех остальных — 0. Это делается как с квадратными, так и с неквадратными матрицами.

  **Форма вызова [`smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L10268):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_eye(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8679](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8679) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4082ed9d59270220).

- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L21513)

  Получить значение из матрицы в указанной строке и столбце

  **Форма вызова [`smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L21513):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_get(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8671](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8671) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99ceefbb75ec262c).

- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L21552)

  Вставьте элемент по index, выделив memory по мере необходимости.

  **Форма вызова [`smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L21552):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_insert(input__q input__m input__n input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8642](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8642) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30f725042406ed90).

- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L21535)

  Определите, установлено ли значение (выделенная memory)

  **Форма вызова [`smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L21535):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_isset(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8634](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8634) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12334db9bca0662f).

- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L10300)

  Умножьте две разреженные матрицы, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Форма вызова [`smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L10300):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_mul(input__x input__y input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8683) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e742b0a9a313458).

- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L10274)

  Распечатать разреженную матрицу в компактной форме на стандартный вывод

  **Форма вызова [`smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L10274):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8614](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8614) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad96efa4344e1347).

- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L10286)

  Обнулить все элементы и очистить memory

  **Форма вызова [`smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L10286):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8631) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d152273abea0dc6).

- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L21561)

  Установите значение в матрице в указанной строке и столбце, при необходимости выделив memory.

  **Форма вызова [`smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L21561):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_set(input__q input__m input__n input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8660](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8660) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54814f358358cd53).

- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L21498)

  Получить размер разреженной матрицы (количество строк и столбцов)

  **Форма вызова [`smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L21498):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_size(input__q input__m input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8620](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8620) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9a939ce779f6445).

- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L21483)

  Умножьте разреженную матрицу на вектор

  **Форма вызова [`smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L21483):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_vmul(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:8691](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8691) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_536fbb851b9804ae).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
