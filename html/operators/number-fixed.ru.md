# Арифметика с фиксированной точкой

Арифметика с фиксированной точкой — библиотека libfixmath.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\fixed`.

В формате Q16.16 одна единица кодируется целым `65536`: значение получается делением кода на `65536`. Для ввода и вывода используйте операции преобразования, а для вычислений — арифметику `fix16`, которая сохраняет этот масштаб.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libfixmath | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L12184) | Знаковая арифметика с фиксированной точкой 16.16. |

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

- [`number\fixed\fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12283)

  **Форма вызова [`fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12283):**

  ```lm2
  number\fixed\libfixmath\fix16_deg_to_rad(input_degrees)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-205)

  Источник: [fix16.h:205](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_4ced96fa229099f7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_deg_to_rad](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L205)

- [`number\fixed\fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12204)

  **Форма вызова [`fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12204):**

  ```lm2
  number\fixed\libfixmath\fix16_from_dbl(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-85)

  Источник: [fix16.h:85](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0b74335b08296221).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_from_dbl](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L85)

- [`number\fixed\fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12501)

  **Форма вызова [`fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12501):**

  ```lm2
  number\fixed\libfixmath\fix16_from_float(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-76)

  Источник: [fix16.h:76](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_cb945eb05321070c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_from_float](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L76)

- [`number\fixed\fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12534)

  function преобразования между fix16_t и float/integer. Они встроены, чтобы позволить compiler оптимизировать постоянные числа.

  **Форма вызова [`fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12534):**

  ```lm2
  number\fixed\libfixmath\fix16_from_int(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-57)

  Источник: [fix16.h:54](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L54) · [fix16.h:57](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_cd4c00569622717f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_from_int](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L57)

- [`number\fixed\fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12194)

  Преобразовать string в значение fix16_t. Игнорирует пробелы в начале и конце. Возвращает fix16_overflow, если значение слишком велико или имеются мусорные символы.

  **Форма вызова [`fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12194):**

  ```lm2
  number\fixed\libfixmath\fix16_from_str(input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_str.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=ru#line-76)

  Источник: [fix16.h:240](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L240) · [fix16.h:244](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_98f8c7b426021d21).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_from_str](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L244)

- [`number\fixed\fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12414)

  **Форма вызова [`fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12414):**

  ```lm2
  number\fixed\libfixmath\fix16_rad_to_deg(input_radians)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-201)

  Источник: [fix16.h:201](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0b3b143c38652344).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_rad_to_deg](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L201)

- [`number\fixed\fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12224)

  **Форма вызова [`fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12224):**

  ```lm2
  number\fixed\libfixmath\fix16_to_dbl(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-59)

  Источник: [fix16.h:59](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c269317eb1c9bd72).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_to_dbl](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L59)

- [`number\fixed\fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12233)

  **Форма вызова [`fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12233):**

  ```lm2
  number\fixed\libfixmath\fix16_to_float(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-58)

  Источник: [fix16.h:58](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1dd2bf772f44f74d).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_to_float](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L58)

- [`number\fixed\fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12242)

  **Форма вызова [`fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12242):**

  ```lm2
  number\fixed\libfixmath\fix16_to_int(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-61)

  Источник: [fix16.h:61](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_52b512171b319b92).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_to_int](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L61)

- [`number\fixed\fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12591)

  Преобразуйте значение fix16_t в string. Требуемая длина buffer для самых больших значений — 13 byte.

  **Форма вызова [`fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12591):**

  ```lm2
  number\fixed\libfixmath\fix16_to_str(input_value input_buf input_decimals)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_str.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=ru#line-44)

  Источник: [fix16.h:235](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L235) · [fix16.h:238](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1cde697f21d1a5fd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_to_str](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L238)

<a id="example-capi_1dd2bf772f44f74d"></a>
### Шаблон вызова: `number\fixed\fix16_to_float`

Преобразование кода 98304 в точно представимое float 1.5.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        number\fixed\libfixmath\fix16_t: a
        return: float
        run:
            return: number\fixed\fix16_to_float(a)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | `98304` — An admitted fix16_t with raw signed int32_t value 98304, representing 1.5. |

Условия этого примера:

- Use fix16_t from the pinned native header; its value uses signed Q16.16 representation.

Проверка ожидает нативный результат: `1.5`.

[Пример LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L48) · [Проверка LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L61)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

**Аргументы:** `x`, `y`, `lo`, `hi` — Значения Q16.16 для сравнения; `lo`/`hi` задают границы clamp.

- [`number\fixed\fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12467)

  **Форма вызова [`fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12467):**

  ```lm2
  number\fixed\libfixmath\fix16_clamp(input_x input_lo input_hi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-116)

  Источник: [fix16.h:116](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_bfe4e31e1a1a5f32).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_clamp](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L116)

- [`number\fixed\fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12478)

  **Форма вызова [`fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12478):**

  ```lm2
  number\fixed\libfixmath\fix16_max(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-114)

  Источник: [fix16.h:114](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f1fe33966d5d494f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_max](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L114)

- [`number\fixed\fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12484)

  **Форма вызова [`fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12484):**

  ```lm2
  number\fixed\libfixmath\fix16_min(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-112)

  Источник: [fix16.h:112](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_b5ca9808dbb2600b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_min](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L112)

<a id="purpose-arithmetic"></a>
## Арифметика

Обычные и насыщающие варианты различаются обработкой переполнения. При выборе операции учитывайте, нужен ли код переполнения или ограничение результата допустимой границей.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `x`, `y`, `inArg0`, `inArg1` | Операнды `fix16_*` имеют формат Q16.16; результат сохраняет этот формат. |
| `inFract` | Вес `fix16_lerp8/16/32` хранится в 8/16/32 дробных битах. В `fract32_*` это беззнаковая 32-битная доля. |
| `inVal` | В `fract32_smul/usmul` — обычное целое, умножаемое на долю; результат также целый. |
| `in` | В `fix_abs` — исходное знаковое представление; возвращается его беззнаковый модуль. |

- [`number\fixed\fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12426)

  Макрос для определения константных значений fix16_t. Вышеуказанные function нельзя использовать, например. инициализаторы глобальных переменных, и их имена также довольно длинные. Этот макрос полезен для констант, связанных с кодом, например. F16(1.234).

  **Форма вызова [`fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12426):**

  ```lm2
  number\fixed\libfixmath\fix16_abs(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-106)

  Источник: [fix16.h:95](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L95) · [fix16.h:106](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f581149da0d44ac4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_abs](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L106)

- [`number\fixed\fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12255)

  Вычитание и сложение с обнаружением переполнения. Версии без обнаружения переполнения встроены в заголовок.

  **Форма вызова [`fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12255):**

  ```lm2
  number\fixed\libfixmath\fix16_add(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-9)

  **Реализация в заголовке:** [fix16.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-122)

  Источник: [fix16.c:5](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L5) · [fix16.h:127](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_be05e5e850bf4240).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_add](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L127)

- [`number\fixed\fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12323)

  Делит первое заданное значение fix16_t на второе и возвращает результат.

  **Форма вызова [`fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12323):**

  ```lm2
  number\fixed\libfixmath\fix16_div(input_inArg0 input_inArg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fix16.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-293) · [fix16.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-379)

  Источник: [fix16.c:374](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L374) · [fix16.h:140](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_472d068a83364174).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_div](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L142)

- [`number\fixed\fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12548)

  **Форма вызова [`fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12548):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp16(input_inArg0 input_inArg1 input_inFract)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-510)

  Источник: [fix16.h:163](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_55ece7578072760e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_lerp16](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L163)

- [`number\fixed\fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12562)

  **Форма вызова [`fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12562):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp32(input_inArg0 input_inArg1 input_inFract)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-518)

  Источник: [fix16.h:164](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_5dcf640c7bc03370).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_lerp32](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L164)

- [`number\fixed\fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12577)

  Возвращает линейную интерполяцию: (inArg0 * (1 - inFract)) + (inArg1 * inFract)

  **Форма вызова [`fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12577):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp8(input_inArg0 input_inArg1 input_inFract)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-502)

  Источник: [fix16.h:160](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L160) · [fix16.h:162](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_6a73e0cff94b57dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_lerp8](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L162)

- [`number\fixed\fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12491)

  Делит первое заданное значение fix16_t на второе и возвращает результат.

  **Форма вызова [`fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12491):**

  ```lm2
  number\fixed\libfixmath\fix16_mod(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-475)

  Источник: [fix16.h:154](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L154) · [fix16.h:156](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_498a72045e026dfe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_mod](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L156)

- [`number\fixed\fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12330)

  Умножает два заданных значения fix16_t и возвращает результат.

  **Форма вызова [`fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12330):**

  ```lm2
  number\fixed\libfixmath\fix16_mul(input_inArg0 input_inArg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fix16.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-71) · [fix16.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-116) · [fix16.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-177)

  Источник: [fix16.h:136](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L136) · [fix16.h:138](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_dd1cc40a9a41698c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_mul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L138)

- [`number\fixed\fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12262)

  Насыщающая арифметика

  **Форма вызова [`fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12262):**

  ```lm2
  number\fixed\libfixmath\fix16_sadd(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-40)

  Источник: [fix16.c:39](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L39) · [fix16.h:130](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_42c3fc7a50803630).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sadd](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L131)

- [`number\fixed\fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12337)

  Выполняет насыщенное деление (с защитой от переполнения) первого fix16_t на второе и возвращает результат.

  **Форма вызова [`fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12337):**

  ```lm2
  number\fixed\libfixmath\fix16_sdiv(input_inArg0 input_inArg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-459)

  Источник: [fix16.c:458](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L458) · [fix16.h:149](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_3767905c9b5ab296).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sdiv](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L151)

- [`number\fixed\fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12344)

  Выполняет насыщенное умножение (с защитой от переполнения) двух данных fix16_t и возвращает результат.

  **Форма вызова [`fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12344):**

  ```lm2
  number\fixed\libfixmath\fix16_smul(input_inArg0 input_inArg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-258)

  Источник: [fix16.c:257](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L257) · [fix16.h:145](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_18cdc5209b5d00e9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_smul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L147)

- [`number\fixed\fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12454)

  Возвращает квадрат заданного fix16_t.

  **Форма вызова [`fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12454):**

  ```lm2
  number\fixed\libfixmath\fix16_sq(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-216)

  Источник: [fix16.h:214](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L214) · [fix16.h:216](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0516cccff336be1e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sq](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L216)

- [`number\fixed\fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12268)

  **Форма вызова [`fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12268):**

  ```lm2
  number\fixed\libfixmath\fix16_ssub(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-51)

  Источник: [fix16.h:132](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c0e4bdc947968493).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_ssub](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L132)

- [`number\fixed\fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12274)

  **Форма вызова [`fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12274):**

  ```lm2
  number\fixed\libfixmath\fix16_sub(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-25)

  **Реализация в заголовке:** [fix16.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-123)

  Источник: [fix16.h:128](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0844185161ffa34f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sub](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L128)

- [`number\fixed\fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12405)

  **Форма вызова [`fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12405):**

  ```lm2
  number\fixed\libfixmath\fix_abs(input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-246)

  Источник: [fix16.h:246](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1a4383b698cc066d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix_abs](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L246)

- [`number\fixed\fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12522)

  Инвертирует заданную дробь, меняя местами числитель и знаменатель.

  **Форма вызова [`fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12522):**

  ```lm2
  number\fixed\libfixmath\fract32_invert(input_inFract)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fract32.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-27)

  Источник: [fract32.h:24](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L24) · [fract32.h:26](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_2ba7596543c72b46).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fract32_invert](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L26)

- [`number\fixed\fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12605)

  Выполняет насыщенное (с защитой от переполнения) умножение двух заданных дробей и возвращает результат в виде integer со знаком.

  **Форма вызова [`fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12605):**

  ```lm2
  number\fixed\libfixmath\fract32_smul(input_inVal input_inFract)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fract32.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-36)

  Источник: [fract32.h:33](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L33) · [fract32.h:35](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c700a5e255bdb3df).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fract32_smul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L35)

- [`number\fixed\fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12619)

  Выполняет unsigned насыщенное умножение (с защитой от переполнения) двух заданных дробей и возвращает результат в виде integer без знака.

  **Форма вызова [`fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12619):**

  ```lm2
  number\fixed\libfixmath\fract32_usmul(input_inVal input_inFract)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fract32.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-32)

  Источник: [fract32.h:29](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L29) · [fract32.h:31](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_3bb07d635308c741).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fract32_usmul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L31)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

**Аргументы:** `inVal` — Беззнаковое целое для `uint32_log2`; результат — целая часть двоичного логарифма.

- [`number\fixed\uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12643)

  Выполняет unsigned log-base2 для указанного integer без знака и возвращает результат.

  **Форма вызова [`uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12643):**

  ```lm2
  number\fixed\libfixmath\uint32_log2(input_inVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [uint32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.c&lang=ru#line-5)

  Источник: [uint32.h:15](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L15) · [uint32.h:17](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f94f26a077d4e61b).

  **По теме:** [DevDocs: log2 (связанная операция C)](https://devdocs.io/c/numeric/math/log2) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: uint32_log2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L17)

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `x` — Значение Q16.16; floor/ceil возвращают целое значение, по-прежнему закодированное как Q16.16.

- [`number\fixed\fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12431)

  **Форма вызова [`fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12431):**

  ```lm2
  number\fixed\libfixmath\fix16_ceil(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-110)

  Источник: [fix16.h:110](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_5c0074ee8322ff16).

  **По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_ceil](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L110)

- [`number\fixed\fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12436)

  **Форма вызова [`fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12436):**

  ```lm2
  number\fixed\libfixmath\fix16_floor(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-108)

  Источник: [fix16.h:108](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c3a4ffc35ab3cc8a).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_floor](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L108)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `inAngle` | Угол в радианах, представленный как Q16.16. |
| `inValue`, `inX`, `inY` | Аргумент обратной тригонометрической функции либо координаты atan2; результат — радианы в Q16.16. |

- [`number\fixed\fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12354)

  Возвращает арккосинус заданного fix16_t.

  **Форма вызова [`fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12354):**

  ```lm2
  number\fixed\libfixmath\fix16_acos(input_inValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_trig.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-156)

  Источник: [fix16.h:188](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L188) · [fix16.h:190](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_6054a6a29935a63c).

  **По теме:** [DevDocs: acos (связанная операция C)](https://devdocs.io/c/numeric/math/acos) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_acos](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L190)

- [`number\fixed\fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12360)

  Возвращает арксинус заданного fix16_t.

  **Форма вызова [`fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12360):**

  ```lm2
  number\fixed\libfixmath\fix16_asin(input_inValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_trig.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-134)

  Источник: [fix16.h:184](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L184) · [fix16.h:186](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_30833f9368e6b123).

  **По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_asin](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L186)

- [`number\fixed\fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12366)

  Возвращает арктангенс заданного fix16_t.

  **Форма вызова [`fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12366):**

  ```lm2
  number\fixed\libfixmath\fix16_atan(input_inValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_trig.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-230)

  Источник: [fix16.h:192](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L192) · [fix16.h:194](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_2eb2d97760baedd6).

  **По теме:** [DevDocs: atan (связанная операция C)](https://devdocs.io/c/numeric/math/atan) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_atan](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L194)

- [`number\fixed\fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12396)

  Возвращает арктангенс inY/inX..

  **Форма вызова [`fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12396):**

  ```lm2
  number\fixed\libfixmath\fix16_atan2(input_inY input_inX)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_trig.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-161)

  Источник: [fix16.h:196](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L196) · [fix16.h:198](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_faa89674796e4407).

  **По теме:** [DevDocs: atan2 (связанная операция C)](https://devdocs.io/c/numeric/math/atan2) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_atan2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L198)

- [`number\fixed\fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12293)

  Возвращает косинус заданного fix16_t.

  **Форма вызова [`fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12293):**

  ```lm2
  number\fixed\libfixmath\fix16_cos(input_inAngle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_trig.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-118)

  Источник: [fix16.h:176](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L176) · [fix16.h:178](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f2280b5d9af141f7).

  **По теме:** [DevDocs: cos (связанная операция C)](https://devdocs.io/c/numeric/math/cos) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_cos](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L178)

- [`number\fixed\fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12299)

  Возвращает синус заданного fix16_t.

  **Форма вызова [`fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12299):**

  ```lm2
  number\fixed\libfixmath\fix16_sin(input_inAngle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_trig.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-56)

  Источник: [fix16.h:172](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L172) · [fix16.h:174](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_fec4d45ce59e88c5).

  **По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sin](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L174)

- [`number\fixed\fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12305)

  Возвращает синус заданного fix16_t.

  **Форма вызова [`fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12305):**

  ```lm2
  number\fixed\libfixmath\fix16_sin_parabola(input_inAngle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_trig.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-23)

  Источник: [fix16.h:168](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L168) · [fix16.h:170](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_e120abc61c965d4c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sin_parabola](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L170)

- [`number\fixed\fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12311)

  Возвращает тангенс заданного fix16_t.

  **Форма вызова [`fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12311):**

  ```lm2
  number\fixed\libfixmath\fix16_tan(input_inAngle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_trig.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-125)

  Источник: [fix16.h:180](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L180) · [fix16.h:182](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_8627d20720866ff6).

  **По теме:** [DevDocs: tan (связанная операция C)](https://devdocs.io/c/numeric/math/tan) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_tan](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L182)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

**Аргументы:** `inValue`, `x` — Аргумент exp/log/sqrt в Q16.16; результат имеет тот же формат.

- [`number\fixed\fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12372)

  Возвращает показатель степени (e^) заданного fix16_t.

  **Форма вызова [`fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12372):**

  ```lm2
  number\fixed\libfixmath\fix16_exp(input_inValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_exp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-17)

  Источник: [fix16.h:219](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L219) · [fix16.h:221](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_e5be00fd202178d4).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_exp](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L221)

- [`number\fixed\fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12378)

  Возвращает натуральный логарифм заданного значения fix16_t.

  **Форма вызова [`fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12378):**

  ```lm2
  number\fixed\libfixmath\fix16_log(input_inValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_exp.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-73)

  Источник: [fix16.h:223](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L223) · [fix16.h:225](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_bd92956fb2a056d2).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_log](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L225)

- [`number\fixed\fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12442)

  Возвращает базовый логарифм 2 заданного fix16_t.

  **Форма вызова [`fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12442):**

  ```lm2
  number\fixed\libfixmath\fix16_log2(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_exp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-177)

  Источник: [fix16_exp.c:167](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_exp.c#L167) · [fix16.h:227](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_ea6f20bd7953971d).

  **По теме:** [DevDocs: log2 (связанная операция C)](https://devdocs.io/c/numeric/math/log2) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_log2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L229)

- [`number\fixed\fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12448)

  Возвращает насыщенный логарифм 2 по основанию заданного fix16_t.

  **Форма вызова [`fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12448):**

  ```lm2
  number\fixed\libfixmath\fix16_slog2(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_exp.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-204)

  Источник: [fix16_exp.c:201](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_exp.c#L201) · [fix16.h:231](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_5ead741d9d33ef88).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_slog2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L233)

- [`number\fixed\fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12384)

  Возвращает квадратный корень из заданного значения fix16_t.

  **Форма вызова [`fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12384):**

  ```lm2
  number\fixed\libfixmath\fix16_sqrt(input_inValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fix16_sqrt.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=ru#line-12)

  Источник: [fix16_sqrt.c:3](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_sqrt.c#L3) · [fix16.h:210](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_160cee2b171c190d).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fix16_sqrt](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L212)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `inNumerator`, `inDenominator` — Беззнаковые числитель и знаменатель; `fract32_create` кодирует их отношение как 32-битную дробную долю.

- [`number\fixed\fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12633)

  Создает дробь, используя integer без знака.

  **Результат:** дробь, используя заданные числитель и знаменатель

  **Форма вызова [`fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12633):**

  ```lm2
  number\fixed\libfixmath\fract32_create(input_inNumerator input_inDenominator)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fract32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-5)

  Источник: [fract32.h:17](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L17) · [fract32.h:22](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_618bdcb3cef9e74d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: libfixmath: fract32_create](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L22)

[Все группы операторов](../operators.ru.md)
