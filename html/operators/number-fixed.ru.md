# Арифметика с фиксированной точкой

Арифметика с фиксированной точкой — библиотека libfixmath.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `number.fixed`.

В формате Q16.16 одна единица кодируется целым `65536`: значение получается делением кода на `65536`. Для ввода и вывода используйте операции преобразования, а для вычислений — арифметику `fix16`, которая сохраняет этот масштаб.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libfixmath | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L12327) | Знаковая арифметика с фиксированной точкой 16.16. |

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Тригонометрические функции](#purpose-trigonometry)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `value` | Преобразуемое значение; Q16.16 хранит число, умноженное на 65536. |
| `degrees`, `radians` | Угол в указанных единицах, представленный как Q16.16. |
| `buf`, `decimals` | Текстовый буфер и число знаков после точки при форматировании. |

- [`number.fixed\fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12416)

  **Форма вызова [`fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12416):**

  ```lm2
  number.fixed\libfixmath\fix16_deg_to_rad(input_degrees)
  ```

  **Реализация в заголовке:** [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-205) · [LMX adapter: number.lm2:12411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12411)

  Источник: [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-205) · [LMX adapter: number.lm2:12411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12411)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_4ced96fa229099f7).

  <a id="reading-method-capi_4ced96fa229099f7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12348)

  **Форма вызова [`fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12348):**

  ```lm2
  number.fixed\libfixmath\fix16_from_dbl(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-85) · [LMX adapter: number.lm2:12343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12343)

  Источник: [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-85) · [LMX adapter: number.lm2:12343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12343)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0b74335b08296221).

  <a id="reading-method-capi_0b74335b08296221"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12629)

  **Форма вызова [`fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12629):**

  ```lm2
  number.fixed\libfixmath\fix16_from_float(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-76) · [LMX adapter: number.lm2:12624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12624)

  Источник: [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-76) · [LMX adapter: number.lm2:12624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12624)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_cb945eb05321070c).

  <a id="reading-method-capi_cb945eb05321070c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12653)

  function преобразования между fix16_t и float/integer. Они встроены, чтобы позволить compiler оптимизировать постоянные числа.

  **Форма вызова [`fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12653):**

  ```lm2
  number.fixed\libfixmath\fix16_from_int(input_a)
  ```

  <a id="worked-capi_cd4c00569622717f"></a>
  **Пример на LMX · `fix16_from_int`**

  Соберём входные данные для `fix16_from_int` в одном описании метода.

  ```lm2
  ReadFix16FromInt:
      a :int
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_from_int(a)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-57) · [LMX adapter: number.lm2:12646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12646)

  Источник: [fix16.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-54) · [LMX adapter: number.lm2:12646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12646) · [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-57) · [LMX adapter: number.lm2:12646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12646)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_cd4c00569622717f).

  <a id="reading-method-capi_cd4c00569622717f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12338)

  Преобразовать string в значение fix16_t. Игнорирует пробелы в начале и конце. Возвращает fix16_overflow, если значение слишком велико или имеются мусорные символы.

  **Форма вызова [`fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12338):**

  ```lm2
  number.fixed\libfixmath\fix16_from_str(input_buf)
  ```

  **Реализация C:** [fix16_str.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=ru#line-76)

  Источник: [fix16.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-240) · [LMX adapter: number.lm2:12331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12331) · [fix16.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-244) · [LMX adapter: number.lm2:12331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12331)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_98f8c7b426021d21).

  <a id="reading-method-capi_98f8c7b426021d21"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12545)

  **Форма вызова [`fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12545):**

  ```lm2
  number.fixed\libfixmath\fix16_rad_to_deg(input_radians)
  ```

  **Реализация в заголовке:** [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-201) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

  Источник: [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-201) · [LMX adapter: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0b3b143c38652344).

  <a id="reading-method-capi_0b3b143c38652344"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12358)

  **Форма вызова [`fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12358):**

  ```lm2
  number.fixed\libfixmath\fix16_to_dbl(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-59) · [LMX adapter: number.lm2:12353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12353)

  Источник: [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-59) · [LMX adapter: number.lm2:12353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12353)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c269317eb1c9bd72).

  <a id="reading-method-capi_c269317eb1c9bd72"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12367)

  **Форма вызова [`fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12367):**

  ```lm2
  number.fixed\libfixmath\fix16_to_float(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-58) · [LMX adapter: number.lm2:12362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12362)

  Источник: [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-58) · [LMX adapter: number.lm2:12362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12362)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1dd2bf772f44f74d).

  <a id="reading-method-capi_1dd2bf772f44f74d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12376)

  **Форма вызова [`fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12376):**

  ```lm2
  number.fixed\libfixmath\fix16_to_int(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-61) · [LMX adapter: number.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12371)

  Источник: [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-61) · [LMX adapter: number.lm2:12371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_52b512171b319b92).

  <a id="reading-method-capi_52b512171b319b92"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12710)

  Преобразуйте значение fix16_t в string. Требуемая длина buffer для самых больших значений — 13 byte.

  **Форма вызова [`fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12710):**

  ```lm2
  number.fixed\libfixmath\fix16_to_str(input_value input_buf input_decimals)
  ```

  **Реализация C:** [fix16_str.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=ru#line-44)

  Источник: [fix16.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-235) · [LMX adapter: number.lm2:12701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12701) · [fix16.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-238) · [LMX adapter: number.lm2:12701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12701)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1cde697f21d1a5fd).

  <a id="reading-method-capi_1cde697f21d1a5fd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="example-capi_1dd2bf772f44f74d"></a>
### Пример на LMX · `fix16_to_float`

Формат Q16.16 отводит 16 двоичных разрядов под дробную часть. Переведём целую запись 98304 в вещественное значение.

```lm2
DecodeFixed:
    return: float
    run:
        encoded :number.fixed\libfixmath\fix16_t 98304
        return: number.fixed\libfixmath\fix16_to_float(encoded)
```

Деление на 65536 даёт 1,5. Именно это значение вернёт преобразование.

[`fix16_to_float`](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1dd2bf772f44f74d) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L61)

**Практические примеры**

- [Длина вектора в фиксированной точке](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#scenario-more_science_fixed_point_distance)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

**Аргументы:** `x`, `y`, `lo`, `hi` — Значения Q16.16 для сравнения; `lo`/`hi` задают границы clamp.

- [`number.fixed\fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12596)

  **Форма вызова [`fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12596):**

  ```lm2
  number.fixed\libfixmath\fix16_clamp(input_x input_lo input_hi)
  ```

  **Реализация в заголовке:** [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-116) · [LMX adapter: number.lm2:12589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12589)

  Источник: [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-116) · [LMX adapter: number.lm2:12589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12589)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_bfe4e31e1a1a5f32).

  <a id="reading-method-capi_bfe4e31e1a1a5f32"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12606)

  **Форма вызова [`fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12606):**

  ```lm2
  number.fixed\libfixmath\fix16_max(input_x input_y)
  ```

  <a id="worked-capi_f1fe33966d5d494f"></a>
  **Пример на LMX · `fix16_max`**

  Соберём входные данные для `fix16_max` в одном описании метода.

  ```lm2
  ReadFix16Max:
      x :number.fixed\libfixmath\fix16_t
      y :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_max(x y)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-114) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12600)

  Источник: [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-114) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12600)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f1fe33966d5d494f).

  <a id="reading-method-capi_f1fe33966d5d494f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12612)

  **Форма вызова [`fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12612):**

  ```lm2
  number.fixed\libfixmath\fix16_min(input_x input_y)
  ```

  **Реализация в заголовке:** [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-112) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12600)

  Источник: [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-112) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12600)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_b5ca9808dbb2600b).

  <a id="reading-method-capi_b5ca9808dbb2600b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="purpose-arithmetic"></a>
## Арифметика

Обычные и насыщающие варианты различаются обработкой переполнения. При выборе операции учитывайте, нужен ли код переполнения или ограничение результата допустимой границей.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `x`, `y`, `inArg0`, `inArg1` | Операнды `fix16_*` имеют формат Q16.16; результат сохраняет этот формат. |
| `inFract` | Вес `fix16_lerp8/16/32` хранится в 8/16/32 дробных битах. В `fract32_*` это беззнаковая 32-битная доля. |
| `inVal` | В `fract32_smul/usmul` — обычное целое, умножаемое на долю; результат также целый. |
| `in` | В `fix_abs` — исходное знаковое представление; возвращается его беззнаковый модуль. |

- [`number.fixed\fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12557)

  Макрос для определения константных значений fix16_t. Вышеуказанные function нельзя использовать, например. инициализаторы глобальных переменных, и их имена также довольно длинные. Этот макрос полезен для констант, связанных с кодом, например. F16(1.234).

  **Форма вызова [`fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12557):**

  ```lm2
  number.fixed\libfixmath\fix16_abs(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что argument вычисляется несколько раз, и в противном случае его следует использовать только для постоянных значений. Для преобразований во время выполнения используйте приведенные выше function.

  </details>

  **Реализация в заголовке:** [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-106) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  Источник: [fix16.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-95) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549) · [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-106) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f581149da0d44ac4).

  <a id="reading-method-capi_f581149da0d44ac4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12388)

  Вычитание и сложение с обнаружением переполнения. Версии без обнаружения переполнения встроены в заголовок.

  **Форма вызова [`fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12388):**

  ```lm2
  number.fixed\libfixmath\fix16_add(input_a input_b)
  ```

  **Реализация C:** [fix16.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-9)

  **Реализация в заголовке:** [fix16.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-122) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12380)

  Источник: [fix16.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-5) · [fix16.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-127) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12380)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_be05e5e850bf4240).

  <a id="reading-method-capi_be05e5e850bf4240"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12455)

  Делит первое заданное значение fix16_t на второе и возвращает результат.

  **Форма вызова [`fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12455):**

  ```lm2
  number.fixed\libfixmath\fix16_div(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Альтернативная реализация 32-bit fix16_div. Самый быстрый, например. Атмел AVR.
  При этом деление выполняется вручную и поэтому подходит для процессоров, у которых нет аппаратного разделения.

  </details>

  **Реализация C — варианты исходников:** [fix16.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-293) · [fix16.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-379)

  Источник: [fix16.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-374) · [fix16.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-140) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12448)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_472d068a83364174).

  <a id="reading-method-capi_472d068a83364174"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12667)

  **Форма вызова [`fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12667):**

  ```lm2
  number.fixed\libfixmath\fix16_lerp16(input_inArg0 input_inArg1 input_inFract)
  ```

  **Реализация C:** [fix16.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-510)

  Источник: [fix16.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-163) · [LMX adapter: number.lm2:12658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12658)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_55ece7578072760e).

  <a id="reading-method-capi_55ece7578072760e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12681)

  **Форма вызова [`fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12681):**

  ```lm2
  number.fixed\libfixmath\fix16_lerp32(input_inArg0 input_inArg1 input_inFract)
  ```

  **Реализация C:** [fix16.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-518)

  Источник: [fix16.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-164) · [LMX adapter: number.lm2:12672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12672)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_5dcf640c7bc03370).

  <a id="reading-method-capi_5dcf640c7bc03370"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12696)

  Возвращает линейную интерполяцию: (inArg0 * (1 - inFract)) + (inArg1 * inFract)

  **Форма вызова [`fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12696):**

  ```lm2
  number.fixed\libfixmath\fix16_lerp8(input_inArg0 input_inArg1 input_inFract)
  ```

  **Реализация C:** [fix16.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-502)

  Источник: [fix16.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-160) · [LMX adapter: number.lm2:12686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12686) · [fix16.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-162) · [LMX adapter: number.lm2:12686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12686)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_6a73e0cff94b57dd).

  <a id="reading-method-capi_6a73e0cff94b57dd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12619)

  Делит первое заданное значение fix16_t на второе и возвращает результат.

  **Форма вызова [`fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12619):**

  ```lm2
  number.fixed\libfixmath\fix16_mod(input_x input_y)
  ```

  **Реализация C:** [fix16.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-475)

  Источник: [fix16.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-154) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12600) · [fix16.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-156) · [LMX adapter: number.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12600)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_498a72045e026dfe).

  <a id="reading-method-capi_498a72045e026dfe"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12462)

  Умножает два заданных значения fix16_t и возвращает результат.

  **Форма вызова [`fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12462):**

  ```lm2
  number.fixed\libfixmath\fix16_mul(input_inArg0 input_inArg1)
  ```

  **Реализация C — варианты исходников:** [fix16.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-71) · [fix16.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-116) · [fix16.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-177)

  Источник: [fix16.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-136) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12448) · [fix16.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-138) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12448)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_dd1cc40a9a41698c).

  <a id="reading-method-capi_dd1cc40a9a41698c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12395)

  Насыщающая арифметика

  **Форма вызова [`fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12395):**

  ```lm2
  number.fixed\libfixmath\fix16_sadd(input_a input_b)
  ```

  **Реализация C:** [fix16.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-40)

  Источник: [fix16.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-39) · [fix16.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-130) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12380)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_42c3fc7a50803630).

  <a id="reading-method-capi_42c3fc7a50803630"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12469)

  Выполняет насыщенное деление (с защитой от переполнения) первого fix16_t на второе и возвращает результат.

  **Форма вызова [`fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12469):**

  ```lm2
  number.fixed\libfixmath\fix16_sdiv(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обертка вокруг fix16_div для добавления насыщающей арифметики.

  </details>

  **Реализация C:** [fix16.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-459)

  Источник: [fix16.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-458) · [fix16.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-149) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12448)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_3767905c9b5ab296).

  <a id="reading-method-capi_3767905c9b5ab296"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12476)

  Выполняет насыщенное умножение (с защитой от переполнения) двух данных fix16_t и возвращает результат.

  **Форма вызова [`fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12476):**

  ```lm2
  number.fixed\libfixmath\fix16_smul(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обертка вокруг fix16_mul для добавления насыщающей арифметики.

  </details>

  **Реализация C:** [fix16.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-258)

  Источник: [fix16.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-257) · [fix16.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-145) · [LMX adapter: number.lm2:12448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12448)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_18cdc5209b5d00e9).

  <a id="reading-method-capi_18cdc5209b5d00e9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12585)

  Возвращает квадрат заданного fix16_t.

  **Форма вызова [`fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12585):**

  ```lm2
  number.fixed\libfixmath\fix16_sq(input_x)
  ```

  <a id="worked-capi_0516cccff336be1e"></a>
  **Пример на LMX · `fix16_sq`**

  Соберём входные данные для `fix16_sq` в одном описании метода.

  ```lm2
  ReadFix16Sq:
      x :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_sq(x)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-216) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  Источник: [fix16.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-214) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549) · [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-216) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0516cccff336be1e).

  <a id="reading-method-capi_0516cccff336be1e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12401)

  **Форма вызова [`fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12401):**

  ```lm2
  number.fixed\libfixmath\fix16_ssub(input_a input_b)
  ```

  **Реализация C:** [fix16.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-51)

  Источник: [fix16.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-132) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12380)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c0e4bdc947968493).

  <a id="reading-method-capi_c0e4bdc947968493"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12407)

  **Форма вызова [`fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12407):**

  ```lm2
  number.fixed\libfixmath\fix16_sub(input_a input_b)
  ```

  **Реализация C:** [fix16.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-25)

  **Реализация в заголовке:** [fix16.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-123) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12380)

  Источник: [fix16.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-128) · [LMX adapter: number.lm2:12380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12380)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0844185161ffa34f).

  <a id="reading-method-capi_0844185161ffa34f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12536)

  **Форма вызова [`fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12536):**

  ```lm2
  number.fixed\libfixmath\fix_abs(input_in)
  ```

  **Реализация в заголовке:** [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-246) · [LMX adapter: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12531)

  Источник: [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-246) · [LMX adapter: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12531)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1a4383b698cc066d).

  <a id="reading-method-capi_1a4383b698cc066d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12641)

  Инвертирует заданную дробь, меняя местами числитель и знаменатель.

  **Форма вызова [`fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12641):**

  ```lm2
  number.fixed\libfixmath\fract32_invert(input_inFract)
  ```

  **Реализация C:** [fract32.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-27)

  Источник: [fract32.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-24) · [LMX adapter: number.lm2:12634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12634) · [fract32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-26) · [LMX adapter: number.lm2:12634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12634)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_2ba7596543c72b46).

  <a id="reading-method-capi_2ba7596543c72b46"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12725)

  Выполняет насыщенное (с защитой от переполнения) умножение двух заданных дробей и возвращает результат в виде integer со знаком.

  **Форма вызова [`fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12725):**

  ```lm2
  number.fixed\libfixmath\fract32_smul(input_inVal input_inFract)
  ```

  **Реализация C:** [fract32.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-36)

  Источник: [fract32.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-33) · [LMX adapter: number.lm2:12715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12715) · [fract32.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-35) · [LMX adapter: number.lm2:12715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12715)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c700a5e255bdb3df).

  <a id="reading-method-capi_c700a5e255bdb3df"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12740)

  Выполняет unsigned насыщенное умножение (с защитой от переполнения) двух заданных дробей и возвращает результат в виде integer без знака.

  **Форма вызова [`fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12740):**

  ```lm2
  number.fixed\libfixmath\fract32_usmul(input_inVal input_inFract)
  ```

  **Реализация C:** [fract32.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-32)

  Источник: [fract32.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-29) · [LMX adapter: number.lm2:12730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12730) · [fract32.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-31) · [LMX adapter: number.lm2:12730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12730)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_3bb07d635308c741).

  <a id="reading-method-capi_3bb07d635308c741"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

**Аргументы:** `inVal` — Беззнаковое целое для `uint32_log2`; результат — целая часть двоичного логарифма.

- [`number.fixed\uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12763)

  Выполняет unsigned log-base2 для указанного integer без знака и возвращает результат.

  **Форма вызова [`uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12763):**

  ```lm2
  number.fixed\libfixmath\uint32_log2(input_inVal)
  ```

  <a id="worked-capi_f94f26a077d4e61b"></a>
  **Пример на LMX · `uint32_log2`**

  Сверим ответ `uint32_log2` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint32_t number.fixed\libfixmath\uint32_log2(inVal)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [uint32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.c&lang=ru#line-5)

  Источник: [uint32.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=ru#line-15) · [LMX adapter: number.lm2:12757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12757) · [uint32.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=ru#line-17) · [LMX adapter: number.lm2:12757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12757)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f94f26a077d4e61b).

  <a id="reading-method-capi_f94f26a077d4e61b"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `x` — Значение Q16.16; floor/ceil возвращают целое значение, по-прежнему закодированное как Q16.16.

- [`number.fixed\fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12562)

  **Форма вызова [`fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12562):**

  ```lm2
  number.fixed\libfixmath\fix16_ceil(input_x)
  ```

  <a id="worked-capi_5c0074ee8322ff16"></a>
  **Пример на LMX · `fix16_ceil`**

  Соберём входные данные для `fix16_ceil` в одном описании метода.

  ```lm2
  ReadFix16Ceil:
      x :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_ceil(x)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-110) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  Источник: [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-110) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_5c0074ee8322ff16).

  <a id="reading-method-capi_5c0074ee8322ff16"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12567)

  **Форма вызова [`fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12567):**

  ```lm2
  number.fixed\libfixmath\fix16_floor(input_x)
  ```

  **Реализация в заголовке:** [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-108) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  Источник: [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-108) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c3a4ffc35ab3cc8a).

  <a id="reading-method-capi_c3a4ffc35ab3cc8a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `inAngle` | Угол в радианах, представленный как Q16.16. |
| `inValue`, `inX`, `inY` | Аргумент обратной тригонометрической функции либо координаты atan2; результат — радианы в Q16.16. |

- [`number.fixed\fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12486)

  Возвращает арккосинус заданного fix16_t.

  **Форма вызова [`fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12486):**

  ```lm2
  number.fixed\libfixmath\fix16_acos(input_inValue)
  ```

  **Реализация C:** [fix16_trig.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-156)

  Источник: [fix16.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-188) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480) · [fix16.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-190) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_6054a6a29935a63c).

  <a id="reading-method-capi_6054a6a29935a63c"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12492)

  Возвращает арксинус заданного fix16_t.

  **Форма вызова [`fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12492):**

  ```lm2
  number.fixed\libfixmath\fix16_asin(input_inValue)
  ```

  **Реализация C:** [fix16_trig.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-134)

  Источник: [fix16.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-184) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480) · [fix16.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-186) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_30833f9368e6b123).

  <a id="reading-method-capi_30833f9368e6b123"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12498)

  Возвращает арктангенс заданного fix16_t.

  **Форма вызова [`fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12498):**

  ```lm2
  number.fixed\libfixmath\fix16_atan(input_inValue)
  ```

  **Реализация C:** [fix16_trig.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-230)

  Источник: [fix16.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-192) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480) · [fix16.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-194) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_2eb2d97760baedd6).

  <a id="reading-method-capi_2eb2d97760baedd6"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12527)

  Возвращает арктангенс inY/inX..

  **Форма вызова [`fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12527):**

  ```lm2
  number.fixed\libfixmath\fix16_atan2(input_inY input_inX)
  ```

  **Реализация C:** [fix16_trig.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-161)

  Источник: [fix16.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-196) · [LMX adapter: number.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12520) · [fix16.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-198) · [LMX adapter: number.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12520)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_faa89674796e4407).

  <a id="reading-method-capi_faa89674796e4407"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12426)

  Возвращает косинус заданного fix16_t.

  **Форма вызова [`fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12426):**

  ```lm2
  number.fixed\libfixmath\fix16_cos(input_inAngle)
  ```

  <a id="worked-capi_f2280b5d9af141f7"></a>
  **Пример на LMX · `fix16_cos`**

  Соберём входные данные для `fix16_cos` в одном описании метода.

  ```lm2
  ReadFix16Cos:
      inAngle :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_cos(inAngle)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [fix16_trig.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-118)

  Источник: [fix16.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-176) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12420) · [fix16.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-178) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12420)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f2280b5d9af141f7).

  <a id="reading-method-capi_f2280b5d9af141f7"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12432)

  Возвращает синус заданного fix16_t.

  **Форма вызова [`fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12432):**

  ```lm2
  number.fixed\libfixmath\fix16_sin(input_inAngle)
  ```

  **Реализация C:** [fix16_trig.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-56)

  Источник: [fix16.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-172) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12420) · [fix16.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-174) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12420)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_fec4d45ce59e88c5).

  <a id="reading-method-capi_fec4d45ce59e88c5"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12438)

  Возвращает синус заданного fix16_t.

  **Форма вызова [`fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12438):**

  ```lm2
  number.fixed\libfixmath\fix16_sin_parabola(input_inAngle)
  ```

  **Реализация C:** [fix16_trig.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-23)

  Источник: [fix16.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-168) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12420) · [fix16.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-170) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12420)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_e120abc61c965d4c).

  <a id="reading-method-capi_e120abc61c965d4c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.fixed\fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12444)

  Возвращает тангенс заданного fix16_t.

  **Форма вызова [`fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12444):**

  ```lm2
  number.fixed\libfixmath\fix16_tan(input_inAngle)
  ```

  **Реализация C:** [fix16_trig.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-125)

  Источник: [fix16.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-180) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12420) · [fix16.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-182) · [LMX adapter: number.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12420)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_8627d20720866ff6).

  <a id="reading-method-capi_8627d20720866ff6"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

**Аргументы:** `inValue`, `x` — Аргумент exp/log/sqrt в Q16.16; результат имеет тот же формат.

- [`number.fixed\fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12504)

  Возвращает показатель степени (e^) заданного fix16_t.

  **Форма вызова [`fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12504):**

  ```lm2
  number.fixed\libfixmath\fix16_exp(input_inValue)
  ```

  <a id="worked-capi_e5be00fd202178d4"></a>
  **Пример на LMX · `fix16_exp`**

  Соберём входные данные для `fix16_exp` в одном описании метода.

  ```lm2
  ReadFix16Exp:
      inValue :number.fixed\libfixmath\fix16_t
      return: number.fixed\libfixmath\fix16_t
      run:
          return: number.fixed\libfixmath\fix16_exp(inValue)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [fix16_exp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-17)

  Источник: [fix16.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-219) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480) · [fix16.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-221) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_e5be00fd202178d4).

  <a id="reading-method-capi_e5be00fd202178d4"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12510)

  Возвращает натуральный логарифм заданного значения fix16_t.

  **Форма вызова [`fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12510):**

  ```lm2
  number.fixed\libfixmath\fix16_log(input_inValue)
  ```

  **Реализация C:** [fix16_exp.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-73)

  Источник: [fix16.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-223) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480) · [fix16.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-225) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_bd92956fb2a056d2).

  <a id="reading-method-capi_bd92956fb2a056d2"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12573)

  Возвращает базовый логарифм 2 заданного fix16_t.

  **Форма вызова [`fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12573):**

  ```lm2
  number.fixed\libfixmath\fix16_log2(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет базу журнала входных данных 2.
  Обратите внимание, что отрицательные входные данные недействительны! (вернёт fix16_overflow, поскольку исключений нет)

  т. е. 2 к выходной мощности = входной.
  Это эквивалентно function log или ln, за исключением того, что вместо базы 10 или базы e используется база 2.
  Это полезно, поскольку подобные двоичные вещи легко вычисляются двоичными устройствами, такими как современные микропроцессоры.

  Это можно использовать как вспомогательную function для вычисления степеней с нецелыми степенями и/или основаниями.

  </details>

  **Реализация C:** [fix16_exp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-177)

  Источник: [fix16_exp.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-167) · [fix16.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-227) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_ea6f20bd7953971d).

  <a id="reading-method-capi_ea6f20bd7953971d"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12579)

  Возвращает насыщенный логарифм 2 по основанию заданного fix16_t.

  **Форма вызова [`fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12579):**

  ```lm2
  number.fixed\libfixmath\fix16_slog2(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это оболочка для fix16_log2, реализующая арифметику насыщения.

  </details>

  **Реализация C:** [fix16_exp.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-204)

  Источник: [fix16_exp.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-201) · [fix16.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-231) · [LMX adapter: number.lm2:12549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12549)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_5ead741d9d33ef88).

  <a id="reading-method-capi_5ead741d9d33ef88"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.fixed\fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12516)

  Возвращает квадратный корень из заданного значения fix16_t.

  **Форма вызова [`fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12516):**

  ```lm2
  number.fixed\libfixmath\fix16_sqrt(input_inValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм квадратного корня напрямую взят из http://en.wikipedia.org/wiki/Methods_of_computing_square_roots#Binary_numeral_system_.28base_2.29. Важным отличием является то, что он разделен на две части, чтобы использовать только 32-битовые операции.

  Обратите внимание, что для отрицательных чисел мы возвращаем -sqrt(-inValue).
  Не уверен, что кто-то полагается на такое поведение, но пока не собираюсь его нарушать. В целом это не сильно замедляет код.

  </details>

  **Реализация C:** [fix16_sqrt.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=ru#line-12)

  Источник: [fix16_sqrt.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=ru#line-3) · [fix16.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-210) · [LMX adapter: number.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12480)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_160cee2b171c190d).

  <a id="reading-method-capi_160cee2b171c190d"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

  <a id="scenario-more_science_fixed_point_distance"></a>
  **Длина вектора в фиксированной точке**

  Вектор с координатами 3 и 4 хранится в формате Q16.16: целая часть и дробная часть занимают по 16 бит. Вычислим квадрат длины и его квадратный корень.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/number.lm2"

  FixedPointDistance:
      return: int
      run:
          number.fixed\libfixmath\fix16_t:
              x := number.fixed\fix16_from_int(3)
              y := number.fixed\fix16_from_int(4)
              squared := number.fixed\fix16_add(number.fixed\fix16_mul(x x) number.fixed\fix16_mul(y y))
              length := number.fixed\fix16_sqrt(squared)
          standard.assert(number.fixed\fix16_to_float(length) = 5.0)
          standard.puts("Q16.16 vector length = 5")
          return: 0
  ```

  Получаем длину 5 точно для этих входов. Внутри расчёта используются операции фиксированной точки; преобразование в float нужно только для проверки результата.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.lm3&lang=ru&ref=main#line-1)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `inNumerator`, `inDenominator` — Беззнаковые числитель и знаменатель; `fract32_create` кодирует их отношение как 32-битную дробную долю.

- [`number.fixed\fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12753)

  Создает дробь, используя integer без знака.

  **Результат:** дробь, используя заданные числитель и знаменатель

  **Форма вызова [`fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12753):**

  ```lm2
  number.fixed\libfixmath\fract32_create(input_inNumerator input_inDenominator)
  ```

  <a id="worked-capi_618bdcb3cef9e74d"></a>
  **Пример на LMX · `fract32_create`**

  Соберём входные данные для `fract32_create` в одном описании метода.

  ```lm2
  ReadFract32Create:
      uint32_t: inNumerator inDenominator
      return: number.fixed\libfixmath\fract32_t
      run:
          return: number.fixed\libfixmath\fract32_create(inNumerator inDenominator)
  ```

  При вызове `run` получим значение типа `fract32_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [fract32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-5)

  Источник: [fract32.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-17) · [LMX adapter: number.lm2:12745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12745) · [fract32.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-22) · [LMX adapter: number.lm2:12745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12745)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_618bdcb3cef9e74d).

  <a id="reading-method-capi_618bdcb3cef9e74d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
