# Векторные и матричные вычисления

Векторные и матричные вычисления — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

Скалярное произведение сводит пару векторов к одному значению; векторная арифметика сохраняет набор элементов; матричное умножение суммирует произведения по общей размерности. Размеры и вещественный или комплексный тип задаются выбранным семейством.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="adapter-examples"></a>
<a id="примеры-адаптеров-на-lmx"></a>

## Примеры adapters на LMX

### Произведение двух матриц

Здесь используется `matrixf_mul` из liquid-dsp. Вызывающий подготавливает три нативных буфера `float` и удерживает их до возврата.

| Аргументы | Смысл |
| --- | --- |
| `x` | Входная матрица `rows × inner` элементов. |
| `y` | Входная матрица `inner × columns` элементов. |
| `z` | Отдельный изменяемый буфер для `rows × columns` элементов результата. |
| `rows`, `inner`, `columns` | Размеры матриц в элементах; общая размерность совпадает по построению вызова. |

```lm2
MatrixProduct:
    @float: x y z
    uint: rows inner columns
    return: int
    run:
        return: audio.dsp\liquid_dsp\matrixf_mul(_x := x, _rx := rows, _cx := inner, _y := y, _ry := inner, _cy := columns, _z := z, _rz := rows, _cz := columns)
```

Например, произведение матрицы 2 × 3 на матрицу 3 × 4 имеет размер 2 × 4. Общая размерность `inner` равна 3. В `z` нужно место для восьми чисел. Сам метод возвращает код состояния.

[`audio.dsp\liquid_dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20090) · [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87521c170ed40a54).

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

- [`audio.dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6180)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6180):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_copy(input__q)
  ```

  <a id="worked-capi_16df1114383b8a79"></a>
  **Пример на LMX · `dotprod_cccf_copy`**

  Соберём входные данные для `dotprod_cccf_copy` в одном описании метода.

  ```lm2
  ReadDotprodCccfCopy:
      _q :audio.dsp\liquid_dsp\dotprod_cccf
      return: audio.dsp\liquid_dsp\dotprod_cccf
      run:
          return: audio.dsp\liquid_dsp\dotprod_cccf_copy(_q)
  ```

  При вызове `run` получим значение типа `dotprod_cccf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-216)

  Источник: [liquid.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1378) · [LMX adapter: audio.lm2:6174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6174) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:6174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6174)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_16df1114383b8a79).

  <a id="reading-method-capi_16df1114383b8a79"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21062)

  Создать object векторного скалярного произведения

  **Форма вызова [`dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21062):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_create(input__v input__n)
  ```

  **Реализация C:** [dotprod.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-178)

  Источник: [liquid.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1345) · [LMX adapter: audio.lm2:21054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21054) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:21054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21054)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1840aa0da0d828df).

  <a id="reading-method-capi_1840aa0da0d828df"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L21069)

  Создайте векторный object скалярного произведения с коэффициентами, обращенными во времени

  **Форма вызова [`dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L21069):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_create_rev(input__v input__n)
  ```

  **Реализация C:** [dotprod.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-185)

  Источник: [liquid.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1351) · [LMX adapter: audio.lm2:21054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21054) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:21054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21054)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b5e517f46d0f72e).

  <a id="reading-method-capi_4b5e517f46d0f72e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6190)

  Уничтожить object dotprod, освободив всю внутреннюю memory.

  **Форма вызова [`dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6190):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_destroy(input__q)
  ```

  **Реализация C:** [dotprod.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-253)

  Источник: [liquid.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1381) · [LMX adapter: audio.lm2:6184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6184) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:6184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6184)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b6e015e7c706ab4b).

  <a id="reading-method-capi_b6e015e7c706ab4b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11029)

  Выполнить скалярное произведение во входном array

  **Форма вызова [`dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11029):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [dotprod.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-313)

  Источник: [liquid.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1396) · [LMX adapter: audio.lm2:11020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11020) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:11020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11020)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8361ba040c1555a4).

  <a id="reading-method-capi_8361ba040c1555a4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6196)

  Распечатать внутренние данные object dotprod на стандартный вывод

  **Форма вызова [`dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6196):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_print(input__q)
  ```

  **Реализация C:** [dotprod.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-269)

  Источник: [liquid.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1384) · [LMX adapter: audio.lm2:6184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6184) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:6184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6184)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb5999d1b628cdac).

  <a id="reading-method-capi_eb5999d1b628cdac"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11045)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается.

  **Форма вызова [`dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11045):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_recreate(input__q input__v input__n)
  ```

  **Реализация C:** [dotprod.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-195)

  Источник: [liquid.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1357) · [LMX adapter: audio.lm2:11034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11034) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:11034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9eb97515cfbed8f0).

  <a id="reading-method-capi_9eb97515cfbed8f0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L11055)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается. Коэффициенты фильтра сохраняются в обратном порядке.

  **Форма вызова [`dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L11055):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_recreate_rev(input__q input__v input__n)
  ```

  **Реализация C:** [dotprod.proto.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-207)

  Источник: [liquid.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1367) · [LMX adapter: audio.lm2:11034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11034) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:11034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33073f3205bfebe1).

  <a id="reading-method-capi_33073f3205bfebe1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L20926)

  Запустите скалярное произведение без создания object. Это менее эффективно, чем создание object, поскольку это неоптимизированная переносимая реализация, которая не использует преимущества расширений процессора. Он предназначен для обеспечения основы для сравнения производительности и удобного способа вызова операции скалярного произведения, когда быстрая операция не требуется.

  **Форма вызова [`dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L20926):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_run(input__v input__x input__n input__y)
  ```

  **Реализация C:** [dotprod.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-67)

  Источник: [liquid.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1318) · [LMX adapter: audio.lm2:20913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20913) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:20913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20913)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_979b227a12150fa8).

  <a id="reading-method-capi_979b227a12150fa8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20936)

  Это обеспечивает ту же неоптимизированную операцию, что и описанный выше method run(), но с развертыванием цикла в 4. Это немного быстрее, чем «run()», без развертывания цикла.

  **Форма вызова [`dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20936):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_run4(input__v input__x input__n input__y)
  ```

  **Реализация C:** [dotprod.proto.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-89)

  Источник: [liquid.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1333) · [LMX adapter: audio.lm2:20913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20913) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:20913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20913)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40a580315d5c6e74).

  <a id="reading-method-capi_40a580315d5c6e74"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L11015)

  Выберите method выполнения во время выполнения. Это устанавливается автоматически во время создания object; однако перенос этого method в общедоступный позволяет пользователю отменить автоматический выбор и упрощает внутреннее тестирование.

  **Форма вызова [`dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L11015):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_cccf_runtime_select(input__q input__select)
  ```

  **Реализация C:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-276)

  Источник: [liquid.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1387) · [LMX adapter: audio.lm2:11006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11006) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [LMX adapter: audio.lm2:11006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11006)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b616cdacc792dcba).

  <a id="reading-method-capi_b616cdacc792dcba"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6207)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6207):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_copy(input__q)
  ```

  **Реализация C:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-216)

  Источник: [liquid.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1378) · [LMX adapter: audio.lm2:6201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6201) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [LMX adapter: audio.lm2:6201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6201)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0032745630d27d54).

  <a id="reading-method-capi_0032745630d27d54"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19352)

  Создать object векторного скалярного произведения

  **Форма вызова [`dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19352):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_create(input__v input__n)
  ```

  **Реализация C:** [dotprod_crcf.av.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-131)

  Источник: [liquid.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1345) · [LMX adapter: audio.lm2:19344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19344) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [LMX adapter: audio.lm2:19344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19344)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef6d869a62afc307).

  <a id="reading-method-capi_ef6d869a62afc307"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L19359)

  Создайте векторный object скалярного произведения с коэффициентами, обращенными во времени

  **Форма вызова [`dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L19359):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_create_rev(input__v input__n)
  ```

  **Реализация C:** [dotprod_crcf.av.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-137)

  Источник: [liquid.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1351) · [LMX adapter: audio.lm2:19344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19344) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [LMX adapter: audio.lm2:19344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19344)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0b5ef877b6b0997).

  <a id="reading-method-capi_f0b5ef877b6b0997"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6217)

  Уничтожить object dotprod, освободив всю внутреннюю memory.

  **Форма вызова [`dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6217):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_crcf.av.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-164)

  Источник: [dotprod_crcf.av.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-163) · [liquid.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1381) · [LMX adapter: audio.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e8e6bc4b05a633b).

  <a id="reading-method-capi_4e8e6bc4b05a633b"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11109)

  Выполнить скалярное произведение во входном array

  **Форма вызова [`dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11109):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [dotprod_crcf.av.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-187)

  Источник: [liquid.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1396) · [LMX adapter: audio.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11100) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [LMX adapter: audio.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11100)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8e2fee70fa7e729).

  <a id="reading-method-capi_f8e2fee70fa7e729"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6223)

  Распечатать внутренние данные object dotprod на стандартный вывод

  **Форма вызова [`dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6223):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать object dotprod

  </details>

  **Реализация C:** [dotprod_crcf.av.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-177)

  Источник: [dotprod_crcf.av.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-176) · [liquid.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1384) · [LMX adapter: audio.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6211)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9233f959dd955eaf).

  <a id="reading-method-capi_9233f959dd955eaf"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11085)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается.

  **Форма вызова [`dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11085):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_recreate(input__q input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_crcf.av.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-144)

  Источник: [dotprod_crcf.av.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-143) · [liquid.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1357) · [LMX adapter: audio.lm2:11074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11074)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f8915aa98a9e6c6).

  <a id="reading-method-capi_3f8915aa98a9e6c6"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L11095)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается. Коэффициенты фильтра сохраняются в обратном порядке.

  **Форма вызова [`dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L11095):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_recreate_rev(input__q input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_crcf.av.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-154)

  Источник: [dotprod_crcf.av.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-153) · [liquid.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1367) · [LMX adapter: audio.lm2:11074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11074)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9d97e342ae911170).

  <a id="reading-method-capi_9d97e342ae911170"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L19245)

  Запустите скалярное произведение без создания object. Это менее эффективно, чем создание object, поскольку это неоптимизированная переносимая реализация, которая не использует преимущества расширений процессора. Он предназначен для обеспечения основы для сравнения производительности и удобного способа вызова операции скалярного произведения, когда быстрая операция не требуется.

  **Форма вызова [`dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L19245):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_run(input__v input__x input__n input__y)
  ```

  **Реализация C:** [dotprod_crcf.av.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-41)

  Источник: [liquid.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1318) · [LMX adapter: audio.lm2:19231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19231) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [LMX adapter: audio.lm2:19231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19231)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e960950f551d829).

  <a id="reading-method-capi_1e960950f551d829"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L19255)

  Это обеспечивает ту же неоптимизированную операцию, что и описанный выше method run(), но с развертыванием цикла в 4. Это немного быстрее, чем «run()», без развертывания цикла.

  **Форма вызова [`dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L19255):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_run4(input__v input__x input__n input__y)
  ```

  **Реализация C:** [dotprod_crcf.av.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-59)

  Источник: [liquid.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1333) · [LMX adapter: audio.lm2:19231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19231) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [LMX adapter: audio.lm2:19231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19231)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ef32b98218276df).

  <a id="reading-method-capi_2ef32b98218276df"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L11069)

  Выберите method выполнения во время выполнения. Это устанавливается автоматически во время создания object; однако перенос этого method в общедоступный позволяет пользователю отменить автоматический выбор и упрощает внутреннее тестирование.

  **Форма вызова [`dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L11069):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_crcf_runtime_select(input__q input__select)
  ```

  **Реализация C:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-276)

  Источник: [liquid.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1387) · [LMX adapter: audio.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11060) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [LMX adapter: audio.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11060)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eba4b0b00f45d77b).

  <a id="reading-method-capi_eba4b0b00f45d77b"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6234)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6234):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_copy(input__q)
  ```

  **Реализация C:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-216)

  Источник: [liquid.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1378) · [LMX adapter: audio.lm2:6228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6228) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [LMX adapter: audio.lm2:6228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e4e75e441f82f02).

  <a id="reading-method-capi_9e4e75e441f82f02"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19371)

  Создать object векторного скалярного произведения

  **Форма вызова [`dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19371):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_create(input__v input__n)
  ```

  **Реализация C:** [dotprod_rrrf.av.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-126)

  Источник: [liquid.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1345) · [LMX adapter: audio.lm2:19363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19363) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [LMX adapter: audio.lm2:19363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19363)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d295cb8a00e0ea5a).

  <a id="reading-method-capi_d295cb8a00e0ea5a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L19378)

  Создайте векторный object скалярного произведения с коэффициентами, обращенными во времени

  **Форма вызова [`dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L19378):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_create_rev(input__v input__n)
  ```

  **Реализация C:** [dotprod_rrrf.av.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-132)

  Источник: [liquid.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1351) · [LMX adapter: audio.lm2:19363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19363) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [LMX adapter: audio.lm2:19363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19363)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e705c36ff6dbbef6).

  <a id="reading-method-capi_e705c36ff6dbbef6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6244)

  Уничтожить object dotprod, освободив всю внутреннюю memory.

  **Форма вызова [`dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6244):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-159)

  Источник: [dotprod_rrrf.av.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-158) · [liquid.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1381) · [LMX adapter: audio.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6238)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9bff66a4df54e604).

  <a id="reading-method-capi_9bff66a4df54e604"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11137)

  Выполнить скалярное произведение во входном array

  **Форма вызова [`dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11137):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполнить векторизованное структурированное внутреннее скалярное произведение

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-182)

  Источник: [dotprod_rrrf.av.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-181) · [liquid.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1396) · [LMX adapter: audio.lm2:11128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87056c5558d16768).

  <a id="reading-method-capi_87056c5558d16768"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

  <a id="scenario-more_science_three_tap_smoothing"></a>
  **Сглаживание тремя коэффициентами**

  Сгладим отсчёты [2,4,6] взвешенной суммой с коэффициентами [0.25,0.5,0.25]. Объект скалярного произведения хранит коэффициенты для повторного применения.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/acoustic_liquid_dsp.lm2"

  ThreeTapSmoothing:
      return: int
      run:
          [3]float:
              weights := [0.25, 0.5, 0.25]
              samples := [2, 4, 6]
          result :float
          filter :audio.dsp\liquid_dsp\dotprod_rrrf audio.dsp\dotprod_rrrf_create(@weights[0] 3)
          standard.assert(filter != 0)
          standard.assert(audio.dsp\dotprod_rrrf_execute(filter @samples[0] @result) = acoustic_liquid_dsp.okay())
          standard.assert(result = 4)
          standard.assert(audio.dsp\dotprod_rrrf_destroy(filter) = acoustic_liquid_dsp.okay())
          standard.puts("three-tap smoothed sample = 4")
          return: 0
  ```

  Результат равен 4: 0.25·2+0.5·4+0.25·6. Сумма коэффициентов равна 1, поэтому постоянный сигнал сохранял бы свой уровень.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_three_tap_smoothing.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_three_tap_smoothing.lm3&lang=ru&ref=main#line-1)

- [`audio.dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6250)

  Распечатать внутренние данные object dotprod на стандартный вывод

  **Форма вызова [`dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6250):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать object dotprod

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-172)

  Источник: [dotprod_rrrf.av.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-171) · [liquid.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1384) · [LMX adapter: audio.lm2:6238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6238)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f28f782731669b4d).

  <a id="reading-method-capi_f28f782731669b4d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11153)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается.

  **Форма вызова [`dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11153):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_recreate(input__q input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-139)

  Источник: [dotprod_rrrf.av.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-138) · [liquid.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1357) · [LMX adapter: audio.lm2:11142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11142)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6859450607f3560e).

  <a id="reading-method-capi_6859450607f3560e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L11163)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается. Коэффициенты фильтра сохраняются в обратном порядке.

  **Форма вызова [`dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L11163):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_recreate_rev(input__q input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-149)

  Источник: [dotprod_rrrf.av.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-148) · [liquid.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1367) · [LMX adapter: audio.lm2:11142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11142)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5c9352b7995f355).

  <a id="reading-method-capi_a5c9352b7995f355"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L19160)

  Запустите скалярное произведение без создания object. Это менее эффективно, чем создание object, поскольку это неоптимизированная переносимая реализация, которая не использует преимущества расширений процессора. Он предназначен для обеспечения основы для сравнения производительности и удобного способа вызова операции скалярного произведения, когда быстрая операция не требуется.

  **Форма вызова [`dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L19160):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_run(input__v input__x input__n input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  базовое скалярное произведение

  базовое скалярное произведение _h: array коэффициентов [размер: 1 x _n]

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-41)

  Источник: [dotprod_rrrf.av.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-34) · [liquid.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1318) · [LMX adapter: audio.lm2:19147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19147)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_17e2ef6d4be10e1c).

  <a id="reading-method-capi_17e2ef6d4be10e1c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L19170)

  Это обеспечивает ту же неоптимизированную операцию, что и описанный выше method run(), но с развертыванием цикла в 4. Это немного быстрее, чем «run()», без развертывания цикла.

  **Форма вызова [`dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L19170):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_run4(input__v input__x input__n input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  базовое скалярное произведение, цикл развертки _h: array коэффициентов [размер: 1 x _n]

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-59)

  Источник: [dotprod_rrrf.av.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-54) · [liquid.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1333) · [LMX adapter: audio.lm2:19147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19147)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ff2a63206b27bc4).

  <a id="reading-method-capi_9ff2a63206b27bc4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L11123)

  Выберите method выполнения во время выполнения. Это устанавливается автоматически во время создания object; однако перенос этого method в общедоступный позволяет пользователю отменить автоматический выбор и упрощает внутреннее тестирование.

  **Форма вызова [`dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L11123):**

  ```lm2
  audio.dsp\liquid_dsp\dotprod_rrrf_runtime_select(input__q input__select)
  ```

  **Реализация C:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-276)

  Источник: [liquid.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1387) · [LMX adapter: audio.lm2:11114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11114) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [LMX adapter: audio.lm2:11114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11114)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_78d09da735df6c4f).

  <a id="reading-method-capi_78d09da735df6c4f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L31325)

  вычислить двоичное скалярное произведение двух целых чисел

  **Форма вызова [`liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L31325):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_bdotprod(input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  подсчитать двоичное скалярное произведение двух целых чисел

  </details>

  **Реализация C:** [byte_utilities.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-102)

  Источник: [byte_utilities.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-101) · [liquid.h:10894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10894) · [LMX adapter: audio.lm2:31318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_09a6e609b2a7237b).

  <a id="reading-method-capi_09a6e609b2a7237b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31363)

  вычислить двоичные скалярные произведения на битовых словах 16

  **Форма вызова [`liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L31363):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_bdotprod_uint16(input__x input__y)
  ```

  **Реализация C:** [byte_utilities.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-115)

  Источник: [byte_utilities.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-114) · [liquid.h:10901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10901) · [LMX adapter: audio.lm2:31356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31356)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_18630e5c9d395cf2).

  <a id="reading-method-capi_18630e5c9d395cf2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31391)

  вычислить двоичные скалярные произведения на битовых словах 32

  **Форма вызова [`liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L31391):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_bdotprod_uint32(input__x input__y)
  ```

  **Реализация C:** [byte_utilities.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-121)

  Источник: [byte_utilities.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-120) · [liquid.h:10904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10904) · [LMX adapter: audio.lm2:31384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31384)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e52df5fd3a811ba8).

  <a id="reading-method-capi_e52df5fd3a811ba8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L31419)

  вычислить двоичные скалярные произведения на битовых словах 8

  **Форма вызова [`liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L31419):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_bdotprod_uint8(input__x input__y)
  ```

  **Реализация C:** [byte_utilities.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-109)

  Источник: [byte_utilities.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-108) · [liquid.h:10898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10898) · [LMX adapter: audio.lm2:31412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31412)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_865ac4845101a6c2).

  <a id="reading-method-capi_865ac4845101a6c2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L21080)

  **Форма вызова [`liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L21080):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_sumsqcf(input__v input__n)
  ```

  **Реализация C — варианты исходников:** [sumsq.avx.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx.c&lang=ru#line-150) · [sumsq.avx512f.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx512f.c&lang=ru#line-137) · [sumsq.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.c&lang=ru#line-65) · [sumsq.sse.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.sse.c&lang=ru#line-165)

  Источник: [liquid.h:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1426) · [LMX adapter: audio.lm2:21073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21073)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87b9825e8babf609).

  <a id="reading-method-capi_87b9825e8babf609"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L19390)

  method суммы квадратов

  **Форма вызова [`liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L19390):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_sumsqf(input__v input__n)
  ```

  **Реализация C — варианты исходников:** [sumsq.avx.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx.c&lang=ru#line-137) · [sumsq.avx512f.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx512f.c&lang=ru#line-124) · [sumsq.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.c&lang=ru#line-36) · [sumsq.sse.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.sse.c&lang=ru#line-152)

  Источник: [liquid.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1419) · [LMX adapter: audio.lm2:19382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19382) · [liquid.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1423) · [LMX adapter: audio.lm2:19382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19382)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a66b900dca35d11c).

  <a id="reading-method-capi_a66b900dca35d11c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-vector"></a>
### Векторные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Входной вектор и второй вектор/выход выбранной операции; `_n` задаёт число компонентов. |
| `_z` | Выходной вектор для бинарных операций, имеющих отдельное назначение. |
| `_c`, `_a`, `_b` | Скалярный множитель, добавка или ограничивающие значения. |
| `_theta` | Угол поворота комплексных отсчётов в радианах. |

- [`audio.dsp\liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L5900)

  сравнить два значения (например, qsort), float single precision

  **Форма вызова [`liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L5900):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_compare_float(input__a input__b)
  ```

  <a id="worked-capi_9121422902cac25e"></a>
  **Пример на LMX · `liquid_compare_float`**

  Сверим ответ `liquid_compare_float` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\liquid_compare_float(_a _b)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [utility.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-70)

  Источник: [utility.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-69) · [liquid.h:11005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11005) · [LMX adapter: audio.lm2:5893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5893)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9121422902cac25e).

  <a id="reading-method-capi_9121422902cac25e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L21290)

  Вычислите абсолютное значение каждого элемента: y[i] = |x[i]|

  **Форма вызова [`liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L21290):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorcf_abs(input__x input__n input__y)
  ```

  **Реализация C:** [vector_trig.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-111)

  Источник: [liquid.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11069) · [LMX adapter: audio.lm2:21281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21281) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:21281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21281)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd5653cc988c683b).

  <a id="reading-method-capi_bd5653cc988c683b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L20965)

  Добавляем каждый элемент поточечно: z[i] = x[i] + y[i]

  **Форма вызова [`liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L20965):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorcf_add(input__x input__y input__n input__z)
  ```

  **Реализация C:** [vector_add.proto.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=ru#line-36)

  Источник: [liquid.h:11035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11035) · [LMX adapter: audio.lm2:20955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20955) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:20955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20955)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8b6341e8910f27c1).

  <a id="reading-method-capi_8b6341e8910f27c1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L21253)

  Добавьте скаляр к каждому элементу: y[i] = x[i] + c

  **Форма вызова [`liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L21253):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorcf_addscalar(input__x input__n input__c input__y)
  ```

  **Реализация C:** [vector_add.proto.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=ru#line-63)

  Источник: [liquid.h:11041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11041) · [LMX adapter: audio.lm2:21242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21242) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:21242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21242)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_781d34dbc0d3cb06).

  <a id="reading-method-capi_781d34dbc0d3cb06"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L21277)

  Вычислите угол каждого элемента: theta[i] = arg{ x[i] }

  **Форма вызова [`liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L21277):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorcf_carg(input__x input__n input__theta)
  ```

  **Реализация C:** [vector_trig.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-74)

  Источник: [liquid.h:11064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11064) · [LMX adapter: audio.lm2:21267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21267) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:21267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94d4002bc95c88d1).

  <a id="reading-method-capi_94d4002bc95c88d1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L19781)

  Вычислите комплексное вращение фаз: x[i] = exp{j theta[i]}

  **Форма вызова [`liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L19781):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorcf_cexpj(input__theta input__n input__x)
  ```

  **Реализация C:** [vector_trig.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-37)

  Источник: [liquid.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11059) · [LMX adapter: audio.lm2:19772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19772) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:19772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19772)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_49ac8f4b1ab95aaf).

  <a id="reading-method-capi_49ac8f4b1ab95aaf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0bb096e16acb95b)

  Инициализировать вектор скаляром: x[i] = c (скаляр)

  **Форма вызова `liquid_vectorcf_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11030) · [Описание LMX: acoustic_liquid_dsp.lmx:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1785) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Описание LMX: acoustic_liquid_dsp.lmx:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1785)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0bb096e16acb95b).

  <a id="reading-method-capi_b0bb096e16acb95b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20974)

  Умножьте каждый элемент поточечно: z[i] = x[i] * y[i]

  **Форма вызова [`liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20974):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorcf_mul(input__x input__y input__n input__z)
  ```

  **Реализация C:** [vectorcf_mul.neon.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorcf_mul.neon.c&lang=ru#line-37)

  Источник: [liquid.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11047) · [LMX adapter: audio.lm2:20955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20955) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:20955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20955)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ed74104fefa79e68).

  <a id="reading-method-capi_ed74104fefa79e68"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L21262)

  Умножьте каждый элемент на скаляр: y[i] = x[i] * c

  **Форма вызова [`liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L21262):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorcf_mulscalar(input__x input__n input__c input__y)
  ```

  **Реализация C:** [vectorcf_mul.neon.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorcf_mul.neon.c&lang=ru#line-86)

  Источник: [liquid.h:11053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11053) · [LMX adapter: audio.lm2:21242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21242) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:21242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21242)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a3570462ca467e6).

  <a id="reading-method-capi_5a3570462ca467e6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L21093)

  Вычислите норму l-2: sqrt{ sum{ |x|^2 } }

  **Форма вызова [`liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L21093):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorcf_norm(input__x input__n)
  ```

  **Реализация C:** [vector_norm.proto.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=ru#line-35)

  Источник: [liquid.h:11078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11078) · [LMX adapter: audio.lm2:21084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21084) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:21084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21084)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1cf4ca3c91befaf).

  <a id="reading-method-capi_d1cf4ca3c91befaf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L21364)

  Масштабируйте элементы вектора по норме l-2: y[i] = x[i]/norm(x)

  **Форма вызова [`liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L21364):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorcf_normalize(input__x input__n input__y)
  ```

  **Реализация C:** [vector_norm.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=ru#line-68)

  Источник: [liquid.h:11087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11087) · [LMX adapter: audio.lm2:21354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21354) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:21354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21354)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de4128be233ea05d).

  <a id="reading-method-capi_de4128be233ea05d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e38ab058af05a89)

  Вычислить норму l-p: { sum{ |x|^p } }^(1/p)

  **Форма вызова `liquid_vectorcf_pnorm`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11082) · [Описание LMX: acoustic_liquid_dsp.lmx:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1790) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Описание LMX: acoustic_liquid_dsp.lmx:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1790)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e38ab058af05a89).

  <a id="reading-method-capi_0e38ab058af05a89"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a4efd7a166ac5e4)

  Вычислите сумму квадратов: sum{ |x|^2 }

  **Форма вызова `liquid_vectorcf_sumsq`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11074) · [Описание LMX: acoustic_liquid_dsp.lmx:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1791) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Описание LMX: acoustic_liquid_dsp.lmx:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1791)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4a4efd7a166ac5e4).

  <a id="reading-method-capi_4a4efd7a166ac5e4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L19604)

  Вычислите абсолютное значение каждого элемента: y[i] = |x[i]|

  **Форма вызова [`liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L19604):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorf_abs(input__x input__n input__y)
  ```

  **Реализация C:** [vector_trig.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-111)

  Источник: [liquid.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11069) · [LMX adapter: audio.lm2:19595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19595) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [LMX adapter: audio.lm2:19595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19595)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebeec61c07fb2ebf).

  <a id="reading-method-capi_ebeec61c07fb2ebf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L19199)

  Добавляем каждый элемент поточечно: z[i] = x[i] + y[i]

  **Форма вызова [`liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L19199):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorf_add(input__x input__y input__n input__z)
  ```

  **Реализация C:** [vector_add.proto.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=ru#line-36)

  Источник: [liquid.h:11035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11035) · [LMX adapter: audio.lm2:19189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19189) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [LMX adapter: audio.lm2:19189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19189)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48270a75d9ad3854).

  <a id="reading-method-capi_48270a75d9ad3854"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L19459)

  Добавьте скаляр к каждому элементу: y[i] = x[i] + c

  **Форма вызова [`liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L19459):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorf_addscalar(input__x input__n input__c input__y)
  ```

  **Реализация C:** [vector_add.proto.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=ru#line-63)

  Источник: [liquid.h:11041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11041) · [LMX adapter: audio.lm2:19448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19448) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [LMX adapter: audio.lm2:19448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19448)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a72f24db67ad1bb).

  <a id="reading-method-capi_5a72f24db67ad1bb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L19577)

  Вычислите угол каждого элемента: theta[i] = arg{ x[i] }

  **Форма вызова [`liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L19577):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorf_carg(input__x input__n input__theta)
  ```

  **Реализация C:** [vector_trig.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-74)

  Источник: [liquid.h:11064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11064) · [LMX adapter: audio.lm2:19568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19568) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [LMX adapter: audio.lm2:19568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fcc577c7b14c1103).

  <a id="reading-method-capi_fcc577c7b14c1103"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L19564)

  Вычислите комплексное вращение фаз: x[i] = exp{j theta[i]}

  **Форма вызова [`liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L19564):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorf_cexpj(input__theta input__n input__x)
  ```

  **Реализация C:** [vector_trig.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-37)

  Источник: [liquid.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11059) · [LMX adapter: audio.lm2:19553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19553) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [LMX adapter: audio.lm2:19553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19553)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33fafbad0159dd81).

  <a id="reading-method-capi_33fafbad0159dd81"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a8644c103975aab8)

  Инициализировать вектор скаляром: x[i] = c (скаляр)

  **Форма вызова `liquid_vectorf_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11030) · [Описание LMX: acoustic_liquid_dsp.lmx:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1797) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Описание LMX: acoustic_liquid_dsp.lmx:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a8644c103975aab8).

  <a id="reading-method-capi_a8644c103975aab8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L19208)

  Умножьте каждый элемент поточечно: z[i] = x[i] * y[i]

  **Форма вызова [`liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L19208):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorf_mul(input__x input__y input__n input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  векторное умножение (AVX)

  </details>

  **Реализация C:** [vectorf_mul.avx.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=ru#line-30)

  Источник: [vectorf_mul.avx.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=ru#line-23) · [liquid.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11047) · [LMX adapter: audio.lm2:19189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19189)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3ea0357c334a08d).

  <a id="reading-method-capi_a3ea0357c334a08d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L19468)

  Умножьте каждый элемент на скаляр: y[i] = x[i] * c

  **Форма вызова [`liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L19468):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorf_mulscalar(input__x input__n input__c input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  базовое векторное скалярное умножение, разворачивающийся цикл

  </details>

  **Реализация C:** [vectorf_mul.avx.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=ru#line-63)

  Источник: [vectorf_mul.avx.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=ru#line-62) · [liquid.h:11053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11053) · [LMX adapter: audio.lm2:19448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19448)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5dfa8bdf4f503c6f).

  <a id="reading-method-capi_5dfa8bdf4f503c6f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L19402)

  Вычислите норму l-2: sqrt{ sum{ |x|^2 } }

  **Форма вызова [`liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L19402):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorf_norm(input__x input__n)
  ```

  **Реализация C:** [vector_norm.proto.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=ru#line-35)

  Источник: [liquid.h:11078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11078) · [LMX adapter: audio.lm2:19394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19394) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [LMX adapter: audio.lm2:19394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4678e89c9d02f646).

  <a id="reading-method-capi_4678e89c9d02f646"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L19612)

  Масштабируйте элементы вектора по норме l-2: y[i] = x[i]/norm(x)

  **Форма вызова [`liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L19612):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vectorf_normalize(input__x input__n input__y)
  ```

  **Реализация C:** [vector_norm.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=ru#line-68)

  Источник: [liquid.h:11087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11087) · [LMX adapter: audio.lm2:19595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19595) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [LMX adapter: audio.lm2:19595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19595)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e61095eec668d64).

  <a id="reading-method-capi_0e61095eec668d64"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ef07890663f7be8)

  Вычислить норму l-p: { sum{ |x|^p } }^(1/p)

  **Форма вызова `liquid_vectorf_pnorm`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11082) · [Описание LMX: acoustic_liquid_dsp.lmx:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1802) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Описание LMX: acoustic_liquid_dsp.lmx:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1802)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ef07890663f7be8).

  <a id="reading-method-capi_7ef07890663f7be8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97972fa471d7d59d)

  Вычислите сумму квадратов: sum{ |x|^2 }

  **Форма вызова `liquid_vectorf_sumsq`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11074) · [Описание LMX: acoustic_liquid_dsp.lmx:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1803) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Описание LMX: acoustic_liquid_dsp.lmx:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1803)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97972fa471d7d59d).

  <a id="reading-method-capi_97972fa471d7d59d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-audio-log"></a>
### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Уровень, исходная позиция, формат и подготовленный список аргументов сообщения. |

- [`audio.dsp\liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L16581)

  добавить сообщение журнала в регистратор с переменными argument

  **Форма вызова [`liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L16581):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_vlog(input__q input__level input__file input__line input__format input__ap)
  ```

  <a id="worked-capi_7816f04ef38903c7"></a>
  **Пример на LMX · `liquid_vlog`**

  Сверим ответ `liquid_vlog` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\liquid_vlog(_q _level _file _line _format _ap)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  добавить сообщение журнала с переменными argument

  </details>

  **Реализация C — варианты исходников:** [logging.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-635) · [logging.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-780)

  Источник: [logging.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-779) · [liquid.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-507) · [LMX adapter: audio.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16565)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7816f04ef38903c7).

  <a id="reading-method-capi_7816f04ef38903c7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-matrix-real"></a>
### Плотные вещественные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio.dsp\matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L18463)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L18463):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_add(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8250) · [LMX adapter: audio.lm2:18450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18450) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18450)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54464142d746be0b).

  <a id="reading-method-capi_54464142d746be0b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L18927)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L18927):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-135)

  Источник: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8406) · [LMX adapter: audio.lm2:18907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18907) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18907)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d686bf44992b7d6).

  <a id="reading-method-capi_7d686bf44992b7d6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L18657)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L18657):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=ru#line-45)

  Источник: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8496) · [LMX adapter: audio.lm2:18644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18644) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18644)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cee4b1914f291825).

  <a id="reading-method-capi_cee4b1914f291825"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L18609)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L18609):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_chol(input__a input__n input__l)
  ```

  **Реализация C:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8562) · [LMX adapter: audio.lm2:18598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18598) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18598)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b25736fd29780de7).

  <a id="reading-method-capi_b25736fd29780de7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L18717)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L18717):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_det(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8337) · [LMX adapter: audio.lm2:18708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18708) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18708)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_275e59b6d458e644).

  <a id="reading-method-capi_275e59b6d458e644"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L18445)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L18445):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_div(input__x input__y input__z input__n)
  ```

  **Реализация C:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-156)

  Источник: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8326) · [LMX adapter: audio.lm2:18435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18435) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18435)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_77c553f7b090b5b3).

  <a id="reading-method-capi_77c553f7b090b5b3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L18578)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L18578):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_eye(input__x input__n)
  ```

  **Реализация C:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-47)

  Источник: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8430) · [LMX adapter: audio.lm2:18570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18570) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18570)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83a9d221ea2e64ab).

  <a id="reading-method-capi_83a9d221ea2e64ab"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L18730)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L18730):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_gjelim(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-79)

  Источник: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8452) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d49e4b65a8a5891).

  <a id="reading-method-capi_0d49e4b65a8a5891"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L18794)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L18794):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_gramschmidt(input__A input__r input__c input__v)
  ```

  **Реализация C:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8536) · [LMX adapter: audio.lm2:18783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18783) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18783)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e110ba7761635e8c).

  <a id="reading-method-capi_e110ba7761635e8c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L18738)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L18738):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_hermitian(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-231)

  Источник: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8353) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ba7f0c2c5023831).

  <a id="reading-method-capi_6ba7f0c2c5023831"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L18809)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L18809):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **Реализация C:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-349)

  Источник: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8394) · [LMX adapter: audio.lm2:18798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18798) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18798)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f09900be6d119dfc).

  <a id="reading-method-capi_f09900be6d119dfc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L18746)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L18746):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_inv(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-29)

  Источник: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8422) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4b4e2baf0467e1b).

  <a id="reading-method-capi_f4b4e2baf0467e1b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L18667)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L18667):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8484) · [LMX adapter: audio.lm2:18644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18644) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18644)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e7b679af76fcbe8).

  <a id="reading-method-capi_6e7b679af76fcbe8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L18891)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L18891):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-30)

  Источник: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8508) · [LMX adapter: audio.lm2:18878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18878) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18878)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40f3cf52a5e1fbd3).

  <a id="reading-method-capi_40f3cf52a5e1fbd3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L18902)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L18902):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8522) · [LMX adapter: audio.lm2:18878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18878) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18878)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f892a67023096289).

  <a id="reading-method-capi_f892a67023096289"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L18942)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L18942):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-105)

  Источник: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8310) · [LMX adapter: audio.lm2:18907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18907) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18907)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7da86d9a23845db).

  <a id="reading-method-capi_f7da86d9a23845db"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L18839)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L18839):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **Реализация C:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-316)

  Источник: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8383) · [LMX adapter: audio.lm2:18828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18828) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18828)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5ae939da9a9bada6).

  <a id="reading-method-capi_5ae939da9a9bada6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L18854)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L18854):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **Реализация C:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-248)

  Источник: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8361) · [LMX adapter: audio.lm2:18843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18843) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18843)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ffec1aca72e6e39e).

  <a id="reading-method-capi_ffec1aca72e6e39e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L18754)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L18754):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_ones(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-59)

  Источник: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8436) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b82b7fbbed7fe41).

  <a id="reading-method-capi_3b82b7fbbed7fe41"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L18475)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L18475):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_pdiv(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-91)

  Источник: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8295) · [LMX adapter: audio.lm2:18450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18450) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18450)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9303a2a0bd25df00).

  <a id="reading-method-capi_9303a2a0bd25df00"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L18958)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L18958):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_pivot(input__x input__r input__c input__i input__j)
  ```

  **Реализация C:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-125)

  Источник: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8460) · [LMX adapter: audio.lm2:18947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18947) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18947)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fedd017d9e428bec).

  <a id="reading-method-capi_fedd017d9e428bec"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L18487)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L18487):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_pmul(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-73)

  Источник: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8280) · [LMX adapter: audio.lm2:18450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18450) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18450)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_372cdcc67fb59b91).

  <a id="reading-method-capi_372cdcc67fb59b91"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L18762)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L18762):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_print(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8242) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_456525146de2a45a).

  <a id="reading-method-capi_456525146de2a45a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L18873)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  **Форма вызова [`matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L18873):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  Примечание: все матрицы квадратные.

  </details>

  **Реализация C:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=ru#line-33)

  Источник: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8546) · [LMX adapter: audio.lm2:18859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18859) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18859)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f66d44f000861fa8).

  <a id="reading-method-capi_f66d44f000861fa8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L18499)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L18499):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_sub(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8265) · [LMX adapter: audio.lm2:18450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18450) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18450)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ee78711518f7084a).

  <a id="reading-method-capi_ee78711518f7084a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L18973)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L18973):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  <a id="worked-capi_893e6947463f6256"></a>
  **Пример на LMX · `matrix_swaprows`**

  В каждой из двух строк матрицы хранятся три измерения. Поменяем строки местами в том же буфере.

  ```lm2
  uint:
      rows := 2, columns := 3
  status :int audio.dsp\liquid_dsp\matrix_swaprows(readings rows columns 0 1)
  ```

  При нулевом коде первые три элемента `readings` содержат бывшую вторую строку, а следующие три — первую.

  **Реализация C:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-153)

  Источник: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8472) · [LMX adapter: audio.lm2:18962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18962) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18962)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_893e6947463f6256).

  <a id="reading-method-capi_893e6947463f6256"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L18770)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L18770):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_trans(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-216)

  Источник: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8345) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a467724517213f7).

  <a id="reading-method-capi_5a467724517213f7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L18824)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L18824):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **Реализация C:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-282)

  Источник: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8372) · [LMX adapter: audio.lm2:18813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18813) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18813)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be8756c1f5f64743).

  <a id="reading-method-capi_be8756c1f5f64743"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L18778)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L18778):**

  ```lm2
  audio.dsp\liquid_dsp\matrix_zeros(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8444) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [LMX adapter: audio.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18721)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1fcf848f8f1174d).

  <a id="reading-method-capi_d1fcf848f8f1174d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L20156)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L20156):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_add(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8250) · [LMX adapter: audio.lm2:20143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20143) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20143)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8270dab30131d625).

  <a id="reading-method-capi_8270dab30131d625"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L20586)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L20586):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-135)

  Источник: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8406) · [LMX adapter: audio.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20566) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20566)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae79ab88286b53f2).

  <a id="reading-method-capi_ae79ab88286b53f2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L20379)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L20379):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=ru#line-45)

  Источник: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8496) · [LMX adapter: audio.lm2:20366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20366) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20366)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1facc4a600332ddb).

  <a id="reading-method-capi_1facc4a600332ddb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L20317)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L20317):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_chol(input__a input__n input__l)
  ```

  **Реализация C:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8562) · [LMX adapter: audio.lm2:20306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20306) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20306)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_af6e525a65c118dc).

  <a id="reading-method-capi_af6e525a65c118dc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L20485)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L20485):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_det(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8337) · [LMX adapter: audio.lm2:20476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20476) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20476)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dab45e2cb5c36bc8).

  <a id="reading-method-capi_dab45e2cb5c36bc8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L20207)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L20207):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_div(input__x input__y input__z input__n)
  ```

  **Реализация C:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-156)

  Источник: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8326) · [LMX adapter: audio.lm2:20197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20197) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20197)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4087956fb5a971f).

  <a id="reading-method-capi_f4087956fb5a971f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L20286)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L20286):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_eye(input__x input__n)
  ```

  **Реализация C:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-47)

  Источник: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8430) · [LMX adapter: audio.lm2:20278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20278) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20278)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7cd63aa22e6d1d68).

  <a id="reading-method-capi_7cd63aa22e6d1d68"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L20424)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L20424):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_gjelim(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-79)

  Источник: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8452) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_474603aeeb9be99e).

  <a id="reading-method-capi_474603aeeb9be99e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20501)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20501):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_gramschmidt(input__A input__r input__c input__v)
  ```

  **Реализация C:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8536) · [LMX adapter: audio.lm2:20490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20490) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20490)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_424e5a062f7b1320).

  <a id="reading-method-capi_424e5a062f7b1320"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20432)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20432):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_hermitian(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-231)

  Источник: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8353) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83f1b9dc71e6c2b8).

  <a id="reading-method-capi_83f1b9dc71e6c2b8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L20516)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L20516):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **Реализация C:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-349)

  Источник: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8394) · [LMX adapter: audio.lm2:20505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20505) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20505)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93bb39d6ceba58a6).

  <a id="reading-method-capi_93bb39d6ceba58a6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L20440)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L20440):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_inv(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-29)

  Источник: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8422) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55953d0dadbe7c13).

  <a id="reading-method-capi_55953d0dadbe7c13"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L20389)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L20389):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8484) · [LMX adapter: audio.lm2:20366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20366) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20366)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1351b8ce2e39422).

  <a id="reading-method-capi_c1351b8ce2e39422"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20638)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20638):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-30)

  Источник: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8508) · [LMX adapter: audio.lm2:20625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20625) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20625)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b4ce95a194257b8).

  <a id="reading-method-capi_0b4ce95a194257b8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20649)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20649):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8522) · [LMX adapter: audio.lm2:20625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20625) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20625)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f31c1a8b1dc3284c).

  <a id="reading-method-capi_f31c1a8b1dc3284c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L20601)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L20601):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-105)

  Источник: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8310) · [LMX adapter: audio.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20566) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20566)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67d2368662684c08).

  <a id="reading-method-capi_67d2368662684c08"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20546)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20546):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **Реализация C:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-316)

  Источник: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8383) · [LMX adapter: audio.lm2:20535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20535) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20535)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e0787d116d6e2627).

  <a id="reading-method-capi_e0787d116d6e2627"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L20561)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L20561):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **Реализация C:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-248)

  Источник: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8361) · [LMX adapter: audio.lm2:20550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20550) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20550)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1414a4be3666664).

  <a id="reading-method-capi_a1414a4be3666664"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L20448)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L20448):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_ones(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-59)

  Источник: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8436) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c44fc2c07111a00f).

  <a id="reading-method-capi_c44fc2c07111a00f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20168)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20168):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_pdiv(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-91)

  Источник: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8295) · [LMX adapter: audio.lm2:20143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20143) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20143)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae9144f525a37f44).

  <a id="reading-method-capi_ae9144f525a37f44"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20665)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20665):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_pivot(input__x input__r input__c input__i input__j)
  ```

  **Реализация C:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-125)

  Источник: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8460) · [LMX adapter: audio.lm2:20654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20654) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20654)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3271e53fa21c7d70).

  <a id="reading-method-capi_3271e53fa21c7d70"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20180)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20180):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_pmul(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-73)

  Источник: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8280) · [LMX adapter: audio.lm2:20143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20143) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20143)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_714ba7c1d778672a).

  <a id="reading-method-capi_714ba7c1d778672a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L20456)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L20456):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_print(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8242) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_74030588e78fb5a5).

  <a id="reading-method-capi_74030588e78fb5a5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20620)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  **Форма вызова [`matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20620):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  Примечание: все матрицы квадратные.

  </details>

  **Реализация C:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=ru#line-33)

  Источник: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8546) · [LMX adapter: audio.lm2:20606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20606) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20606)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f85826402a8461a).

  <a id="reading-method-capi_4f85826402a8461a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L20192)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L20192):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_sub(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8265) · [LMX adapter: audio.lm2:20143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20143) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20143)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_225ac6c4f8f00655).

  <a id="reading-method-capi_225ac6c4f8f00655"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20680)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20680):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  **Реализация C:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-153)

  Источник: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8472) · [LMX adapter: audio.lm2:20669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20669) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20669)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9c5c6ccaecb10701).

  <a id="reading-method-capi_9c5c6ccaecb10701"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L20464)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L20464):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_trans(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-216)

  Источник: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8345) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c698c194561361db).

  <a id="reading-method-capi_c698c194561361db"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L20531)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L20531):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **Реализация C:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-282)

  Источник: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8372) · [LMX adapter: audio.lm2:20520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20520) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20520)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57d6965e56c78b3d).

  <a id="reading-method-capi_57d6965e56c78b3d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L20472)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L20472):**

  ```lm2
  audio.dsp\liquid_dsp\matrixc_zeros(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8444) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [LMX adapter: audio.lm2:20415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ffe3ed2062a8e7ad).

  <a id="reading-method-capi_ffe3ed2062a8e7ad"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L19034)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L19034):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_add(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8250) · [LMX adapter: audio.lm2:19021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19021) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19021)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ac2d74b0dcc123b).

  <a id="reading-method-capi_0ac2d74b0dcc123b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L20075)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L20075):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-135)

  Источник: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8406) · [LMX adapter: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20055) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_faebb9dba3ac5ba4).

  <a id="reading-method-capi_faebb9dba3ac5ba4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L19645)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L19645):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=ru#line-45)

  Источник: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8496) · [LMX adapter: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b2cb4660495fa62c).

  <a id="reading-method-capi_b2cb4660495fa62c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L19533)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L19533):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_chol(input__a input__n input__l)
  ```

  **Реализация C:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8562) · [LMX adapter: audio.lm2:19522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19522) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19522)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_161f9ed06a5a5dc2).

  <a id="reading-method-capi_161f9ed06a5a5dc2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L19834)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L19834):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_det(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8337) · [LMX adapter: audio.lm2:19825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19825) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19825)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a19c979deb90f7fb).

  <a id="reading-method-capi_a19c979deb90f7fb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L19016)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L19016):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_div(input__x input__y input__z input__n)
  ```

  **Реализация C:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-156)

  Источник: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8326) · [LMX adapter: audio.lm2:19006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19006) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19006)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37a11dd1133c2953).

  <a id="reading-method-capi_37a11dd1133c2953"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L19414)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L19414):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_eye(input__x input__n)
  ```

  **Реализация C:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-47)

  Источник: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8430) · [LMX adapter: audio.lm2:19406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19406) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8bee327f37a5bc6e).

  <a id="reading-method-capi_8bee327f37a5bc6e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L19847)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L19847):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_gjelim(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-79)

  Источник: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8452) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_010b11ef36d54aa6).

  <a id="reading-method-capi_010b11ef36d54aa6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L19911)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L19911):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_gramschmidt(input__A input__r input__c input__v)
  ```

  **Реализация C:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8536) · [LMX adapter: audio.lm2:19900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19900) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19900)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb1ae5451a6c93ad).

  <a id="reading-method-capi_cb1ae5451a6c93ad"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L19855)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L19855):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_hermitian(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-231)

  Источник: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8353) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_112a18910136784b).

  <a id="reading-method-capi_112a18910136784b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L19926)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L19926):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **Реализация C:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-349)

  Источник: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8394) · [LMX adapter: audio.lm2:19915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19915) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19915)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b884ae9613635a05).

  <a id="reading-method-capi_b884ae9613635a05"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L19863)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L19863):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_inv(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-29)

  Источник: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8422) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ade29b8d2f82910).

  <a id="reading-method-capi_4ade29b8d2f82910"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L19655)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L19655):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8484) · [LMX adapter: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c104110be70d6fe6).

  <a id="reading-method-capi_c104110be70d6fe6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20039)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20039):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-30)

  Источник: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8508) · [LMX adapter: audio.lm2:20026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20026) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:20026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20026)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_603a45281c305d22).

  <a id="reading-method-capi_603a45281c305d22"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20050)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20050):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8522) · [LMX adapter: audio.lm2:20026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20026) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:20026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20026)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_64a8c78ebfcd1e99).

  <a id="reading-method-capi_64a8c78ebfcd1e99"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20090)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20090):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-105)

  Источник: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8310) · [LMX adapter: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20055) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87521c170ed40a54).

  <a id="reading-method-capi_87521c170ed40a54"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L19956)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L19956):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **Реализация C:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-316)

  Источник: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8383) · [LMX adapter: audio.lm2:19945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19945) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19945)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_617222a9ff42f4af).

  <a id="reading-method-capi_617222a9ff42f4af"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L19971)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L19971):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **Реализация C:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-248)

  Источник: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8361) · [LMX adapter: audio.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19960) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19960)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b1728a238459221).

  <a id="reading-method-capi_4b1728a238459221"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L19871)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L19871):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_ones(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-59)

  Источник: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8436) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f45ab0a56e206cc1).

  <a id="reading-method-capi_f45ab0a56e206cc1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L19046)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L19046):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_pdiv(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-91)

  Источник: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8295) · [LMX adapter: audio.lm2:19021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19021) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19021)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4da8c59793c4bc37).

  <a id="reading-method-capi_4da8c59793c4bc37"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20106)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20106):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_pivot(input__x input__r input__c input__i input__j)
  ```

  **Реализация C:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-125)

  Источник: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8460) · [LMX adapter: audio.lm2:20095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20095) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:20095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20095)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b4dbf5084ae2dbc).

  <a id="reading-method-capi_4b4dbf5084ae2dbc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L19058)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L19058):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_pmul(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-73)

  Источник: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8280) · [LMX adapter: audio.lm2:19021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19021) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19021)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04ad95e0ce082cd5).

  <a id="reading-method-capi_04ad95e0ce082cd5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L19879)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L19879):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_print(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8242) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fb5f6b05255f0fe).

  <a id="reading-method-capi_1fb5f6b05255f0fe"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L19990)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  **Форма вызова [`matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L19990):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  Примечание: все матрицы квадратные.

  </details>

  **Реализация C:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=ru#line-33)

  Источник: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8546) · [LMX adapter: audio.lm2:19976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19976) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19976)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b4789db6bcda72a).

  <a id="reading-method-capi_2b4789db6bcda72a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L19070)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L19070):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_sub(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8265) · [LMX adapter: audio.lm2:19021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19021) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19021)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d78966d4c41bec8).

  <a id="reading-method-capi_5d78966d4c41bec8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20121)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20121):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  **Реализация C:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-153)

  Источник: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8472) · [LMX adapter: audio.lm2:20110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20110) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:20110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20110)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03a24f038e1182a9).

  <a id="reading-method-capi_03a24f038e1182a9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L19887)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L19887):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_trans(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-216)

  Источник: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8345) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_81b40cd27a01b698).

  <a id="reading-method-capi_81b40cd27a01b698"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L19941)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L19941):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **Реализация C:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-282)

  Источник: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8372) · [LMX adapter: audio.lm2:19930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19930) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19930)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7680d6edef7e79f7).

  <a id="reading-method-capi_7680d6edef7e79f7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L19895)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L19895):**

  ```lm2
  audio.dsp\liquid_dsp\matrixf_zeros(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8444) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [LMX adapter: audio.lm2:19838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f39e0c555a55828).

  <a id="reading-method-capi_7f39e0c555a55828"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-matrix-complex"></a>
### Плотные комплексные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio.dsp\matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L20727)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L20727):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_add(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8250) · [LMX adapter: audio.lm2:20714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20714) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:20714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20714)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1199e78b589a246d).

  <a id="reading-method-capi_1199e78b589a246d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L21717)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L21717):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-135)

  Источник: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8406) · [LMX adapter: audio.lm2:21697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21697) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21697)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_344705fa8146be57).

  <a id="reading-method-capi_344705fa8146be57"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21382)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21382):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=ru#line-45)

  Источник: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8496) · [LMX adapter: audio.lm2:21369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21369) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21369)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48f337d506b2d836).

  <a id="reading-method-capi_48f337d506b2d836"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L21306)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L21306):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_chol(input__a input__n input__l)
  ```

  **Реализация C:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8562) · [LMX adapter: audio.lm2:21295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21295) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21295)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d98902c7b94b546).

  <a id="reading-method-capi_4d98902c7b94b546"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L21568)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L21568):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_det(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8337) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48612305da25cd1b).

  <a id="reading-method-capi_48612305da25cd1b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L20778)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L20778):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_div(input__x input__y input__z input__n)
  ```

  **Реализация C:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-156)

  Источник: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8326) · [LMX adapter: audio.lm2:20768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20768) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:20768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20768)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5f6a6a0e5ec27ae).

  <a id="reading-method-capi_c5f6a6a0e5ec27ae"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L21112)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L21112):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_eye(input__x input__n)
  ```

  **Реализация C:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-47)

  Источник: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8430) · [LMX adapter: audio.lm2:21097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21097) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21097)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd014f0618f5aa3c).

  <a id="reading-method-capi_bd014f0618f5aa3c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21507)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21507):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_gjelim(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-79)

  Источник: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8452) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be75e8908ae65210).

  <a id="reading-method-capi_be75e8908ae65210"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21584)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21584):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_gramschmidt(input__A input__r input__c input__v)
  ```

  **Реализация C:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8536) · [LMX adapter: audio.lm2:21573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21573) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21573)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8b24dfdda1a86bc8).

  <a id="reading-method-capi_8b24dfdda1a86bc8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21515)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21515):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_hermitian(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-231)

  Источник: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8353) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d8dd7fe3c46e2d91).

  <a id="reading-method-capi_d8dd7fe3c46e2d91"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21599)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21599):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **Реализация C:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-349)

  Источник: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8394) · [LMX adapter: audio.lm2:21588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21588) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21588)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c570e7fe646f459).

  <a id="reading-method-capi_5c570e7fe646f459"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L21523)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L21523):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_inv(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-29)

  Источник: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8422) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99134ada36a24ae0).

  <a id="reading-method-capi_99134ada36a24ae0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21392)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21392):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8484) · [LMX adapter: audio.lm2:21369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21369) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21369)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37f0b004b0488dc1).

  <a id="reading-method-capi_37f0b004b0488dc1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21681)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21681):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-30)

  Источник: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8508) · [LMX adapter: audio.lm2:21668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21668) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21668)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f110efaed94e8a5).

  <a id="reading-method-capi_2f110efaed94e8a5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21692)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21692):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8522) · [LMX adapter: audio.lm2:21668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21668) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21668)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f62811ee96a05f14).

  <a id="reading-method-capi_f62811ee96a05f14"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21732)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21732):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-105)

  Источник: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8310) · [LMX adapter: audio.lm2:21697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21697) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21697)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_edcdcde08c9ff7da).

  <a id="reading-method-capi_edcdcde08c9ff7da"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21629)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21629):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **Реализация C:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-316)

  Источник: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8383) · [LMX adapter: audio.lm2:21618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21618) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21618)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c95c0465f3731922).

  <a id="reading-method-capi_c95c0465f3731922"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21644)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21644):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **Реализация C:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-248)

  Источник: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8361) · [LMX adapter: audio.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21633) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63aec61ead08fb3a).

  <a id="reading-method-capi_63aec61ead08fb3a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L21531)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L21531):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_ones(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-59)

  Источник: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8436) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ec45c1b49c5ce163).

  <a id="reading-method-capi_ec45c1b49c5ce163"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20739)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20739):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_pdiv(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-91)

  Источник: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8295) · [LMX adapter: audio.lm2:20714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20714) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:20714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20714)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_631b3cdbae9dbe3b).

  <a id="reading-method-capi_631b3cdbae9dbe3b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21748)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21748):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_pivot(input__x input__r input__c input__i input__j)
  ```

  **Реализация C:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-125)

  Источник: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8460) · [LMX adapter: audio.lm2:21737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21737) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21737)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a53148b2c6fbf85d).

  <a id="reading-method-capi_a53148b2c6fbf85d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20751)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20751):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_pmul(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-73)

  Источник: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8280) · [LMX adapter: audio.lm2:20714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20714) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:20714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20714)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8161fb55ae580d2).

  <a id="reading-method-capi_f8161fb55ae580d2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L21539)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L21539):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_print(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8242) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6095a1968d7cf7f9).

  <a id="reading-method-capi_6095a1968d7cf7f9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21663)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  **Форма вызова [`matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21663):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  Примечание: все матрицы квадратные.

  </details>

  **Реализация C:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=ru#line-33)

  Источник: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8546) · [LMX adapter: audio.lm2:21649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21649) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d3c14d7615305f8).

  <a id="reading-method-capi_3d3c14d7615305f8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L20763)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L20763):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_sub(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8265) · [LMX adapter: audio.lm2:20714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20714) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:20714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20714)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82481dbcbbf53fed).

  <a id="reading-method-capi_82481dbcbbf53fed"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21763)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21763):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  <a id="worked-capi_285a09891566887a"></a>
  **Пример на LMX · `matrixcf_swaprows`**

  В матрице комплексных чисел из трёх строк и двух столбцов поменяем местами первую и последнюю строки.

  ```lm2
  uint:
      rows := 3, columns := 2
  status :int audio.dsp\liquid_dsp\matrixcf_swaprows(samples rows columns 0 2)
  ```

  Строки нумеруются с нуля. После обмена строк 0 и 2 средняя строка остаётся на месте. Ноль в `status` означает успех.

  **Реализация C:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-153)

  Источник: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8472) · [LMX adapter: audio.lm2:21752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21752) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21752)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_285a09891566887a).

  <a id="reading-method-capi_285a09891566887a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L21547)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L21547):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_trans(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-216)

  Источник: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8345) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7fb3578f2bf1f43).

  <a id="reading-method-capi_e7fb3578f2bf1f43"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21614)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21614):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **Реализация C:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-282)

  Источник: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8372) · [LMX adapter: audio.lm2:21603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21603) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21603)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72fb0d8a790e98cd).

  <a id="reading-method-capi_72fb0d8a790e98cd"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21555)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21555):**

  ```lm2
  audio.dsp\liquid_dsp\matrixcf_zeros(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8444) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [LMX adapter: audio.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21498)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50fd403890c9778d).

  <a id="reading-method-capi_50fd403890c9778d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_p`, `_poly`, `_k` | Коэффициенты по возрастанию степени; `_k` — их число, степень равна `_k−1`. При fit сюда записывается результат. |
| `_x`, `_y`, `_n`, `_x0` | Для fit/interpolation — `_n` точек и их значений; `_x0` — точка вычисления. Для `val` `_x` — одно значение аргумента. |
| `_w`, `_roots` | Барицентрические веса либо выходной массив `_k−1` корней. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Множимые полиномы с указанными порядками и массив коэффициентов результата. |

- [`audio.dsp\poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L18703)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L18703):**

  ```lm2
  audio.dsp\liquid_dsp\poly_findroots(input__poly input__n input__roots)
  ```

  **Реализация C:** [poly.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.c&lang=ru#line-51)

  Источник: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8114) · [LMX adapter: audio.lm2:18693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18693) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18693)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f576b3ea87632e0).

  <a id="reading-method-capi_2f576b3ea87632e0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_809342120ac699ce)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `poly_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8131) · [Описание LMX: acoustic_liquid_dsp.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2173) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Описание LMX: acoustic_liquid_dsp.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2173)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_809342120ac699ce).

  <a id="reading-method-capi_809342120ac699ce"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L18565)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L18565):**

  ```lm2
  audio.dsp\liquid_dsp\poly_fit(input__x input__y input__n input__p input__k)
  ```

  **Реализация C:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-46)

  Источник: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8011) · [LMX adapter: audio.lm2:18552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18552) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd5b1d45060f4a21).

  <a id="reading-method-capi_fd5b1d45060f4a21"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L18547)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L18547):**

  ```lm2
  audio.dsp\liquid_dsp\poly_fit_lagrange(input__x input__y input__n input__p)
  ```

  **Реализация C:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8023) · [LMX adapter: audio.lm2:18536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18536) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18536)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_036f868b93a35203).

  <a id="reading-method-capi_036f868b93a35203"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L18639)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L18639):**

  ```lm2
  audio.dsp\liquid_dsp\poly_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **Реализация C:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-104)

  Источник: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8044) · [LMX adapter: audio.lm2:18629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18629) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18629)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1650ad6935fb1bf0).

  <a id="reading-method-capi_1650ad6935fb1bf0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L18688)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L18688):**

  ```lm2
  audio.dsp\liquid_dsp\poly_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **Реализация C:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-227)

  Источник: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8139) · [LMX adapter: audio.lm2:18672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18672) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18672)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac1fed1f493bb0fc).

  <a id="reading-method-capi_ac1fed1f493bb0fc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_val`](../../docs/core_catalog/bindings/audio.lm2#L18593)

  Оценить полином _p по значению _x

  **Форма вызова [`poly_val`](../../docs/core_catalog/bindings/audio.lm2#L18593):**

  ```lm2
  audio.dsp\liquid_dsp\poly_val(input__p input__k input__x)
  ```

  <a id="worked-capi_43017aeaa47925be"></a>
  **Пример на LMX · `poly_val`**

  Измерим отклонение результата `poly_val` от опорного значения `reference`.

  ```lm2
  double:
      observed := audio.dsp\liquid_dsp\poly_val(_p _k _x)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-34)

  Источник: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8003) · [LMX adapter: audio.lm2:18583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18583) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18583)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_43017aeaa47925be).

  <a id="reading-method-capi_43017aeaa47925be"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L18430)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L18430):**

  ```lm2
  audio.dsp\liquid_dsp\poly_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **Реализация C:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-129)

  Источник: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8052) · [LMX adapter: audio.lm2:18418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18418) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [LMX adapter: audio.lm2:18418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff0ae96918722192).

  <a id="reading-method-capi_ff0ae96918722192"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L20331)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L20331):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_findroots(input__poly input__n input__roots)
  ```

  **Реализация C:** [polyc.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolyc.c&lang=ru#line-51)

  Источник: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8114) · [LMX adapter: audio.lm2:20321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20321) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20321)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f239ea60204cfff).

  <a id="reading-method-capi_0f239ea60204cfff"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9dc111f7a461d871)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `polyc_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8131) · [Описание LMX: acoustic_liquid_dsp.lmx:2187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2187) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Описание LMX: acoustic_liquid_dsp.lmx:2187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2187)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9dc111f7a461d871).

  <a id="reading-method-capi_9dc111f7a461d871"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L20241)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L20241):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_fit(input__x input__y input__n input__p input__k)
  ```

  **Реализация C:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-46)

  Источник: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8011) · [LMX adapter: audio.lm2:20228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20228) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d885bda9c32de807).

  <a id="reading-method-capi_d885bda9c32de807"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20273)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20273):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_fit_lagrange(input__x input__y input__n input__p)
  ```

  **Реализация C:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8023) · [LMX adapter: audio.lm2:20262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20262) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20262)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37030a40ee66ec68).

  <a id="reading-method-capi_37030a40ee66ec68"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20361)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20361):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **Реализация C:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-104)

  Источник: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8044) · [LMX adapter: audio.lm2:20351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20351) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20351)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ae61c8b1fd9b617).

  <a id="reading-method-capi_0ae61c8b1fd9b617"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L20410)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L20410):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **Реализация C:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-227)

  Источник: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8139) · [LMX adapter: audio.lm2:20394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20394) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59e6d02b775be6b9).

  <a id="reading-method-capi_59e6d02b775be6b9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L20301)

  Оценить полином _p по значению _x

  **Форма вызова [`polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L20301):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_val(input__p input__k input__x)
  ```

  **Реализация C:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-34)

  Источник: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8003) · [LMX adapter: audio.lm2:20291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20291) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20291)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_10cd2ea244a3f13d).

  <a id="reading-method-capi_10cd2ea244a3f13d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20138)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20138):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **Реализация C:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-129)

  Источник: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8052) · [LMX adapter: audio.lm2:20126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20126) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [LMX adapter: audio.lm2:20126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20126)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3b9eee1387ed3a3).

  <a id="reading-method-capi_d3b9eee1387ed3a3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21320)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21320):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_findroots(input__poly input__n input__roots)
  ```

  **Реализация C:** [polycf.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolycf.c&lang=ru#line-51)

  Источник: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8114) · [LMX adapter: audio.lm2:21310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21310) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:21310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21310)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ccf30ed172ca587).

  <a id="reading-method-capi_2ccf30ed172ca587"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_117a5fcd194c62d6)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `polycf_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8131) · [Описание LMX: acoustic_liquid_dsp.lmx:2201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2201) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Описание LMX: acoustic_liquid_dsp.lmx:2201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2201)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_117a5fcd194c62d6).

  <a id="reading-method-capi_117a5fcd194c62d6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L20892)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L20892):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_fit(input__x input__y input__n input__p input__k)
  ```

  **Реализация C:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-46)

  Источник: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8011) · [LMX adapter: audio.lm2:20879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20879) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:20879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20879)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d9223843401eeb1).

  <a id="reading-method-capi_8d9223843401eeb1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20951)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20951):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_fit_lagrange(input__x input__y input__n input__p)
  ```

  **Реализация C:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8023) · [LMX adapter: audio.lm2:20940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20940) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:20940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20940)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f1c4cf1e7a0cc04).

  <a id="reading-method-capi_9f1c4cf1e7a0cc04"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21350)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21350):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **Реализация C:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-104)

  Источник: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8044) · [LMX adapter: audio.lm2:21340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21340) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:21340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21340)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9444b83676434cc).

  <a id="reading-method-capi_b9444b83676434cc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21480)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21480):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **Реализация C:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-227)

  Источник: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8139) · [LMX adapter: audio.lm2:21464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21464) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:21464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21464)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cabf675dd9b10c5b).

  <a id="reading-method-capi_cabf675dd9b10c5b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L21237)

  Оценить полином _p по значению _x

  **Форма вызова [`polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L21237):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_val(input__p input__k input__x)
  ```

  **Реализация C:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-34)

  Источник: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8003) · [LMX adapter: audio.lm2:21227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21227) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:21227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21227)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7d2644cf478e213).

  <a id="reading-method-capi_a7d2644cf478e213"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20709)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20709):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **Реализация C:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-129)

  Источник: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8052) · [LMX adapter: audio.lm2:20697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20697) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [LMX adapter: audio.lm2:20697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20697)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1837eb1b7c4a8a16).

  <a id="reading-method-capi_1837eb1b7c4a8a16"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L19768)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L19768):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_findroots(input__poly input__n input__roots)
  ```

  **Реализация C:** [polyf.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolyf.c&lang=ru#line-51)

  Источник: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8114) · [LMX adapter: audio.lm2:19758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19758) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:19758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d4e935a3d8c9142).

  <a id="reading-method-capi_7d4e935a3d8c9142"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fa607c128c66e8e)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `polyf_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8131) · [Описание LMX: acoustic_liquid_dsp.lmx:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2215) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Описание LMX: acoustic_liquid_dsp.lmx:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2215)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fa607c128c66e8e).

  <a id="reading-method-capi_1fa607c128c66e8e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L19226)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L19226):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_fit(input__x input__y input__n input__p input__k)
  ```

  **Реализация C:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-46)

  Источник: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8011) · [LMX adapter: audio.lm2:19213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19213) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:19213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19213)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e8e11cb4effe24f2).

  <a id="reading-method-capi_e8e11cb4effe24f2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19185)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19185):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_fit_lagrange(input__x input__y input__n input__p)
  ```

  **Реализация C:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8023) · [LMX adapter: audio.lm2:19174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19174) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:19174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19174)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_923019241c376bac).

  <a id="reading-method-capi_923019241c376bac"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19591)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19591):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **Реализация C:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-104)

  Источник: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8044) · [LMX adapter: audio.lm2:19581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19581) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:19581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19581)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd502b9c925a006c).

  <a id="reading-method-capi_fd502b9c925a006c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L19753)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L19753):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **Реализация C:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-227)

  Источник: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8139) · [LMX adapter: audio.lm2:19737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19737) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:19737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19737)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d4d77a5214ed0fc).

  <a id="reading-method-capi_7d4d77a5214ed0fc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L19443)

  Оценить полином _p по значению _x

  **Форма вызова [`polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L19443):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_val(input__p input__k input__x)
  ```

  **Реализация C:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-34)

  Источник: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8003) · [LMX adapter: audio.lm2:19433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19433) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:19433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9dcec2ee6af086c).

  <a id="reading-method-capi_e9dcec2ee6af086c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19001)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19001):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **Реализация C:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-129)

  Источник: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8052) · [LMX adapter: audio.lm2:18989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18989) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [LMX adapter: audio.lm2:18989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18989)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff5ec97ec5ee673a).

  <a id="reading-method-capi_ff5ec97ec5ee673a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Числа строк и столбцов; в операциях доступа `_m`, `_n` задают индексы строки и столбца. |
| `_v` | Значение записываемого элемента разреженной матрицы. |
| `_x`, `_y`, `_z`, `_A` | Матрицы или векторы выбранной операции: `_z` — результат бинарных матричных операций, `_y` — выход произведения с вектором. |

- [`audio.dsp\smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L29216)

  Обнулить все элементы и сохранить выделенную memory

  **Форма вызова [`smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L29216):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_clear(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-257)

  Источник: [liquid.h:8628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8628) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7c5a778653cc24c).

  <a id="reading-method-capi_e7c5a778653cc24c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L30758)

  Создайте \(M \times N\) разреженную матрицу, инициализированную нулями.

  **Форма вызова [`smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L30758):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_create(input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8597) · [LMX adapter: audio.lm2:30751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30751) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:30751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30751)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0182e72f5048510c).

  <a id="reading-method-capi_0182e72f5048510c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L22002)

  Создайте \(M \times N\) разреженную матрицу, инициализированную в array.

  **Форма вызова [`smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L22002):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_create_array(input__x input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-115)

  Источник: [liquid.h:8603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8603) · [LMX adapter: audio.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21993) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21993)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b3c588ae3cb6d786).

  <a id="reading-method-capi_b3c588ae3cb6d786"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L23107)

  Удалить элемент по index, освободив memory

  **Форма вызова [`smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L23107):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_delete(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-364)

  Источник: [liquid.h:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8652) · [LMX adapter: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23098) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23098)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7daf54773f282a7).

  <a id="reading-method-capi_a7daf54773f282a7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29222)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29222):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_destroy(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-137)

  Источник: [liquid.h:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8611) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab26e166cb604331).

  <a id="reading-method-capi_ab26e166cb604331"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L29229)

  Инициализировать единичную матрицу; установите для всех диагональных элементов значение 1, для всех остальных — 0. Это делается как с квадратными, так и с неквадратными матрицами.

  **Форма вызова [`smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L29229):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_eye(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-463)

  Источник: [liquid.h:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8679) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b12f6bc836f4773).

  <a id="reading-method-capi_4b12f6bc836f4773"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L23128)

  Получить значение из матрицы в указанной строке и столбце

  **Форма вызова [`smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L23128):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_get(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-444)

  Источник: [liquid.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8671) · [LMX adapter: audio.lm2:23119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23119) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:23119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23119)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82124228f6ad1c45).

  <a id="reading-method-capi_82124228f6ad1c45"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L23144)

  Вставьте элемент по index, выделив memory по мере необходимости.

  **Форма вызова [`smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L23144):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_insert(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-311)

  Источник: [liquid.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8642) · [LMX adapter: audio.lm2:23133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23133) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:23133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_510fd53c524602a4).

  <a id="reading-method-capi_510fd53c524602a4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L23115)

  Определите, установлено ли значение (выделенная memory)

  **Форма вызова [`smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L23115):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_isset(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-292)

  Источник: [liquid.h:8634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8634) · [LMX adapter: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23098) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23098)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ba5a95e1b2e6b514).

  <a id="reading-method-capi_ba5a95e1b2e6b514"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L29259)

  Умножьте две разреженные матрицы, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Форма вызова [`smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L29259):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_mul(input__x input__y input__z)
  ```

  **Реализация C:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-477)

  Источник: [liquid.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8683) · [LMX adapter: audio.lm2:29251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29251) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:29251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29251)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e319bc16af95a957).

  <a id="reading-method-capi_e319bc16af95a957"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L23065)

  матричные перекрестные method

  **Форма вызова [`smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L23065):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_mulf(input__A input__x input__mx input__nx input__y input__my input__ny)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножить разреженную двоичную матрицу на матрицу с плавающей запятой _q : разреженная матрица, [размер: A->M x A->N]

  матричные перекрестные method

  умножить разреженную двоичную матрицу на матрицу с плавающей запятой _q : разреженная матрица [размер: A->M x A->N]

  </details>

  **Реализация C:** [smatrixb.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=ru#line-59)

  Источник: [smatrixb.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=ru#line-51) · [liquid.h:8703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8703) · [LMX adapter: audio.lm2:23049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23049)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e83531e0e63cdff3).

  <a id="reading-method-capi_e83531e0e63cdff3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L29235)

  Распечатать разреженную матрицу в компактной форме на стандартный вывод

  **Форма вызова [`smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L29235):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_print(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-164)

  Источник: [liquid.h:8614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8614) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb6bcc2ab788476a).

  <a id="reading-method-capi_bb6bcc2ab788476a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L29247)

  Обнулить все элементы и очистить memory

  **Форма вызова [`smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L29247):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_reset(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-279)

  Источник: [liquid.h:8631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8631) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e426dfb98f9d626d).

  <a id="reading-method-capi_e426dfb98f9d626d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L23153)

  Установите значение в матрице в указанной строке и столбце, при необходимости выделив memory.

  **Форма вызова [`smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L23153):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_set(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-414)

  Источник: [liquid.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8660) · [LMX adapter: audio.lm2:23133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23133) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:23133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_80f1fb90bff5e4e6).

  <a id="reading-method-capi_80f1fb90bff5e4e6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L23093)

  Получить размер разреженной матрицы (количество строк и столбцов)

  **Форма вызова [`smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L23093):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_size(input__q input__m input__n)
  ```

  <a id="worked-capi_a2a8b7d1bfef5641"></a>
  **Пример на LMX · `smatrixb_size`**

  Выясним, квадратная ли разреженная матрица. Передадим два адреса для количества строк и столбцов.

  ```lm2
  uint:
      rows := 0, columns := 0
  int:
      status := audio.dsp\liquid_dsp\smatrixb_size(matrix @rows @columns)
      square := status = 0 && rows = columns
  ```

  Размеры попадают в `rows` и `columns`. Если запрос успешен и числа равны, `square` равно 1.

  **Реализация C:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-247)

  Источник: [liquid.h:8620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8620) · [LMX adapter: audio.lm2:23084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23084) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:23084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23084)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2a8b7d1bfef5641).

  <a id="reading-method-capi_a2a8b7d1bfef5641"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L23079)

  Умножьте разреженную матрицу на вектор

  **Форма вызова [`smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L23079):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_vmul(input__q input__x input__y)
  ```

  **Реализация C:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-551)

  Источник: [liquid.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8691) · [LMX adapter: audio.lm2:23070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23070) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [LMX adapter: audio.lm2:23070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23070)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ca61a76027ce187a).

  <a id="reading-method-capi_ca61a76027ce187a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L23044)

  умножить разреженную двоичную матрицу на вектор с плавающей запятой

  **Форма вызова [`smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L23044):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_vmulf(input__q input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножить разреженную двоичную матрицу на вектор с плавающей запятой

  </details>

  **Реализация C:** [smatrixb.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=ru#line-96)

  Источник: [smatrixb.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=ru#line-92) · [liquid.h:8719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8719) · [LMX adapter: audio.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23035)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_753999ae9ac5ecaf).

  <a id="reading-method-capi_753999ae9ac5ecaf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29270)

  Обнулить все элементы и сохранить выделенную memory

  **Форма вызова [`smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29270):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_clear(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-257)

  Источник: [liquid.h:8628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8628) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dcb1cc4f78a4782c).

  <a id="reading-method-capi_dcb1cc4f78a4782c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L30769)

  Создайте \(M \times N\) разреженную матрицу, инициализированную нулями.

  **Форма вызова [`smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L30769):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_create(input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8597) · [LMX adapter: audio.lm2:30762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30762) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:30762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30762)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0761970ee4e2413).

  <a id="reading-method-capi_f0761970ee4e2413"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L19821)

  Создайте \(M \times N\) разреженную матрицу, инициализированную в array.

  **Форма вызова [`smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L19821):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_create_array(input__x input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-115)

  Источник: [liquid.h:8603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8603) · [LMX adapter: audio.lm2:19812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19812) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:19812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19812)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e16a7d29b2a01ee4).

  <a id="reading-method-capi_e16a7d29b2a01ee4"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L23208)

  Удалить элемент по index, освободив memory

  **Форма вызова [`smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L23208):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_delete(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-364)

  Источник: [liquid.h:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8652) · [LMX adapter: audio.lm2:23199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23199) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:23199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23199)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c5ecd1e6d156e0b).

  <a id="reading-method-capi_6c5ecd1e6d156e0b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29276)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29276):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_destroy(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-137)

  Источник: [liquid.h:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8611) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86ad3355cc3c36e6).

  <a id="reading-method-capi_86ad3355cc3c36e6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L29283)

  Инициализировать единичную матрицу; установите для всех диагональных элементов значение 1, для всех остальных — 0. Это делается как с квадратными, так и с неквадратными матрицами.

  **Форма вызова [`smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L29283):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_eye(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-463)

  Источник: [liquid.h:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8679) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_644190645869b92f).

  <a id="reading-method-capi_644190645869b92f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L23195)

  Получить значение из матрицы в указанной строке и столбце

  **Форма вызова [`smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L23195):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_get(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-444)

  Источник: [liquid.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8671) · [LMX adapter: audio.lm2:23186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23186) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:23186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23186)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a4ef8b11d5030aca).

  <a id="reading-method-capi_a4ef8b11d5030aca"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L23232)

  Вставьте элемент по index, выделив memory по мере необходимости.

  **Форма вызова [`smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L23232):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_insert(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-311)

  Источник: [liquid.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8642) · [LMX adapter: audio.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23221) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23221)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cff0817c1690102e).

  <a id="reading-method-capi_cff0817c1690102e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L23216)

  Определите, установлено ли значение (выделенная memory)

  **Форма вызова [`smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L23216):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_isset(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-292)

  Источник: [liquid.h:8634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8634) · [LMX adapter: audio.lm2:23199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23199) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:23199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23199)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da91c52dcc479ff2).

  <a id="reading-method-capi_da91c52dcc479ff2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L29313)

  Умножьте две разреженные матрицы, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Форма вызова [`smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L29313):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_mul(input__x input__y input__z)
  ```

  **Реализация C:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-477)

  Источник: [liquid.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8683) · [LMX adapter: audio.lm2:29305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29305) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:29305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29305)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5beb434ac33243f9).

  <a id="reading-method-capi_5beb434ac33243f9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L29289)

  Распечатать разреженную матрицу в компактной форме на стандартный вывод

  **Форма вызова [`smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L29289):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_print(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-164)

  Источник: [liquid.h:8614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8614) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6eb3f640b5efda54).

  <a id="reading-method-capi_6eb3f640b5efda54"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29301)

  Обнулить все элементы и очистить memory

  **Форма вызова [`smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29301):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_reset(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-279)

  Источник: [liquid.h:8631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8631) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29264)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb0a4772bd381253).

  <a id="reading-method-capi_eb0a4772bd381253"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L23241)

  Установите значение в матрице в указанной строке и столбце, при необходимости выделив memory.

  **Форма вызова [`smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L23241):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_set(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-414)

  Источник: [liquid.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8660) · [LMX adapter: audio.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23221) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23221)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3251d28d68f9f2a6).

  <a id="reading-method-capi_3251d28d68f9f2a6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L23181)

  Получить размер разреженной матрицы (количество строк и столбцов)

  **Форма вызова [`smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L23181):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_size(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-247)

  Источник: [liquid.h:8620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8620) · [LMX adapter: audio.lm2:23172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23172) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:23172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23172)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59834059c01a684d).

  <a id="reading-method-capi_59834059c01a684d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L23167)

  Умножьте разреженную матрицу на вектор

  **Форма вызова [`smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L23167):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_vmul(input__q input__x input__y)
  ```

  **Реализация C:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-551)

  Источник: [liquid.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8691) · [LMX adapter: audio.lm2:23158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23158) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [LMX adapter: audio.lm2:23158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23158)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e5f89fc45fc3e7f).

  <a id="reading-method-capi_4e5f89fc45fc3e7f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L29324)

  Обнулить все элементы и сохранить выделенную memory

  **Форма вызова [`smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L29324):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_clear(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-257)

  Источник: [liquid.h:8628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8628) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e69ba1d94ab516d7).

  <a id="reading-method-capi_e69ba1d94ab516d7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L30780)

  Создайте \(M \times N\) разреженную матрицу, инициализированную нулями.

  **Форма вызова [`smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L30780):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_create(input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8597) · [LMX adapter: audio.lm2:30773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30773) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:30773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30773)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd0cd7c49521cf0e).

  <a id="reading-method-capi_fd0cd7c49521cf0e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L21777)

  Создайте \(M \times N\) разреженную матрицу, инициализированную в array.

  **Форма вызова [`smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L21777):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_create_array(input__x input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-115)

  Источник: [liquid.h:8603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8603) · [LMX adapter: audio.lm2:21768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21768) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:21768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21768)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3ca74b94f7684e58).

  <a id="reading-method-capi_3ca74b94f7684e58"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L23283)

  Удалить элемент по index, освободив memory

  **Форма вызова [`smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L23283):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_delete(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-364)

  Источник: [liquid.h:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8652) · [LMX adapter: audio.lm2:23274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23274) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:23274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23274)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b3d96e2feae023c).

  <a id="reading-method-capi_6b3d96e2feae023c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29330)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29330):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_destroy(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-137)

  Источник: [liquid.h:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8611) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d67baeb7ff6b684).

  <a id="reading-method-capi_7d67baeb7ff6b684"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L29337)

  Инициализировать единичную матрицу; установите для всех диагональных элементов значение 1, для всех остальных — 0. Это делается как с квадратными, так и с неквадратными матрицами.

  **Форма вызова [`smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L29337):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_eye(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-463)

  Источник: [liquid.h:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8679) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4082ed9d59270220).

  <a id="reading-method-capi_4082ed9d59270220"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L23304)

  Получить значение из матрицы в указанной строке и столбце

  **Форма вызова [`smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L23304):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_get(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-444)

  Источник: [liquid.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8671) · [LMX adapter: audio.lm2:23295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23295) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:23295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23295)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99ceefbb75ec262c).

  <a id="reading-method-capi_99ceefbb75ec262c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L23320)

  Вставьте элемент по index, выделив memory по мере необходимости.

  **Форма вызова [`smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L23320):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_insert(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-311)

  Источник: [liquid.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8642) · [LMX adapter: audio.lm2:23309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23309) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:23309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23309)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30f725042406ed90).

  <a id="reading-method-capi_30f725042406ed90"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L23291)

  Определите, установлено ли значение (выделенная memory)

  **Форма вызова [`smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L23291):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_isset(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-292)

  Источник: [liquid.h:8634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8634) · [LMX adapter: audio.lm2:23274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23274) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:23274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23274)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12334db9bca0662f).

  <a id="reading-method-capi_12334db9bca0662f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L29367)

  Умножьте две разреженные матрицы, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Форма вызова [`smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L29367):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_mul(input__x input__y input__z)
  ```

  **Реализация C:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-477)

  Источник: [liquid.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8683) · [LMX adapter: audio.lm2:29359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29359) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:29359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29359)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e742b0a9a313458).

  <a id="reading-method-capi_3e742b0a9a313458"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L29343)

  Распечатать разреженную матрицу в компактной форме на стандартный вывод

  **Форма вызова [`smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L29343):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_print(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-164)

  Источник: [liquid.h:8614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8614) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad96efa4344e1347).

  <a id="reading-method-capi_ad96efa4344e1347"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L29355)

  Обнулить все элементы и очистить memory

  **Форма вызова [`smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L29355):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_reset(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-279)

  Источник: [liquid.h:8631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8631) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-29318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d152273abea0dc6).

  <a id="reading-method-capi_2d152273abea0dc6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L23329)

  Установите значение в матрице в указанной строке и столбце, при необходимости выделив memory.

  **Форма вызова [`smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L23329):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_set(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-414)

  Источник: [liquid.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8660) · [LMX adapter: audio.lm2:23309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23309) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:23309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23309)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54814f358358cd53).

  <a id="reading-method-capi_54814f358358cd53"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L23269)

  Получить размер разреженной матрицы (количество строк и столбцов)

  **Форма вызова [`smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L23269):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_size(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-247)

  Источник: [liquid.h:8620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8620) · [LMX adapter: audio.lm2:23260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23260) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:23260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23260)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9a939ce779f6445).

  <a id="reading-method-capi_a9a939ce779f6445"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L23255)

  Умножьте разреженную матрицу на вектор

  **Форма вызова [`smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L23255):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_vmul(input__q input__x input__y)
  ```

  **Реализация C:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-551)

  Источник: [liquid.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8691) · [LMX adapter: audio.lm2:23246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23246) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [LMX adapter: audio.lm2:23246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23246)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_536fbb851b9804ae).

  <a id="reading-method-capi_536fbb851b9804ae"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
