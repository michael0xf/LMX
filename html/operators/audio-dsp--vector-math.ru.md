# Векторные и матричные вычисления

Векторные и матричные вычисления — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Скалярное произведение сводит пару векторов к одному значению; векторная арифметика сохраняет набор элементов; матричное умножение суммирует произведения по общей размерности. Размеры и вещественный или комплексный тип задаются выбранным семейством.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4768) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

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
    @float: x
    @float: y
    @float: z
    uint: rows
    uint: inner
    uint: columns
    return: int
    run:
        return: audio\dsp\liquid_dsp\matrixf_mul(_x := x, _rx := rows, _cx := inner, _y := y, _ry := inner, _cy := columns, _z := z, _rz := rows, _cz := columns)
```

Например, произведение матрицы 2 × 3 на матрицу 3 × 4 имеет размер 2 × 4. Общая размерность `inner` равна 3. В `z` нужно место для восьми чисел. Сам метод возвращает код состояния.

[`audio\dsp\liquid_dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21498) · [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87521c170ed40a54).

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

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6345)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6345):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_copy(input__q)
  ```

  <a id="worked-capi_16df1114383b8a79"></a>
  **Пример на LMX · `dotprod_cccf_copy`**

  Соберём входные данные для `dotprod_cccf_copy` в одном описании метода.

  ```lm2
  ReadDotprodCccfCopy:
      audio\dsp\liquid_dsp\dotprod_cccf: _q
      return: audio\dsp\liquid_dsp\dotprod_cccf
      run:
          return: audio\dsp\liquid_dsp\dotprod_cccf_copy(_q)
  ```

  При вызове `run` получим значение типа `dotprod_cccf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-216)

  Источник: [liquid.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1378) · [Адаптер LMX: audio.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6339) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6339)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_16df1114383b8a79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6339)

- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22529)

  Создать object векторного скалярного произведения

  **Форма вызова [`dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22529):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_create(input__v input__n)
  ```

  **Реализация C:** [dotprod.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-178)

  Источник: [liquid.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1345) · [Адаптер LMX: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22521) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22521)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1840aa0da0d828df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22521)

- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L22536)

  Создайте векторный object скалярного произведения с коэффициентами, обращенными во времени

  **Форма вызова [`dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L22536):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_create_rev(input__v input__n)
  ```

  **Реализация C:** [dotprod.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-185)

  Источник: [liquid.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1351) · [Адаптер LMX: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22521) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22521)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b5e517f46d0f72e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_create_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22521)

- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6355)

  Уничтожить object dotprod, освободив всю внутреннюю memory.

  **Форма вызова [`dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6355):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_destroy(input__q)
  ```

  **Реализация C:** [dotprod.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-253)

  Источник: [liquid.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1381) · [Адаптер LMX: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6349) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6349)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b6e015e7c706ab4b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6349)

- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12205)

  Выполнить скалярное произведение во входном array

  **Форма вызова [`dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12205):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [dotprod.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-313)

  Источник: [liquid.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1396) · [Адаптер LMX: audio.lm2:12195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12195) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:12195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12195)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8361ba040c1555a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:12195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12195)

- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6361)

  Распечатать внутренние данные object dotprod на стандартный вывод

  **Форма вызова [`dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6361):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_print(input__q)
  ```

  **Реализация C:** [dotprod.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-269)

  Источник: [liquid.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1384) · [Адаптер LMX: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6349) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6349)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb5999d1b628cdac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6349)

- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12221)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается.

  **Форма вызова [`dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12221):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_recreate(input__q input__v input__n)
  ```

  **Реализация C:** [dotprod.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-195)

  Источник: [liquid.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1357) · [Адаптер LMX: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12210) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9eb97515cfbed8f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12210)

- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12231)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается. Коэффициенты фильтра сохраняются в обратном порядке.

  **Форма вызова [`dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12231):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_recreate_rev(input__q input__v input__n)
  ```

  **Реализация C:** [dotprod.proto.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-207)

  Источник: [liquid.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1367) · [Адаптер LMX: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12210) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12210)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33073f3205bfebe1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_recreate_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12210)

- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L22391)

  Запустите скалярное произведение без создания object. Это менее эффективно, чем создание object, поскольку это неоптимизированная переносимая реализация, которая не использует преимущества расширений процессора. Он предназначен для обеспечения основы для сравнения производительности и удобного способа вызова операции скалярного произведения, когда быстрая операция не требуется.

  **Форма вызова [`dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L22391):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_run(input__v input__x input__n input__y)
  ```

  **Реализация C:** [dotprod.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-67)

  Источник: [liquid.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1318) · [Адаптер LMX: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22377) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_979b227a12150fa8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22377)

- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L22401)

  Это обеспечивает ту же неоптимизированную операцию, что и описанный выше method run(), но с развертыванием цикла в 4. Это немного быстрее, чем «run()», без развертывания цикла.

  **Форма вызова [`dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L22401):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_run4(input__v input__x input__n input__y)
  ```

  **Реализация C:** [dotprod.proto.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-89)

  Источник: [liquid.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1333) · [Адаптер LMX: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22377) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22377)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40a580315d5c6e74).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_run4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22377)

- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12190)

  Выберите method выполнения во время выполнения. Это устанавливается автоматически во время создания object; однако перенос этого method в общедоступный позволяет пользователю отменить автоматический выбор и упрощает внутреннее тестирование.

  **Форма вызова [`dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12190):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_runtime_select(input__q input__select)
  ```

  **Реализация C:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-276)

  Источник: [liquid.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1387) · [Адаптер LMX: audio.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12181) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12181)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b616cdacc792dcba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1409 (liquid_dsp: dotprod_cccf_runtime_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1409) · [Адаптер LMX: audio.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12181)

- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6382)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6382):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_copy(input__q)
  ```

  **Реализация C:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-216)

  Источник: [liquid.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1378) · [Адаптер LMX: audio.lm2:6376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6376) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:6376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6376)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0032745630d27d54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:6376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6376)

- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20736)

  Создать object векторного скалярного произведения

  **Форма вызова [`dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20736):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_create(input__v input__n)
  ```

  **Реализация C:** [dotprod_crcf.av.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-131)

  Источник: [liquid.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1345) · [Адаптер LMX: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20728) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20728)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef6d869a62afc307).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20728)

- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20743)

  Создайте векторный object скалярного произведения с коэффициентами, обращенными во времени

  **Форма вызова [`dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20743):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_create_rev(input__v input__n)
  ```

  **Реализация C:** [dotprod_crcf.av.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-137)

  Источник: [liquid.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1351) · [Адаптер LMX: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20728) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20728)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0b5ef877b6b0997).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_create_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20728)

- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6392)

  Уничтожить object dotprod, освободив всю внутреннюю memory.

  **Форма вызова [`dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6392):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_crcf.av.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-164)

  Источник: [dotprod_crcf.av.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-163) · [liquid.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1381) · [Адаптер LMX: audio.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6386)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e8e6bc4b05a633b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6386)

- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12286)

  Выполнить скалярное произведение во входном array

  **Форма вызова [`dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12286):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_execute(input__q input__x input__y)
  ```

  **Реализация C:** [dotprod_crcf.av.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-187)

  Источник: [liquid.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1396) · [Адаптер LMX: audio.lm2:12276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12276) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:12276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12276)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8e2fee70fa7e729).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:12276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12276)

- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6398)

  Распечатать внутренние данные object dotprod на стандартный вывод

  **Форма вызова [`dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6398):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать object dotprod

  </details>

  **Реализация C:** [dotprod_crcf.av.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-177)

  Источник: [dotprod_crcf.av.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-176) · [liquid.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1384) · [Адаптер LMX: audio.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6386)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9233f959dd955eaf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6386)

- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12261)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается.

  **Форма вызова [`dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12261):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_recreate(input__q input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_crcf.av.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-144)

  Источник: [dotprod_crcf.av.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-143) · [liquid.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1357) · [Адаптер LMX: audio.lm2:12250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12250)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f8915aa98a9e6c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:12250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12250)

- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12271)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается. Коэффициенты фильтра сохраняются в обратном порядке.

  **Форма вызова [`dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12271):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_recreate_rev(input__q input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_crcf.av.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-154)

  Источник: [dotprod_crcf.av.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-153) · [liquid.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1367) · [Адаптер LMX: audio.lm2:12250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12250)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9d97e342ae911170).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_recreate_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:12250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12250)

- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L20629)

  Запустите скалярное произведение без создания object. Это менее эффективно, чем создание object, поскольку это неоптимизированная переносимая реализация, которая не использует преимущества расширений процессора. Он предназначен для обеспечения основы для сравнения производительности и удобного способа вызова операции скалярного произведения, когда быстрая операция не требуется.

  **Форма вызова [`dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L20629):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_run(input__v input__x input__n input__y)
  ```

  **Реализация C:** [dotprod_crcf.av.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-41)

  Источник: [liquid.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1318) · [Адаптер LMX: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20615) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e960950f551d829).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20615)

- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20639)

  Это обеспечивает ту же неоптимизированную операцию, что и описанный выше method run(), но с развертыванием цикла в 4. Это немного быстрее, чем «run()», без развертывания цикла.

  **Форма вызова [`dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20639):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_run4(input__v input__x input__n input__y)
  ```

  **Реализация C:** [dotprod_crcf.av.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=ru#line-59)

  Источник: [liquid.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1333) · [Адаптер LMX: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20615) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ef32b98218276df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_run4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20615)

- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12245)

  Выберите method выполнения во время выполнения. Это устанавливается автоматически во время создания object; однако перенос этого method в общедоступный позволяет пользователю отменить автоматический выбор и упрощает внутреннее тестирование.

  **Форма вызова [`dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12245):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_runtime_select(input__q input__select)
  ```

  **Реализация C:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-276)

  Источник: [liquid.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1387) · [Адаптер LMX: audio.lm2:12236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12236) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:12236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12236)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eba4b0b00f45d77b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1414 (liquid_dsp: dotprod_crcf_runtime_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1414) · [Адаптер LMX: audio.lm2:12236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12236)

- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6419)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6419):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_copy(input__q)
  ```

  **Реализация C:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-216)

  Источник: [liquid.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1378) · [Адаптер LMX: audio.lm2:6413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6413) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:6413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6413)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9e4e75e441f82f02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:6413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6413)

- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20755)

  Создать object векторного скалярного произведения

  **Форма вызова [`dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20755):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_create(input__v input__n)
  ```

  **Реализация C:** [dotprod_rrrf.av.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-126)

  Источник: [liquid.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1345) · [Адаптер LMX: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20747) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20747)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d295cb8a00e0ea5a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20747)

- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20762)

  Создайте векторный object скалярного произведения с коэффициентами, обращенными во времени

  **Форма вызова [`dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20762):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_create_rev(input__v input__n)
  ```

  **Реализация C:** [dotprod_rrrf.av.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-132)

  Источник: [liquid.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1351) · [Адаптер LMX: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20747) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20747)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e705c36ff6dbbef6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_create_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20747)

- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6429)

  Уничтожить object dotprod, освободив всю внутреннюю memory.

  **Форма вызова [`dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6429):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-159)

  Источник: [dotprod_rrrf.av.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-158) · [liquid.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1381) · [Адаптер LMX: audio.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6423)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9bff66a4df54e604).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6423)

- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12315)

  Выполнить скалярное произведение во входном array

  **Форма вызова [`dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12315):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполнить векторизованное структурированное внутреннее скалярное произведение

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-182)

  Источник: [dotprod_rrrf.av.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-181) · [liquid.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1396) · [Адаптер LMX: audio.lm2:12305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12305)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87056c5558d16768).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:12305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12305)

  <a id="scenario-more_science_three_tap_smoothing"></a>
  **Сглаживание тремя коэффициентами**

  Сгладим отсчёты [2,4,6] взвешенной суммой с коэффициентами [0.25,0.5,0.25]. Объект скалярного произведения хранит коэффициенты для повторного применения.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/acoustic_liquid_dsp.lm2"

  ThreeTapSmoothing:
      return: int
      run:
          [3]float: weights := [0.25, 0.5, 0.25]
          [3]float: samples := [2, 4, 6]
          float: result
          audio\dsp\liquid_dsp\dotprod_rrrf: filter := audio\dsp\dotprod_rrrf_create(@weights[0] 3)
          Standard\assert(filter != 0)
          Standard\assert(audio\dsp\dotprod_rrrf_execute(filter @samples[0] @result) = LiquidDspNative\okay())
          Standard\assert(result = 4)
          Standard\assert(audio\dsp\dotprod_rrrf_destroy(filter) = LiquidDspNative\okay())
          Standard\puts("three-tap smoothed sample = 4")
          return: 0
  ```

  Результат равен 4: 0.25·2+0.5·4+0.25·6. Сумма коэффициентов равна 1, поэтому постоянный сигнал сохранял бы свой уровень.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_three_tap_smoothing.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_three_tap_smoothing.lm3&lang=ru&ref=main#line-1)

- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6435)

  Распечатать внутренние данные object dotprod на стандартный вывод

  **Форма вызова [`dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6435):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать object dotprod

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-172)

  Источник: [dotprod_rrrf.av.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-171) · [liquid.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1384) · [Адаптер LMX: audio.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6423)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f28f782731669b4d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6423)

- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12331)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается.

  **Форма вызова [`dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12331):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_recreate(input__q input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-139)

  Источник: [dotprod_rrrf.av.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-138) · [liquid.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1357) · [Адаптер LMX: audio.lm2:12320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12320)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6859450607f3560e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:12320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12320)

- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12341)

  Воссоздайте object скалярного произведения потенциально другой длины с другими коэффициентами. Если длина object скалярного произведения не изменяется, перераспределение memory не вызывается. Коэффициенты фильтра сохраняются в обратном порядке.

  **Форма вызова [`dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12341):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_recreate_rev(input__q input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  воссоздать структурированный object dotprod

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-149)

  Источник: [dotprod_rrrf.av.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-148) · [liquid.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1367) · [Адаптер LMX: audio.lm2:12320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12320)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5c9352b7995f355).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_recreate_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:12320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12320)

- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L20541)

  Запустите скалярное произведение без создания object. Это менее эффективно, чем создание object, поскольку это неоптимизированная переносимая реализация, которая не использует преимущества расширений процессора. Он предназначен для обеспечения основы для сравнения производительности и удобного способа вызова операции скалярного произведения, когда быстрая операция не требуется.

  **Форма вызова [`dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L20541):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_run(input__v input__x input__n input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  базовое скалярное произведение

  базовое скалярное произведение _h: array коэффициентов [размер: 1 x _n]

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-41)

  Источник: [dotprod_rrrf.av.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-34) · [liquid.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1318) · [Адаптер LMX: audio.lm2:20527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20527)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_17e2ef6d4be10e1c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:20527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20527)

- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20551)

  Это обеспечивает ту же неоптимизированную операцию, что и описанный выше method run(), но с развертыванием цикла в 4. Это немного быстрее, чем «run()», без развертывания цикла.

  **Форма вызова [`dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20551):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_run4(input__v input__x input__n input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  базовое скалярное произведение, цикл развертки _h: array коэффициентов [размер: 1 x _n]

  </details>

  **Реализация C:** [dotprod_rrrf.av.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-59)

  Источник: [dotprod_rrrf.av.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=ru#line-54) · [liquid.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1333) · [Адаптер LMX: audio.lm2:20527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20527)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ff2a63206b27bc4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_run4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:20527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20527)

- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12300)

  Выберите method выполнения во время выполнения. Это устанавливается автоматически во время создания object; однако перенос этого method в общедоступный позволяет пользователю отменить автоматический выбор и упрощает внутреннее тестирование.

  **Форма вызова [`dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12300):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_runtime_select(input__q input__select)
  ```

  **Реализация C:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=ru#line-276)

  Источник: [liquid.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1387) · [Адаптер LMX: audio.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12291) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12291)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_78d09da735df6c4f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1404 (liquid_dsp: dotprod_rrrf_runtime_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1404) · [Адаптер LMX: audio.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12291)

- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L33659)

  вычислить двоичное скалярное произведение двух целых чисел

  **Форма вызова [`liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L33659):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod(input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  подсчитать двоичное скалярное произведение двух целых чисел

  </details>

  **Реализация C:** [byte_utilities.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-102)

  Источник: [byte_utilities.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-101) · [liquid.h:10894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10894) · [Адаптер LMX: audio.lm2:33651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33651)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_09a6e609b2a7237b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10895 (liquid_dsp: liquid_bdotprod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10895) · [Адаптер LMX: audio.lm2:33651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33651)

- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33698)

  вычислить двоичные скалярные произведения на битовых словах 16

  **Форма вызова [`liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33698):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint16(input__x input__y)
  ```

  **Реализация C:** [byte_utilities.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-115)

  Источник: [byte_utilities.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-114) · [liquid.h:10901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10901) · [Адаптер LMX: audio.lm2:33690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33690)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_18630e5c9d395cf2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10902 (liquid_dsp: liquid_bdotprod_uint16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10902) · [Адаптер LMX: audio.lm2:33690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33690)

- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33727)

  вычислить двоичные скалярные произведения на битовых словах 32

  **Форма вызова [`liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33727):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint32(input__x input__y)
  ```

  **Реализация C:** [byte_utilities.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-121)

  Источник: [byte_utilities.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-120) · [liquid.h:10904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10904) · [Адаптер LMX: audio.lm2:33719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33719)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e52df5fd3a811ba8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10905 (liquid_dsp: liquid_bdotprod_uint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10905) · [Адаптер LMX: audio.lm2:33719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33719)

- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L33756)

  вычислить двоичные скалярные произведения на битовых словах 8

  **Форма вызова [`liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L33756):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint8(input__x input__y)
  ```

  **Реализация C:** [byte_utilities.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-109)

  Источник: [byte_utilities.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=ru#line-108) · [liquid.h:10898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10898) · [Адаптер LMX: audio.lm2:33748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33748)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_865ac4845101a6c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10899 (liquid_dsp: liquid_bdotprod_uint8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10899) · [Адаптер LMX: audio.lm2:33748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33748)

- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L22547)

  **Форма вызова [`liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L22547):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sumsqcf(input__v input__n)
  ```

  **Реализация C — варианты исходников:** [sumsq.avx.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx.c&lang=ru#line-150) · [sumsq.avx512f.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx512f.c&lang=ru#line-137) · [sumsq.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.c&lang=ru#line-65) · [sumsq.sse.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.sse.c&lang=ru#line-165)

  Источник: [liquid.h:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1426) · [Адаптер LMX: audio.lm2:22540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22540)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87b9825e8babf609).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1426 (liquid_dsp: liquid_sumsqcf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1426) · [Адаптер LMX: audio.lm2:22540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22540)

- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L20774)

  method суммы квадратов

  **Форма вызова [`liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L20774):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sumsqf(input__v input__n)
  ```

  **Реализация C — варианты исходников:** [sumsq.avx.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx.c&lang=ru#line-137) · [sumsq.avx512f.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx512f.c&lang=ru#line-124) · [sumsq.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.c&lang=ru#line-36) · [sumsq.sse.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.sse.c&lang=ru#line-152)

  Источник: [liquid.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1419) · [Адаптер LMX: audio.lm2:20766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20766) · [liquid.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1423) · [Адаптер LMX: audio.lm2:20766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20766)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a66b900dca35d11c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1423 (liquid_dsp: liquid_sumsqf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1423) · [Адаптер LMX: audio.lm2:20766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20766)

<a id="family-dsp-vector"></a>
### Векторные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_n` | Входной вектор и второй вектор/выход выбранной операции; `_n` задаёт число компонентов. |
| `_z` | Выходной вектор для бинарных операций, имеющих отдельное назначение. |
| `_c`, `_a`, `_b` | Скалярный множитель, добавка или ограничивающие значения. |
| `_theta` | Угол поворота комплексных отсчётов в радианах. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L5995)

  сравнить два значения (например, qsort), float single precision

  **Форма вызова [`liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L5995):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_compare_float(input__a input__b)
  ```

  <a id="worked-capi_9121422902cac25e"></a>
  **Пример на LMX · `liquid_compare_float`**

  Сверим ответ `liquid_compare_float` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\liquid_compare_float(_a _b)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [utility.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-70)

  Источник: [utility.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-69) · [liquid.h:11005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11005) · [Адаптер LMX: audio.lm2:5987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9121422902cac25e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11006 (liquid_dsp: liquid_compare_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11006) · [Адаптер LMX: audio.lm2:5987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5987)

- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L22760)

  Вычислите абсолютное значение каждого элемента: y[i] = |x[i]|

  **Форма вызова [`liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L22760):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_abs(input__x input__n input__y)
  ```

  **Реализация C:** [vector_trig.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-111)

  Источник: [liquid.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11069) · [Адаптер LMX: audio.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22751) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22751)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd5653cc988c683b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22751)

- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22432)

  Добавляем каждый элемент поточечно: z[i] = x[i] + y[i]

  **Форма вызова [`liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22432):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_add(input__x input__y input__n input__z)
  ```

  **Реализация C:** [vector_add.proto.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=ru#line-36)

  Источник: [liquid.h:11035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11035) · [Адаптер LMX: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22421) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8b6341e8910f27c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22421)

- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L22723)

  Добавьте скаляр к каждому элементу: y[i] = x[i] + c

  **Форма вызова [`liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L22723):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_addscalar(input__x input__n input__c input__y)
  ```

  **Реализация C:** [vector_add.proto.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=ru#line-63)

  Источник: [liquid.h:11041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11041) · [Адаптер LMX: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22712) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_781d34dbc0d3cb06).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_addscalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22712)

- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L22747)

  Вычислите угол каждого элемента: theta[i] = arg{ x[i] }

  **Форма вызова [`liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L22747):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_carg(input__x input__n input__theta)
  ```

  **Реализация C:** [vector_trig.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-74)

  Источник: [liquid.h:11064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11064) · [Адаптер LMX: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22737) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22737)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94d4002bc95c88d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_carg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22737)

- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L21167)

  Вычислите комплексное вращение фаз: x[i] = exp{j theta[i]}

  **Форма вызова [`liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L21167):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_cexpj(input__theta input__n input__x)
  ```

  **Реализация C:** [vector_trig.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-37)

  Источник: [liquid.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11059) · [Адаптер LMX: audio.lm2:21158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21158) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:21158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21158)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_49ac8f4b1ab95aaf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_cexpj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:21158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21158)

- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0bb096e16acb95b)

  Инициализировать вектор скаляром: x[i] = c (скаляр)

  **Форма вызова `liquid_vectorcf_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11030) · [Описание LMX: acoustic_liquid_dsp.lmx:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1785) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Описание LMX: acoustic_liquid_dsp.lmx:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1785)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0bb096e16acb95b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Описание LMX: acoustic_liquid_dsp.lmx:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1785)

- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22441)

  Умножьте каждый элемент поточечно: z[i] = x[i] * y[i]

  **Форма вызова [`liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22441):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_mul(input__x input__y input__n input__z)
  ```

  **Реализация C:** [vectorcf_mul.neon.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorcf_mul.neon.c&lang=ru#line-37)

  Источник: [liquid.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11047) · [Адаптер LMX: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22421) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22421)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ed74104fefa79e68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22421)

- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L22732)

  Умножьте каждый элемент на скаляр: y[i] = x[i] * c

  **Форма вызова [`liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L22732):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_mulscalar(input__x input__n input__c input__y)
  ```

  **Реализация C:** [vectorcf_mul.neon.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorcf_mul.neon.c&lang=ru#line-86)

  Источник: [liquid.h:11053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11053) · [Адаптер LMX: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22712) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22712)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a3570462ca467e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_mulscalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22712)

- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L22560)

  Вычислите норму l-2: sqrt{ sum{ |x|^2 } }

  **Форма вызова [`liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L22560):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_norm(input__x input__n)
  ```

  **Реализация C:** [vector_norm.proto.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=ru#line-35)

  Источник: [liquid.h:11078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11078) · [Адаптер LMX: audio.lm2:22551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22551) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1cf4ca3c91befaf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22551)

- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L22834)

  Масштабируйте элементы вектора по норме l-2: y[i] = x[i]/norm(x)

  **Форма вызова [`liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L22834):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_normalize(input__x input__n input__y)
  ```

  **Реализация C:** [vector_norm.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=ru#line-68)

  Источник: [liquid.h:11087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11087) · [Адаптер LMX: audio.lm2:22824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22824) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22824)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de4128be233ea05d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Адаптер LMX: audio.lm2:22824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22824)

- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e38ab058af05a89)

  Вычислить норму l-p: { sum{ |x|^p } }^(1/p)

  **Форма вызова `liquid_vectorcf_pnorm`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11082) · [Описание LMX: acoustic_liquid_dsp.lmx:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1790) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Описание LMX: acoustic_liquid_dsp.lmx:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1790)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e38ab058af05a89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_pnorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Описание LMX: acoustic_liquid_dsp.lmx:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1790)

- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a4efd7a166ac5e4)

  Вычислите сумму квадратов: sum{ |x|^2 }

  **Форма вызова `liquid_vectorcf_sumsq`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11074) · [Описание LMX: acoustic_liquid_dsp.lmx:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1791) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Описание LMX: acoustic_liquid_dsp.lmx:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1791)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4a4efd7a166ac5e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11093 (liquid_dsp: liquid_vectorcf_sumsq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11093) · [Описание LMX: acoustic_liquid_dsp.lmx:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1791)

- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L20988)

  Вычислите абсолютное значение каждого элемента: y[i] = |x[i]|

  **Форма вызова [`liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L20988):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_abs(input__x input__n input__y)
  ```

  **Реализация C:** [vector_trig.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-111)

  Источник: [liquid.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11069) · [Адаптер LMX: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20979) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20979)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebeec61c07fb2ebf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20979)

- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L20582)

  Добавляем каждый элемент поточечно: z[i] = x[i] + y[i]

  **Форма вызова [`liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L20582):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_add(input__x input__y input__n input__z)
  ```

  **Реализация C:** [vector_add.proto.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=ru#line-36)

  Источник: [liquid.h:11035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11035) · [Адаптер LMX: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20571) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48270a75d9ad3854).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20571)

- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L20843)

  Добавьте скаляр к каждому элементу: y[i] = x[i] + c

  **Форма вызова [`liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L20843):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_addscalar(input__x input__n input__c input__y)
  ```

  **Реализация C:** [vector_add.proto.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=ru#line-63)

  Источник: [liquid.h:11041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11041) · [Адаптер LMX: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20832) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20832)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a72f24db67ad1bb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_addscalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20832)

- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L20961)

  Вычислите угол каждого элемента: theta[i] = arg{ x[i] }

  **Форма вызова [`liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L20961):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_carg(input__x input__n input__theta)
  ```

  **Реализация C:** [vector_trig.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-74)

  Источник: [liquid.h:11064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11064) · [Адаптер LMX: audio.lm2:20952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20952) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20952)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fcc577c7b14c1103).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_carg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20952)

- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L20948)

  Вычислите комплексное вращение фаз: x[i] = exp{j theta[i]}

  **Форма вызова [`liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L20948):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_cexpj(input__theta input__n input__x)
  ```

  **Реализация C:** [vector_trig.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=ru#line-37)

  Источник: [liquid.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11059) · [Адаптер LMX: audio.lm2:20937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20937) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20937)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33fafbad0159dd81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_cexpj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20937)

- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a8644c103975aab8)

  Инициализировать вектор скаляром: x[i] = c (скаляр)

  **Форма вызова `liquid_vectorf_init`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11030) · [Описание LMX: acoustic_liquid_dsp.lmx:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1797) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Описание LMX: acoustic_liquid_dsp.lmx:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a8644c103975aab8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Описание LMX: acoustic_liquid_dsp.lmx:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1797)

- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20591)

  Умножьте каждый элемент поточечно: z[i] = x[i] * y[i]

  **Форма вызова [`liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20591):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_mul(input__x input__y input__n input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  векторное умножение (AVX)

  </details>

  **Реализация C:** [vectorf_mul.avx.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=ru#line-30)

  Источник: [vectorf_mul.avx.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=ru#line-23) · [liquid.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11047) · [Адаптер LMX: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3ea0357c334a08d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20571)

- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L20852)

  Умножьте каждый элемент на скаляр: y[i] = x[i] * c

  **Форма вызова [`liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L20852):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_mulscalar(input__x input__n input__c input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  базовое векторное скалярное умножение, разворачивающийся цикл

  </details>

  **Реализация C:** [vectorf_mul.avx.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=ru#line-63)

  Источник: [vectorf_mul.avx.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=ru#line-62) · [liquid.h:11053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11053) · [Адаптер LMX: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20832)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5dfa8bdf4f503c6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_mulscalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20832)

- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L20786)

  Вычислите норму l-2: sqrt{ sum{ |x|^2 } }

  **Форма вызова [`liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L20786):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_norm(input__x input__n)
  ```

  **Реализация C:** [vector_norm.proto.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=ru#line-35)

  Источник: [liquid.h:11078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11078) · [Адаптер LMX: audio.lm2:20778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20778) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20778)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4678e89c9d02f646).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20778)

- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L20996)

  Масштабируйте элементы вектора по норме l-2: y[i] = x[i]/norm(x)

  **Форма вызова [`liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L20996):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_normalize(input__x input__n input__y)
  ```

  **Реализация C:** [vector_norm.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=ru#line-68)

  Источник: [liquid.h:11087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11087) · [Адаптер LMX: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20979) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20979)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e61095eec668d64).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Адаптер LMX: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20979)

- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ef07890663f7be8)

  Вычислить норму l-p: { sum{ |x|^p } }^(1/p)

  **Форма вызова `liquid_vectorf_pnorm`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11082) · [Описание LMX: acoustic_liquid_dsp.lmx:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1802) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Описание LMX: acoustic_liquid_dsp.lmx:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1802)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ef07890663f7be8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_pnorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Описание LMX: acoustic_liquid_dsp.lmx:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1802)

- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97972fa471d7d59d)

  Вычислите сумму квадратов: sum{ |x|^2 }

  **Форма вызова `liquid_vectorf_sumsq`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:11074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11074) · [Описание LMX: acoustic_liquid_dsp.lmx:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1803) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Описание LMX: acoustic_liquid_dsp.lmx:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1803)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97972fa471d7d59d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11092 (liquid_dsp: liquid_vectorf_sumsq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11092) · [Описание LMX: acoustic_liquid_dsp.lmx:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1803)

<a id="family-audio-log"></a>
### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Уровень, исходная позиция, формат и подготовленный список аргументов сообщения. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L17880)

  добавить сообщение журнала в регистратор с переменными argument

  **Форма вызова [`liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L17880):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vlog(input__q input__level input__file input__line input__format input__ap)
  ```

  <a id="worked-capi_7816f04ef38903c7"></a>
  **Пример на LMX · `liquid_vlog`**

  Сверим ответ `liquid_vlog` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\liquid_vlog(_q _level _file _line _format _ap)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  добавить сообщение журнала с переменными argument

  </details>

  **Реализация C — варианты исходников:** [logging.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-635) · [logging.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-780)

  Источник: [logging.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-779) · [liquid.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-507) · [Адаптер LMX: audio.lm2:17864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17864)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7816f04ef38903c7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:514 (liquid_dsp: liquid_vlog)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-514) · [Адаптер LMX: audio.lm2:17864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17864)

<a id="family-dsp-matrix-real"></a>
### Плотные вещественные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L19805)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L19805):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_add(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8250) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54464142d746be0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789)

- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L20289)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L20289):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-135)

  Источник: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8406) · [Адаптер LMX: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20266) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20266)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d686bf44992b7d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_aug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20266)

- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L20004)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L20004):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=ru#line-45)

  Источник: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8496) · [Адаптер LMX: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19990) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19990)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cee4b1914f291825).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_cgsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19990)

- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L19955)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L19955):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_chol(input__a input__n input__l)
  ```

  **Реализация C:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8562) · [Адаптер LMX: audio.lm2:19944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19944) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19944)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b25736fd29780de7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_chol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19944)

- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L20065)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L20065):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_det(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8337) · [Адаптер LMX: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20055) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20055)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_275e59b6d458e644).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20055)

- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L19784)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L19784):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_div(input__x input__y input__z input__n)
  ```

  **Реализация C:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-156)

  Источник: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8326) · [Адаптер LMX: audio.lm2:19772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19772) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19772)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_77c553f7b090b5b3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19772)

- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L19924)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L19924):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_eye(input__x input__n)
  ```

  **Реализация C:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-47)

  Источник: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8430) · [Адаптер LMX: audio.lm2:19916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19916) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19916)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83a9d221ea2e64ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19916)

- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L20079)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L20079):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_gjelim(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-79)

  Источник: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8452) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d49e4b65a8a5891).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_gjelim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20144)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20144):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_gramschmidt(input__A input__r input__c input__v)
  ```

  **Реализация C:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8536) · [Адаптер LMX: audio.lm2:20132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20132) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20132)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e110ba7761635e8c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20132)

- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20087)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20087):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_hermitian(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-231)

  Источник: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8353) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ba7f0c2c5023831).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L20160)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L20160):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **Реализация C:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-349)

  Источник: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8394) · [Адаптер LMX: audio.lm2:20148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20148) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20148)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f09900be6d119dfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_hermitian_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20148)

- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L20095)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L20095):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_inv(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-29)

  Источник: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8422) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4b4e2baf0467e1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_inv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L20014)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L20014):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8484) · [Адаптер LMX: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19990) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19990)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e7b679af76fcbe8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_linsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19990)

- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20250)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20250):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-30)

  Источник: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8508) · [Адаптер LMX: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20234) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20234)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40f3cf52a5e1fbd3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_ludecomp_crout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20234)

- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20261)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20261):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8522) · [Адаптер LMX: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20234) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20234)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f892a67023096289).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_ludecomp_doolittle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20234)

- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L20304)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L20304):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-105)

  Источник: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8310) · [Адаптер LMX: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20266) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20266)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7da86d9a23845db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20266)

- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20192)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20192):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **Реализация C:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-316)

  Источник: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8383) · [Адаптер LMX: audio.lm2:20180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20180) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20180)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5ae939da9a9bada6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_mul_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20180)

- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L20208)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L20208):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **Реализация C:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-248)

  Источник: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8361) · [Адаптер LMX: audio.lm2:20196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20196) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20196)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ffec1aca72e6e39e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_mul_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20196)

- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L20103)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L20103):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ones(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-59)

  Источник: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8436) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b82b7fbbed7fe41).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_ones)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L19817)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L19817):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pdiv(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-91)

  Источник: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8295) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9303a2a0bd25df00).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_pdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789)

- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20323)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20323):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pivot(input__x input__r input__c input__i input__j)
  ```

  **Реализация C:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-125)

  Источник: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8460) · [Адаптер LMX: audio.lm2:20309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20309) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20309)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fedd017d9e428bec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_pivot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20309)

- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L19829)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L19829):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pmul(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-73)

  Источник: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8280) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_372cdcc67fb59b91).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_pmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789)

- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L20111)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L20111):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_print(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8242) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_456525146de2a45a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20229)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  **Форма вызова [`matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20229):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  Примечание: все матрицы квадратные.

  </details>

  **Реализация C:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=ru#line-33)

  Источник: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8546) · [Адаптер LMX: audio.lm2:20213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20213) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20213)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f66d44f000861fa8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_qrdecomp_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20213)

- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L19841)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L19841):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_sub(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8265) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ee78711518f7084a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19789)

- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20341)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20341):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  <a id="worked-capi_893e6947463f6256"></a>
  **Пример на LMX · `matrix_swaprows`**

  В каждой из двух строк матрицы хранятся три измерения. Поменяем строки местами в том же буфере.

  ```lm2
  uint: rows := 2
  uint: columns := 3
  int: status := audio\dsp\liquid_dsp\matrix_swaprows(readings rows columns 0 1)
  ```

  При нулевом коде первые три элемента `readings` содержат бывшую вторую строку, а следующие три — первую.

  **Реализация C:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-153)

  Источник: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8472) · [Адаптер LMX: audio.lm2:20327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20327) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20327)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_893e6947463f6256).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_swaprows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20327)

- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L20119)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L20119):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_trans(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-216)

  Источник: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8345) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a467724517213f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L20176)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L20176):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **Реализация C:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-282)

  Источник: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8372) · [Адаптер LMX: audio.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20164) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20164)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be8756c1f5f64743).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_transpose_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20164)

- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L20127)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L20127):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_zeros(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8444) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1fcf848f8f1174d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8578 (liquid_dsp: matrix_zeros)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8578) · [Адаптер LMX: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20069)

- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L21575)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L21575):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_add(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8250) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8270dab30131d625).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559)

- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L22022)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L22022):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-135)

  Источник: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8406) · [Адаптер LMX: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21999) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21999)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae79ab88286b53f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_aug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21999)

- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21805)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21805):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=ru#line-45)

  Источник: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8496) · [Адаптер LMX: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21791) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21791)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1facc4a600332ddb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_cgsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21791)

- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L21742)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L21742):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_chol(input__a input__n input__l)
  ```

  **Реализация C:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8562) · [Адаптер LMX: audio.lm2:21731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21731) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21731)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_af6e525a65c118dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_chol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21731)

- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L21913)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L21913):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_det(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8337) · [Адаптер LMX: audio.lm2:21903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21903) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21903)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dab45e2cb5c36bc8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21903)

- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L21628)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L21628):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_div(input__x input__y input__z input__n)
  ```

  **Реализация C:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-156)

  Источник: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8326) · [Адаптер LMX: audio.lm2:21616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21616) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21616)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4087956fb5a971f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21616)

- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L21711)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L21711):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_eye(input__x input__n)
  ```

  **Реализация C:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-47)

  Источник: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8430) · [Адаптер LMX: audio.lm2:21703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21703) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21703)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7cd63aa22e6d1d68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21703)

- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21851)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21851):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_gjelim(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-79)

  Источник: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8452) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_474603aeeb9be99e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_gjelim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21930)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21930):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_gramschmidt(input__A input__r input__c input__v)
  ```

  **Реализация C:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8536) · [Адаптер LMX: audio.lm2:21918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21918) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21918)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_424e5a062f7b1320).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21918)

- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21859)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21859):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_hermitian(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-231)

  Источник: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8353) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_83f1b9dc71e6c2b8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21946)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21946):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **Реализация C:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-349)

  Источник: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8394) · [Адаптер LMX: audio.lm2:21934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21934) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21934)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93bb39d6ceba58a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_hermitian_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21934)

- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L21867)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L21867):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_inv(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-29)

  Источник: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8422) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55953d0dadbe7c13).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_inv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21815)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21815):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8484) · [Адаптер LMX: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21791) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21791)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1351b8ce2e39422).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_linsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21791)

- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L22079)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L22079):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-30)

  Источник: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8508) · [Адаптер LMX: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22063) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22063)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b4ce95a194257b8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_ludecomp_crout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22063)

- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L22090)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L22090):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8522) · [Адаптер LMX: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22063) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22063)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f31c1a8b1dc3284c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_ludecomp_doolittle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22063)

- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L22037)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L22037):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-105)

  Источник: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8310) · [Адаптер LMX: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21999) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21999)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67d2368662684c08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21999)

- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21978)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21978):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **Реализация C:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-316)

  Источник: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8383) · [Адаптер LMX: audio.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21966) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e0787d116d6e2627).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_mul_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21966)

- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21994)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21994):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **Реализация C:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-248)

  Источник: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8361) · [Адаптер LMX: audio.lm2:21982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21982) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21982)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1414a4be3666664).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_mul_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21982)

- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L21875)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L21875):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ones(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-59)

  Источник: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8436) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c44fc2c07111a00f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_ones)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L21587)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L21587):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pdiv(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-91)

  Источник: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8295) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ae9144f525a37f44).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_pdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559)

- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L22109)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L22109):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pivot(input__x input__r input__c input__i input__j)
  ```

  **Реализация C:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-125)

  Источник: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8460) · [Адаптер LMX: audio.lm2:22095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22095) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22095)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3271e53fa21c7d70).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_pivot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22095)

- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L21599)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L21599):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pmul(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-73)

  Источник: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8280) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_714ba7c1d778672a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_pmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559)

- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L21883)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L21883):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_print(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8242) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_74030588e78fb5a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L22058)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  **Форма вызова [`matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L22058):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  Примечание: все матрицы квадратные.

  </details>

  **Реализация C:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=ru#line-33)

  Источник: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8546) · [Адаптер LMX: audio.lm2:22042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22042) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22042)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4f85826402a8461a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_qrdecomp_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22042)

- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L21611)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L21611):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_sub(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8265) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_225ac6c4f8f00655).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21559)

- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L22127)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L22127):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  **Реализация C:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-153)

  Источник: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8472) · [Адаптер LMX: audio.lm2:22113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22113) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22113)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9c5c6ccaecb10701).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_swaprows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:22113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22113)

- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L21891)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L21891):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_trans(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-216)

  Источник: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8345) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c698c194561361db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21962)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21962):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **Реализация C:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-282)

  Источник: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8372) · [Адаптер LMX: audio.lm2:21950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21950) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21950)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57d6965e56c78b3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_transpose_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21950)

- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21899)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21899):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_zeros(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8444) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ffe3ed2062a8e7ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8581 (liquid_dsp: matrixc_zeros)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8581) · [Адаптер LMX: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21841)

- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L20409)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L20409):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_add(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8250) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ac2d74b0dcc123b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393)

- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L21483)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L21483):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-135)

  Источник: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8406) · [Адаптер LMX: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21460) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_faebb9dba3ac5ba4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_aug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21460)

- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21031)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21031):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=ru#line-45)

  Источник: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8496) · [Адаптер LMX: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21017) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21017)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b2cb4660495fa62c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_cgsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21017)

- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L20917)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L20917):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_chol(input__a input__n input__l)
  ```

  **Реализация C:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8562) · [Адаптер LMX: audio.lm2:20906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20906) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20906)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_161f9ed06a5a5dc2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_chol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20906)

- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L21224)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L21224):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_det(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8337) · [Адаптер LMX: audio.lm2:21214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21214) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21214)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a19c979deb90f7fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21214)

- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L20388)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L20388):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_div(input__x input__y input__z input__n)
  ```

  **Реализация C:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-156)

  Источник: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8326) · [Адаптер LMX: audio.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20376) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20376)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37a11dd1133c2953).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20376)

- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L20798)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L20798):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_eye(input__x input__n)
  ```

  **Реализация C:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-47)

  Источник: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8430) · [Адаптер LMX: audio.lm2:20790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20790) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20790)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8bee327f37a5bc6e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20790)

- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21238)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21238):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_gjelim(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-79)

  Источник: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8452) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_010b11ef36d54aa6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_gjelim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21303)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21303):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_gramschmidt(input__A input__r input__c input__v)
  ```

  **Реализация C:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8536) · [Адаптер LMX: audio.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21291) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21291)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb1ae5451a6c93ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21291)

- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21246)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21246):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_hermitian(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-231)

  Источник: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8353) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_112a18910136784b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21319)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21319):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **Реализация C:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-349)

  Источник: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8394) · [Адаптер LMX: audio.lm2:21307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21307) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21307)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b884ae9613635a05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_hermitian_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21307)

- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L21254)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L21254):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_inv(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-29)

  Источник: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8422) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ade29b8d2f82910).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_inv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21041)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21041):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8484) · [Адаптер LMX: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21017) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21017)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c104110be70d6fe6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_linsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21017)

- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21444)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21444):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-30)

  Источник: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8508) · [Адаптер LMX: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21428) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_603a45281c305d22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_ludecomp_crout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21428)

- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21455)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21455):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8522) · [Адаптер LMX: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21428) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_64a8c78ebfcd1e99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_ludecomp_doolittle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21428)

- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21498)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21498):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-105)

  Источник: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8310) · [Адаптер LMX: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21460) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87521c170ed40a54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21460)

- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21351)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21351):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **Реализация C:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-316)

  Источник: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8383) · [Адаптер LMX: audio.lm2:21339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21339) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21339)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_617222a9ff42f4af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_mul_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21339)

- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21367)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21367):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **Реализация C:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-248)

  Источник: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8361) · [Адаптер LMX: audio.lm2:21355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21355) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21355)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b1728a238459221).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_mul_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21355)

- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L21262)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L21262):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ones(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-59)

  Источник: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8436) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f45ab0a56e206cc1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_ones)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20421)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20421):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pdiv(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-91)

  Источник: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8295) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4da8c59793c4bc37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_pdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393)

- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21517)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21517):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pivot(input__x input__r input__c input__i input__j)
  ```

  **Реализация C:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-125)

  Источник: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8460) · [Адаптер LMX: audio.lm2:21503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21503) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21503)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b4dbf5084ae2dbc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_pivot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21503)

- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20433)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20433):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pmul(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-73)

  Источник: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8280) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04ad95e0ce082cd5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_pmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393)

- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L21270)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L21270):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_print(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8242) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fb5f6b05255f0fe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21388)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  **Форма вызова [`matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21388):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  Примечание: все матрицы квадратные.

  </details>

  **Реализация C:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=ru#line-33)

  Источник: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8546) · [Адаптер LMX: audio.lm2:21372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21372) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21372)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b4789db6bcda72a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_qrdecomp_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21372)

- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L20445)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L20445):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_sub(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8265) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d78966d4c41bec8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20393)

- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21535)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21535):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  **Реализация C:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-153)

  Источник: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8472) · [Адаптер LMX: audio.lm2:21521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21521) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21521)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03a24f038e1182a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_swaprows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21521)

- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L21278)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L21278):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_trans(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-216)

  Источник: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8345) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_81b40cd27a01b698).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21335)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21335):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **Реализация C:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-282)

  Источник: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8372) · [Адаптер LMX: audio.lm2:21323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21323) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21323)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7680d6edef7e79f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_transpose_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21323)

- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21286)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21286):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_zeros(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8444) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f39e0c555a55828).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8577 (liquid_dsp: matrixf_zeros)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8577) · [Адаптер LMX: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21228)

<a id="family-dsp-matrix-complex"></a>
### Плотные комплексные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_x`, `_y`, `_z` | Матрицы-операнды и результат `_z`; `trans`, `hermitian` и `inv` преобразуют `_x` на месте. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Размеры «строки × столбцы». Для матричного произведения `_cx = _ry`, результат имеет `_rx × _cy`; `pmul` умножает поэлементно одинаковые формы. |
| `_A`, `_b`, `_n`, `_opts` | Коэффициенты квадратной системы размера `_n`, правая часть и настройки решателя. |
| `_l`, `_u`, `_p` | Выходные нижний/верхний треугольные множители и перестановка для разложения. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22179)

  Выполните поточечное сложение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохраняя результат в выходной матрице \(\vec{Z}\). То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22179):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_add(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8250) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1199e78b589a246d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163)

- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L23207)

  Дополните две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\) примечание: _rz = _rx = _ry, _rx = _ry и _cz = _cx + _cy

  **Форма вызова [`matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L23207):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-135)

  Источник: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8406) · [Адаптер LMX: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23184) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23184)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_344705fa8146be57).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_aug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23184)

- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L22853)

  Решите линейную систему уравнений method сопряженных градиентов.

  **Форма вызова [`matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L22853):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=ru#line-45)

  Источник: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8496) · [Адаптер LMX: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22839) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48f337d506b2d836).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_cgsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22839)

- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L22776)

  Вычислите разложение Холецкого симметричной/эрмитовой положительно определенной матрицы как \( \vec{A} = \vec{L}\vec{L}^T \)

  **Форма вызова [`matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L22776):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_chol(input__a input__n input__l)
  ```

  **Реализация C:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8562) · [Адаптер LMX: audio.lm2:22765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22765) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22765)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d98902c7b94b546).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_chol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22765)

- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L23045)

  Вычислить определитель квадратной матрицы \(\vec{X}\)

  **Форма вызова [`matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L23045):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_det(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-189)

  Источник: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8337) · [Адаптер LMX: audio.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23035) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23035)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48612305da25cd1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23035)

- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L22232)

  Решите \(\vec{X} = \vec{Y} \vec{Z}\) для \(\vec{Z}\) для квадратных матриц размера \(n\)

  **Форма вызова [`matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L22232):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_div(input__x input__y input__z input__n)
  ```

  **Реализация C:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-156)

  Источник: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8326) · [Адаптер LMX: audio.lm2:22220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22220) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5f6a6a0e5ec27ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22220)

- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L22579)

  Сгенерируйте единичную квадратную матрицу размера \(n\)

  **Форма вызова [`matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L22579):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_eye(input__x input__n)
  ```

  **Реализация C:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-47)

  Источник: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8430) · [Адаптер LMX: audio.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22564) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22564)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd014f0618f5aa3c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22564)

- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L22983)

  Выполните исключение Гаусса-Жордана на матрице \(\vec{X}\)

  **Форма вызова [`matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L22983):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_gjelim(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-79)

  Источник: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8452) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_be75e8908ae65210).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_gjelim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L23062)

  Выполните ортонормировку с помощью алгоритма Грама-Шмидта.

  **Форма вызова [`matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L23062):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_gramschmidt(input__A input__r input__c input__v)
  ```

  **Реализация C:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8536) · [Адаптер LMX: audio.lm2:23050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23050) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23050)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8b24dfdda1a86bc8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23050)

- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L22991)

  Вычислите эрмитово транспонирование на месте матрицы \(\vec{X}\)

  **Форма вызова [`matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L22991):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_hermitian(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-231)

  Источник: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8353) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d8dd7fe3c46e2d91).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L23078)

  Вычислите \(\vec{X}^H\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L23078):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **Реализация C:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-349)

  Источник: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8394) · [Адаптер LMX: audio.lm2:23066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23066) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23066)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c570e7fe646f459).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_hermitian_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23066)

- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L22999)

  Вычислить обратную квадратную матрицу \(\vec{X}\)

  **Форма вызова [`matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L22999):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_inv(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-29)

  Источник: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8422) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99134ada36a24ae0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_inv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L22863)

  Решите линейную систему \(n\) уравнений: \(\vec{A}\vec{x} = \vec{b}\)

  **Форма вызова [`matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L22863):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **Реализация C:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=ru#line-37)

  Источник: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8484) · [Адаптер LMX: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22839) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37f0b004b0488dc1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_linsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22839)

- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L23168)

  Выполните разложение L/U/P, используя method Краута.

  **Форма вызова [`matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L23168):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-30)

  Источник: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8508) · [Адаптер LMX: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23152) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23152)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f110efaed94e8a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_ludecomp_crout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23152)

- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L23179)

  Выполните разложение L/U/P, method Дулитла.

  **Форма вызова [`matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L23179):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **Реализация C:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=ru#line-85)

  Источник: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8522) · [Адаптер LMX: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23152) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23152)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f62811ee96a05f14).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_ludecomp_doolittle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23152)

- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L23222)

  Умножьте две матрицы \(\vec{X}\) и \(\vec{Y}\), сохранив результат в \(\vec{Z}\). примечание: _rz = _rx, _cz = _cy и _cx = _ry

  **Форма вызова [`matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L23222):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **Реализация C:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-105)

  Источник: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8310) · [Адаптер LMX: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23184) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23184)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_edcdcde08c9ff7da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23184)

- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L23110)

  Вычислите \(\vec{X}\vec{X}^H\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L23110):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **Реализация C:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-316)

  Источник: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8383) · [Адаптер LMX: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23098) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23098)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c95c0465f3731922).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_mul_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23098)

- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L23126)

  Вычислите \(\vec{X}\vec{X}^T\) на матрице \(m \times n\). Результатом является матрица \(m \times m\).

  **Форма вызова [`matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L23126):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **Реализация C:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-248)

  Источник: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8361) · [Адаптер LMX: audio.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23114) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23114)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63aec61ead08fb3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_mul_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23114)

- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L23007)

  Сгенерируйте матрицу размера \(n\)

  **Форма вызова [`matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L23007):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ones(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-59)

  Источник: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8436) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ec45c1b49c5ce163).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_ones)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L22191)

  Выполнить поточечное деление между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L22191):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pdiv(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-91)

  Источник: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8295) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_631b3cdbae9dbe3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_pdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163)

- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L23241)

  Поворот на элементе \(\vec{X}_{i,j}\)

  **Форма вызова [`matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L23241):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pivot(input__x input__r input__c input__i input__j)
  ```

  **Реализация C:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-125)

  Источник: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8460) · [Адаптер LMX: audio.lm2:23227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23227) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23227)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a53148b2c6fbf85d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_pivot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23227)

- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L22203)

  Выполните поточечное умножение между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L22203):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pmul(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-73)

  Источник: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8280) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8161fb55ae580d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_pmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163)

- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L23015)

  Распечатать array как матрицу на стандартный вывод

  **Форма вызова [`matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L23015):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_print(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8242) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6095a1968d7cf7f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L23147)

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  **Форма вызова [`matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L23147):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните разложение Q/R с использованием алгоритма Грама-Шмидта так, чтобы \( \vec{A} = \vec{Q} \vec{R} \) и \( \vec{Q}^T \vec{Q} = \vec{I}_n \) и \(\vec{R\}\) является диагональной \(m \times m\) матрицей.

  Примечание: все матрицы квадратные.

  </details>

  **Реализация C:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=ru#line-33)

  Источник: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8546) · [Адаптер LMX: audio.lm2:23131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23131) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23131)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3d3c14d7615305f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_qrdecomp_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23131)

- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L22215)

  Выполнить поточечное вычитание между двумя матрицами \(\vec{X}\) и \(\vec{Y}\), сохранив результат в выходной матрице \(\vec{Z}\) То есть \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) и \( \forall_{j \in c} \)

  **Форма вызова [`matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L22215):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_sub(input__x input__y input__z input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-55)

  Источник: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8265) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82481dbcbbf53fed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22163)

- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L23259)

  Поменять местами строки _r1 и _r2 матрицы \(\vec{X}\)

  **Форма вызова [`matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L23259):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  <a id="worked-capi_285a09891566887a"></a>
  **Пример на LMX · `matrixcf_swaprows`**

  В матрице комплексных чисел из трёх строк и двух столбцов поменяем местами первую и последнюю строки.

  ```lm2
  uint: rows := 3
  uint: columns := 2
  int: status := audio\dsp\liquid_dsp\matrixcf_swaprows(samples rows columns 0 2)
  ```

  Строки нумеруются с нуля. После обмена строк 0 и 2 средняя строка остаётся на месте. Ноль в `status` означает успех.

  **Реализация C:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=ru#line-153)

  Источник: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8472) · [Адаптер LMX: audio.lm2:23245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23245) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23245)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_285a09891566887a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_swaprows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23245)

- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L23023)

  Вычислить транспонирование матрицы \(\vec{X}\) на месте

  **Форма вызова [`matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L23023):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_trans(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-216)

  Источник: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8345) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7fb3578f2bf1f43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L23094)

  Вычислите \(\vec{X}^T\vec{X}\) на матрице \(m \times n\). Результатом является матрица \(n \times n\).

  **Форма вызова [`matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L23094):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **Реализация C:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=ru#line-282)

  Источник: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8372) · [Адаптер LMX: audio.lm2:23082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23082) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23082)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72fb0d8a790e98cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_transpose_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:23082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23082)

- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L23031)

  Сгенерируйте матрицу, состоящую из всех нулей, размером \(n\)

  **Форма вызова [`matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L23031):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_zeros(input__x input__r input__c)
  ```

  **Реализация C:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8444) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50fd403890c9778d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8580 (liquid_dsp: matrixcf_zeros)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8580) · [Адаптер LMX: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22973)

<a id="family-dsp-polynomial"></a>
### Полиномы

| Аргументы | Назначение и использование |
| --- | --- |
| `_p`, `_poly`, `_k` | Коэффициенты по возрастанию степени; `_k` — их число, степень равна `_k−1`. При fit сюда записывается результат. |
| `_x`, `_y`, `_n`, `_x0` | Для fit/interpolation — `_n` точек и их значений; `_x0` — точка вычисления. Для `val` `_x` — одно значение аргумента. |
| `_w`, `_roots` | Барицентрические веса либо выходной массив `_k−1` корней. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Множимые полиномы с указанными порядками и массив коэффициентов результата. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L20050)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L20050):**

  ```lm2
  audio\dsp\liquid_dsp\poly_findroots(input__poly input__n input__roots)
  ```

  **Реализация C:** [poly.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.c&lang=ru#line-51)

  Источник: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8114) · [Адаптер LMX: audio.lm2:20040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20040) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:20040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20040)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2f576b3ea87632e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8156 (liquid_dsp: poly_findroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:20040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20040)

- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_809342120ac699ce)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `poly_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8131) · [Описание LMX: acoustic_liquid_dsp.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2173) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Описание LMX: acoustic_liquid_dsp.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2173)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_809342120ac699ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8156 (liquid_dsp: poly_findroots_bairstow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Описание LMX: acoustic_liquid_dsp.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2173)

- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L19911)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L19911):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit(input__x input__y input__n input__p input__k)
  ```

  **Реализация C:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-46)

  Источник: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8011) · [Адаптер LMX: audio.lm2:19897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19897) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19897)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd5b1d45060f4a21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8156 (liquid_dsp: poly_fit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19897)

- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19892)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19892):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit_lagrange(input__x input__y input__n input__p)
  ```

  **Реализация C:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8023) · [Адаптер LMX: audio.lm2:19880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19880) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19880)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_036f868b93a35203).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8156 (liquid_dsp: poly_fit_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19880)

- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19985)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19985):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **Реализация C:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-104)

  Источник: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8044) · [Адаптер LMX: audio.lm2:19975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19975) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19975)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1650ad6935fb1bf0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8156 (liquid_dsp: poly_fit_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19975)

- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L20035)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L20035):**

  ```lm2
  audio\dsp\liquid_dsp\poly_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **Реализация C:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-227)

  Источник: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8139) · [Адаптер LMX: audio.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20019) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20019)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac1fed1f493bb0fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8156 (liquid_dsp: poly_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20019)

- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/audio.lm2#L19939)

  Оценить полином _p по значению _x

  **Форма вызова [`poly_val`](../../docs/core_catalog/bindings/audio.lm2#L19939):**

  ```lm2
  audio\dsp\liquid_dsp\poly_val(input__p input__k input__x)
  ```

  <a id="worked-capi_43017aeaa47925be"></a>
  **Пример на LMX · `poly_val`**

  Измерим отклонение результата `poly_val` от опорного значения `reference`.

  ```lm2
  double: observed := audio\dsp\liquid_dsp\poly_val(_p _k _x)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-34)

  Источник: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8003) · [Адаптер LMX: audio.lm2:19929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19929) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19929)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_43017aeaa47925be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8156 (liquid_dsp: poly_val)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19929)

- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19767)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19767):**

  ```lm2
  audio\dsp\liquid_dsp\poly_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **Реализация C:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-129)

  Источник: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8052) · [Адаптер LMX: audio.lm2:19753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19753) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19753)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff0ae96918722192).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8156 (liquid_dsp: poly_val_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8156) · [Адаптер LMX: audio.lm2:19753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19753)

- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21756)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21756):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_findroots(input__poly input__n input__roots)
  ```

  **Реализация C:** [polyc.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolyc.c&lang=ru#line-51)

  Источник: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8114) · [Адаптер LMX: audio.lm2:21746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21746) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21746)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f239ea60204cfff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8164 (liquid_dsp: polyc_findroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21746)

- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9dc111f7a461d871)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `polyc_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8131) · [Описание LMX: acoustic_liquid_dsp.lmx:2187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2187) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Описание LMX: acoustic_liquid_dsp.lmx:2187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2187)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9dc111f7a461d871).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8164 (liquid_dsp: polyc_findroots_bairstow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Описание LMX: acoustic_liquid_dsp.lmx:2187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2187)

- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L21664)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L21664):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit(input__x input__y input__n input__p input__k)
  ```

  **Реализация C:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-46)

  Источник: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8011) · [Адаптер LMX: audio.lm2:21650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21650) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21650)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d885bda9c32de807).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8164 (liquid_dsp: polyc_fit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21650)

- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21698)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21698):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit_lagrange(input__x input__y input__n input__p)
  ```

  **Реализация C:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8023) · [Адаптер LMX: audio.lm2:21686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21686) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21686)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_37030a40ee66ec68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8164 (liquid_dsp: polyc_fit_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21686)

- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21786)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21786):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **Реализация C:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-104)

  Источник: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8044) · [Адаптер LMX: audio.lm2:21776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21776) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21776)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ae61c8b1fd9b617).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8164 (liquid_dsp: polyc_fit_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21776)

- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L21836)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L21836):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **Реализация C:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-227)

  Источник: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8139) · [Адаптер LMX: audio.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21820) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21820)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59e6d02b775be6b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8164 (liquid_dsp: polyc_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21820)

- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L21726)

  Оценить полином _p по значению _x

  **Форма вызова [`polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L21726):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_val(input__p input__k input__x)
  ```

  **Реализация C:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-34)

  Источник: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8003) · [Адаптер LMX: audio.lm2:21716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21716) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21716)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_10cd2ea244a3f13d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8164 (liquid_dsp: polyc_val)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21716)

- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21554)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21554):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **Реализация C:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-129)

  Источник: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8052) · [Адаптер LMX: audio.lm2:21540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21540) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21540)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3b9eee1387ed3a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8164 (liquid_dsp: polyc_val_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8164) · [Адаптер LMX: audio.lm2:21540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21540)

- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L22790)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L22790):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_findroots(input__poly input__n input__roots)
  ```

  **Реализация C:** [polycf.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolycf.c&lang=ru#line-51)

  Источник: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8114) · [Адаптер LMX: audio.lm2:22780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22780) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22780)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ccf30ed172ca587).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8168 (liquid_dsp: polycf_findroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22780)

- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_117a5fcd194c62d6)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `polycf_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8131) · [Описание LMX: acoustic_liquid_dsp.lmx:2201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2201) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Описание LMX: acoustic_liquid_dsp.lmx:2201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2201)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_117a5fcd194c62d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8168 (liquid_dsp: polycf_findroots_bairstow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Описание LMX: acoustic_liquid_dsp.lmx:2201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2201)

- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L22355)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L22355):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit(input__x input__y input__n input__p input__k)
  ```

  **Реализация C:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-46)

  Источник: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8011) · [Адаптер LMX: audio.lm2:22341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22341) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22341)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d9223843401eeb1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8168 (liquid_dsp: polycf_fit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22341)

- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22417)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22417):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit_lagrange(input__x input__y input__n input__p)
  ```

  **Реализация C:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8023) · [Адаптер LMX: audio.lm2:22405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22405) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22405)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f1c4cf1e7a0cc04).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8168 (liquid_dsp: polycf_fit_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22405)

- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22820)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22820):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **Реализация C:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-104)

  Источник: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8044) · [Адаптер LMX: audio.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22810) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22810)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9444b83676434cc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8168 (liquid_dsp: polycf_fit_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22810)

- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22954)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22954):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **Реализация C:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-227)

  Источник: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8139) · [Адаптер LMX: audio.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22938) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22938)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cabf675dd9b10c5b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8168 (liquid_dsp: polycf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22938)

- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L22707)

  Оценить полином _p по значению _x

  **Форма вызова [`polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L22707):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_val(input__p input__k input__x)
  ```

  **Реализация C:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-34)

  Источник: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8003) · [Адаптер LMX: audio.lm2:22697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22697) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22697)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7d2644cf478e213).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8168 (liquid_dsp: polycf_val)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22697)

- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22158)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22158):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **Реализация C:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-129)

  Источник: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8052) · [Адаптер LMX: audio.lm2:22144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22144) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22144)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1837eb1b7c4a8a16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8168 (liquid_dsp: polycf_val_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8168) · [Адаптер LMX: audio.lm2:22144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-22144)

- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21154)

  Найдите комплексные корни многочлена. _p : полиномиальные коэффициенты, [размер: _n x 1] _k : полиномиальная длина

  **Форма вызова [`polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21154):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_findroots(input__poly input__n input__roots)
  ```

  **Реализация C:** [polyf.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolyf.c&lang=ru#line-51)

  Источник: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8114) · [Адаптер LMX: audio.lm2:21144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21144) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:21144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21144)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d4e935a3d8c9142).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8160 (liquid_dsp: polyf_findroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:21144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21144)

- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fa607c128c66e8e)

  Найдите комплексные корни многочлена, используя method Бэрстоу.

  **Форма вызова `polyf_findroots_bairstow`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8131) · [Описание LMX: acoustic_liquid_dsp.lmx:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2215) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Описание LMX: acoustic_liquid_dsp.lmx:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2215)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fa607c128c66e8e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8160 (liquid_dsp: polyf_findroots_bairstow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Описание LMX: acoustic_liquid_dsp.lmx:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-2215)

- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L20610)

  Выполните аппроксимацию полиномом по методу наименьших квадратов для dataset

  **Форма вызова [`polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L20610):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit(input__x input__y input__n input__p input__k)
  ```

  **Реализация C:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-46)

  Источник: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8011) · [Адаптер LMX: audio.lm2:20596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20596) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20596)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e8e11cb4effe24f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8160 (liquid_dsp: polyf_fit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20596)

- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20567)

  Выполните точную подгонку полинома Лагранжа к dataset

  **Форма вызова [`polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20567):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit_lagrange(input__x input__y input__n input__p)
  ```

  **Реализация C:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-31)

  Источник: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8023) · [Адаптер LMX: audio.lm2:20555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20555) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20555)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_923019241c376bac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8160 (liquid_dsp: polyf_fit_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20555)

- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20975)

  Вычислите подгонку полинома Лагранжа в барицентрической форме.

  **Форма вызова [`polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20975):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **Реализация C:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-104)

  Источник: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8044) · [Адаптер LMX: audio.lm2:20965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20965) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20965)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd502b9c925a006c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8160 (liquid_dsp: polyf_fit_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20965)

- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21139)

  Разложите умножение двух многочленов \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) где order(c) = order(a) + порядок(b) + 1 и, следовательно, длина(c) = длина(a) + длина(b) - 1

  **Форма вызова [`polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21139):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **Реализация C:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=ru#line-227)

  Источник: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8139) · [Адаптер LMX: audio.lm2:21123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21123) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:21123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d4d77a5214ed0fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8160 (liquid_dsp: polyf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:21123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21123)

- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L20827)

  Оценить полином _p по значению _x

  **Форма вызова [`polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L20827):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_val(input__p input__k input__x)
  ```

  **Реализация C:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=ru#line-34)

  Источник: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8003) · [Адаптер LMX: audio.lm2:20817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20817) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e9dcec2ee6af086c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8160 (liquid_dsp: polyf_val)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20817)

- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20371)

  Выполните интерполяцию полинома Лагранжа с помощью барицентрической формы весов.

  **Форма вызова [`polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20371):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **Реализация C:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=ru#line-129)

  Источник: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8052) · [Адаптер LMX: audio.lm2:20357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20357) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20357)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff5ec97ec5ee673a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8160 (liquid_dsp: polyf_val_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8160) · [Адаптер LMX: audio.lm2:20357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20357)

<a id="family-dsp-smatrix"></a>
### Разреженные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Числа строк и столбцов; в операциях доступа `_m`, `_n` задают индексы строки и столбца. |
| `_v` | Значение записываемого элемента разреженной матрицы. |
| `_x`, `_y`, `_z`, `_A` | Матрицы или векторы выбранной операции: `_z` — результат бинарных матричных операций, `_y` — выход произведения с вектором. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L31343)

  Обнулить все элементы и сохранить выделенную memory

  **Форма вызова [`smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L31343):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_clear(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-257)

  Источник: [liquid.h:8628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8628) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7c5a778653cc24c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L33066)

  Создайте \(M \times N\) разреженную матрицу, инициализированную нулями.

  **Форма вызова [`smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L33066):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_create(input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8597) · [Адаптер LMX: audio.lm2:33058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33058) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:33058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33058)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0182e72f5048510c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:33058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33058)

- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23505)

  Создайте \(M \times N\) разреженную матрицу, инициализированную в array.

  **Форма вызова [`smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23505):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_create_array(input__x input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-115)

  Источник: [liquid.h:8603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8603) · [Адаптер LMX: audio.lm2:23495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23495) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:23495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23495)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b3c588ae3cb6d786).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_create_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:23495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23495)

- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L24638)

  Удалить элемент по index, освободив memory

  **Форма вызова [`smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L24638):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_delete(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-364)

  Источник: [liquid.h:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8652) · [Адаптер LMX: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24628) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24628)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a7daf54773f282a7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24628)

- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31349)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31349):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_destroy(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-137)

  Источник: [liquid.h:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8611) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab26e166cb604331).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L31356)

  Инициализировать единичную матрицу; установите для всех диагональных элементов значение 1, для всех остальных — 0. Это делается как с квадратными, так и с неквадратными матрицами.

  **Форма вызова [`smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L31356):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_eye(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-463)

  Источник: [liquid.h:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8679) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4b12f6bc836f4773).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L24660)

  Получить значение из матрицы в указанной строке и столбце

  **Форма вызова [`smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L24660):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_get(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-444)

  Источник: [liquid.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8671) · [Адаптер LMX: audio.lm2:24650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24650) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24650)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_82124228f6ad1c45).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24650)

- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L24677)

  Вставьте элемент по index, выделив memory по мере необходимости.

  **Форма вызова [`smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L24677):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_insert(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-311)

  Источник: [liquid.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8642) · [Адаптер LMX: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24665) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_510fd53c524602a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24665)

- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L24646)

  Определите, установлено ли значение (выделенная memory)

  **Форма вызова [`smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L24646):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_isset(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-292)

  Источник: [liquid.h:8634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8634) · [Адаптер LMX: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24628) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24628)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ba5a95e1b2e6b514).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_isset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24628)

- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L31388)

  Умножьте две разреженные матрицы, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Форма вызова [`smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L31388):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_mul(input__x input__y input__z)
  ```

  **Реализация C:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-477)

  Источник: [liquid.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8683) · [Адаптер LMX: audio.lm2:31378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31378) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31378)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e319bc16af95a957).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31378)

- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L24593)

  матричные перекрестные method

  **Форма вызова [`smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L24593):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_mulf(input__A input__x input__mx input__nx input__y input__my input__ny)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножить разреженную двоичную матрицу на матрицу с плавающей запятой _q : разреженная матрица, [размер: A->M x A->N]

  матричные перекрестные method

  умножить разреженную двоичную матрицу на матрицу с плавающей запятой _q : разреженная матрица [размер: A->M x A->N]

  </details>

  **Реализация C:** [smatrixb.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=ru#line-59)

  Источник: [smatrixb.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=ru#line-51) · [liquid.h:8703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8703) · [Адаптер LMX: audio.lm2:24575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24575)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e83531e0e63cdff3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8711 (liquid_dsp: smatrixb_mulf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8711) · [Адаптер LMX: audio.lm2:24575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24575)

- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L31362)

  Распечатать разреженную матрицу в компактной форме на стандартный вывод

  **Форма вызова [`smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L31362):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_print(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-164)

  Источник: [liquid.h:8614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8614) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb6bcc2ab788476a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L31374)

  Обнулить все элементы и очистить memory

  **Форма вызова [`smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L31374):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_reset(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-279)

  Источник: [liquid.h:8631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8631) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e426dfb98f9d626d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31337)

- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L24686)

  Установите значение в матрице в указанной строке и столбце, при необходимости выделив memory.

  **Форма вызова [`smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L24686):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_set(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-414)

  Источник: [liquid.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8660) · [Адаптер LMX: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24665) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_80f1fb90bff5e4e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24665)

- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L24623)

  Получить размер разреженной матрицы (количество строк и столбцов)

  **Форма вызова [`smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L24623):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_size(input__q input__m input__n)
  ```

  <a id="worked-capi_a2a8b7d1bfef5641"></a>
  **Пример на LMX · `smatrixb_size`**

  Выясним, квадратная ли разреженная матрица. Передадим два адреса для количества строк и столбцов.

  ```lm2
  uint: rows := 0
  uint: columns := 0
  int: status := audio\dsp\liquid_dsp\smatrixb_size(matrix @rows @columns)
  int: square := status = 0 && rows = columns
  ```

  Размеры попадают в `rows` и `columns`. Если запрос успешен и числа равны, `square` равно 1.

  **Реализация C:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-247)

  Источник: [liquid.h:8620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8620) · [Адаптер LMX: audio.lm2:24613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24613) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24613)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2a8b7d1bfef5641).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24613)

- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24608)

  Умножьте разреженную матрицу на вектор

  **Форма вызова [`smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24608):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_vmul(input__q input__x input__y)
  ```

  **Реализация C:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-551)

  Источник: [liquid.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8691) · [Адаптер LMX: audio.lm2:24598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24598) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24598)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ca61a76027ce187a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8699 (liquid_dsp: smatrixb_vmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8699) · [Адаптер LMX: audio.lm2:24598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24598)

- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L24570)

  умножить разреженную двоичную матрицу на вектор с плавающей запятой

  **Форма вызова [`smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L24570):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_vmulf(input__q input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножить разреженную двоичную матрицу на вектор с плавающей запятой

  </details>

  **Реализация C:** [smatrixb.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=ru#line-96)

  Источник: [smatrixb.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=ru#line-92) · [liquid.h:8719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8719) · [Адаптер LMX: audio.lm2:24560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24560)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_753999ae9ac5ecaf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8723 (liquid_dsp: smatrixb_vmulf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8723) · [Адаптер LMX: audio.lm2:24560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24560)

- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31409)

  Обнулить все элементы и сохранить выделенную memory

  **Форма вызова [`smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31409):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_clear(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-257)

  Источник: [liquid.h:8628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8628) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dcb1cc4f78a4782c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L33078)

  Создайте \(M \times N\) разреженную матрицу, инициализированную нулями.

  **Форма вызова [`smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L33078):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_create(input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8597) · [Адаптер LMX: audio.lm2:33070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33070) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:33070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33070)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0761970ee4e2413).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:33070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33070)

- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L21210)

  Создайте \(M \times N\) разреженную матрицу, инициализированную в array.

  **Форма вызова [`smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L21210):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_create_array(input__x input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-115)

  Источник: [liquid.h:8603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8603) · [Адаптер LMX: audio.lm2:21200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21200) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:21200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21200)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e16a7d29b2a01ee4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_create_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:21200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-21200)

- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L24745)

  Удалить элемент по index, освободив memory

  **Форма вызова [`smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L24745):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_delete(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-364)

  Источник: [liquid.h:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8652) · [Адаптер LMX: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24735) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24735)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c5ecd1e6d156e0b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24735)

- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31415)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31415):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_destroy(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-137)

  Источник: [liquid.h:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8611) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86ad3355cc3c36e6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L31422)

  Инициализировать единичную матрицу; установите для всех диагональных элементов значение 1, для всех остальных — 0. Это делается как с квадратными, так и с неквадратными матрицами.

  **Форма вызова [`smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L31422):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_eye(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-463)

  Источник: [liquid.h:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8679) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_644190645869b92f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L24731)

  Получить значение из матрицы в указанной строке и столбце

  **Форма вызова [`smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L24731):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_get(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-444)

  Источник: [liquid.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8671) · [Адаптер LMX: audio.lm2:24721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24721) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24721)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a4ef8b11d5030aca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24721)

- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L24770)

  Вставьте элемент по index, выделив memory по мере необходимости.

  **Форма вызова [`smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L24770):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_insert(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-311)

  Источник: [liquid.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8642) · [Адаптер LMX: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24758) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cff0817c1690102e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24758)

- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L24753)

  Определите, установлено ли значение (выделенная memory)

  **Форма вызова [`smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L24753):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_isset(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-292)

  Источник: [liquid.h:8634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8634) · [Адаптер LMX: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24735) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24735)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da91c52dcc479ff2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_isset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24735)

- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L31454)

  Умножьте две разреженные матрицы, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Форма вызова [`smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L31454):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_mul(input__x input__y input__z)
  ```

  **Реализация C:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-477)

  Источник: [liquid.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8683) · [Адаптер LMX: audio.lm2:31444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31444) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31444)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5beb434ac33243f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31444)

- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L31428)

  Распечатать разреженную матрицу в компактной форме на стандартный вывод

  **Форма вызова [`smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L31428):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_print(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-164)

  Источник: [liquid.h:8614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8614) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6eb3f640b5efda54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31440)

  Обнулить все элементы и очистить memory

  **Форма вызова [`smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31440):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_reset(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-279)

  Источник: [liquid.h:8631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8631) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eb0a4772bd381253).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31403)

- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L24779)

  Установите значение в матрице в указанной строке и столбце, при необходимости выделив memory.

  **Форма вызова [`smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L24779):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_set(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-414)

  Источник: [liquid.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8660) · [Адаптер LMX: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24758) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3251d28d68f9f2a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24758)

- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L24716)

  Получить размер разреженной матрицы (количество строк и столбцов)

  **Форма вызова [`smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L24716):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_size(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-247)

  Источник: [liquid.h:8620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8620) · [Адаптер LMX: audio.lm2:24706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24706) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24706)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_59834059c01a684d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24706)

- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24701)

  Умножьте разреженную матрицу на вектор

  **Форма вызова [`smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24701):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_vmul(input__q input__x input__y)
  ```

  **Реализация C:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-551)

  Источник: [liquid.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8691) · [Адаптер LMX: audio.lm2:24691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24691) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24691)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e5f89fc45fc3e7f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8700 (liquid_dsp: smatrixf_vmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8700) · [Адаптер LMX: audio.lm2:24691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24691)

- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L31475)

  Обнулить все элементы и сохранить выделенную memory

  **Форма вызова [`smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L31475):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_clear(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-257)

  Источник: [liquid.h:8628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8628) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e69ba1d94ab516d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L33090)

  Создайте \(M \times N\) разреженную матрицу, инициализированную нулями.

  **Форма вызова [`smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L33090):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_create(input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-70)

  Источник: [liquid.h:8597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8597) · [Адаптер LMX: audio.lm2:33082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33082) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:33082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33082)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fd0cd7c49521cf0e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:33082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33082)

- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23274)

  Создайте \(M \times N\) разреженную матрицу, инициализированную в array.

  **Форма вызова [`smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23274):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_create_array(input__x input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-115)

  Источник: [liquid.h:8603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8603) · [Адаптер LMX: audio.lm2:23264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23264) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:23264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23264)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3ca74b94f7684e58).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_create_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:23264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23264)

- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L24824)

  Удалить элемент по index, освободив memory

  **Форма вызова [`smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L24824):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_delete(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-364)

  Источник: [liquid.h:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8652) · [Адаптер LMX: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24814) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b3d96e2feae023c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24814)

- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31481)

  Уничтожить object, освободив всю внутреннюю memory

  **Форма вызова [`smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31481):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_destroy(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-137)

  Источник: [liquid.h:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8611) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7d67baeb7ff6b684).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L31488)

  Инициализировать единичную матрицу; установите для всех диагональных элементов значение 1, для всех остальных — 0. Это делается как с квадратными, так и с неквадратными матрицами.

  **Форма вызова [`smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L31488):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_eye(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-463)

  Источник: [liquid.h:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8679) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4082ed9d59270220).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L24846)

  Получить значение из матрицы в указанной строке и столбце

  **Форма вызова [`smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L24846):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_get(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-444)

  Источник: [liquid.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8671) · [Адаптер LMX: audio.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24836) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24836)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99ceefbb75ec262c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24836)

- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L24863)

  Вставьте элемент по index, выделив memory по мере необходимости.

  **Форма вызова [`smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L24863):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_insert(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-311)

  Источник: [liquid.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8642) · [Адаптер LMX: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24851) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24851)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30f725042406ed90).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24851)

- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L24832)

  Определите, установлено ли значение (выделенная memory)

  **Форма вызова [`smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L24832):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_isset(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-292)

  Источник: [liquid.h:8634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8634) · [Адаптер LMX: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24814) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12334db9bca0662f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_isset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24814)

- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L31520)

  Умножьте две разреженные матрицы, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Форма вызова [`smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L31520):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_mul(input__x input__y input__z)
  ```

  **Реализация C:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-477)

  Источник: [liquid.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8683) · [Адаптер LMX: audio.lm2:31510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31510) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31510)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3e742b0a9a313458).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31510)

- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L31494)

  Распечатать разреженную матрицу в компактной форме на стандартный вывод

  **Форма вызова [`smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L31494):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_print(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-164)

  Источник: [liquid.h:8614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8614) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad96efa4344e1347).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L31506)

  Обнулить все элементы и очистить memory

  **Форма вызова [`smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L31506):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_reset(input__q)
  ```

  **Реализация C:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-279)

  Источник: [liquid.h:8631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8631) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d152273abea0dc6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31469)

- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L24872)

  Установите значение в матрице в указанной строке и столбце, при необходимости выделив memory.

  **Форма вызова [`smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L24872):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_set(input__q input__m input__n input__v)
  ```

  **Реализация C:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-414)

  Источник: [liquid.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8660) · [Адаптер LMX: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24851) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24851)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54814f358358cd53).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24851)

- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L24809)

  Получить размер разреженной матрицы (количество строк и столбцов)

  **Форма вызова [`smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L24809):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_size(input__q input__m input__n)
  ```

  **Реализация C:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-247)

  Источник: [liquid.h:8620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8620) · [Адаптер LMX: audio.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24799) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24799)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9a939ce779f6445).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24799)

- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24794)

  Умножьте разреженную матрицу на вектор

  **Форма вызова [`smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24794):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_vmul(input__q input__x input__y)
  ```

  **Реализация C:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=ru#line-551)

  Источник: [liquid.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8691) · [Адаптер LMX: audio.lm2:24784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24784) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24784)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_536fbb851b9804ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8701 (liquid_dsp: smatrixi_vmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8701) · [Адаптер LMX: audio.lm2:24784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-24784)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
