# Математические операторы

Математические операторы — библиотеки Cephes, Embedded Artistry libc, SDL 3 и stb.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math`.

Скалярные функции принимают числа; операции над последовательностями сводят несколько значений к результату. Матричные и поэлементные формы языка собраны в последнем разделе; отдельные матричные методы — в линейной алгебре.

[Базовые математические операторы](#base-operators).

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Cephes | [Справка](../../docs/core_catalog/bindings/base_cephes.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_cephes.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L22) | Элементарные и специальные математические функции, вероятностные распределения. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L39718) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L1294) | Строки, память и переносимые операции стандартной библиотеки. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L37448) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Обёртка `sqrt`: проверка аргумента и обработка `NumericDomain`](../../docs/core_catalog/core/wrapper_examples.lm2#L6)

### Проверка аргумента в обёртке

Обёртка проверяет аргумент перед нативным вызовом. Описание `return` находится рядом с параметром `value`, а обработчик `NumericDomain` — у вызывающего метода. `SqrtExampleClient\run()` возвращает `3.0`.

```lmx
L2:
    include: "<math.h>"

mathExample:
    sqrtContext:
        double: value
        return: double
        sqrt:
            throws: NumericDomain
            if: value < 0
                throw: NumericDomain()
            L2:
                return: c.sqrt(value)
    ---
    @: sqrt := @sqrtContext\sqrt

SqrtExampleClient:
    return: double
    run:
        return: mathExample\@\sqrt(9.0)
        catch:
            NumericDomain:
                return: -1.0
```

## Связанные группы

- [Фильтры](math-filter.ru.md) — `math\filter`.
- [Аппроксимация](math-fit.ru.md) — `math\fit`.
- [Численное интегрирование](math-integrate.ru.md) — `math\integrate`.
- [Линейная алгебра](math-linear.ru.md) — `math\linear`.
- [Дифференциальные уравнения](math-ode.ru.md) — `math\ode`.
- [Оптимизация](math-optimize.ru.md) — `math\optimize`.
- [Сплайны](math-spline.ru.md) — `math\spline`.
- [Преобразования сигналов](math-transform.ru.md) — `math\transform`.

## Стандартные методы

| Метод | Форма | Действие |
| --- | --- | --- |
| [`math\argMax`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L90) | `argMax(items)` | Вернуть индекс первого максимального значения, считая с нуля. |
| [`math\argMin`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L82) | `argMin(items)` | Вернуть индекс первого минимального значения, считая с нуля. |
| [`math\clamp`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L141) | `clamp(value, lower, upper)` | Ограничить значение включительным интервалом; обратные границы дают NumericDomain. |
| [`math\divMod`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L187) | `divMod(dividend, divisor)` | Вернуть точное целочисленное частное с округлением вниз и остаток со знаком делителя. |
| [`math\extrema`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L98) | `extrema(items)` | Вернуть пару исходных минимального и максимального значений. |
| [`math\gcd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L159) | `gcd(first, second)` | Вычислить точный неотрицательный наибольший общий делитель; для двух нулей результат 0. |
| [`math\lcm`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L174) | `lcm(first, second)` | Вычислить точное неотрицательное наименьшее общее кратное; нулевой вход даёт 0. |
| [`math\max`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L124) | `max(first, second)` | Выбрать большее из двух значений; при равенстве сохранить первое. |
| [`math\maximum`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L74) | `maximum(items)` | Вернуть первое максимальное значение; пустой источник даёт SequenceSize. |
| [`math\min`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L117) | `min(first, second)` | Выбрать меньшее из двух значений; при равенстве сохранить первое. |
| [`math\minMax`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L131) | `minMax(first, second)` | Вернуть два исходных значения в неубывающем порядке. |
| [`math\minimum`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L66) | `minimum(items)` | Вернуть первое минимальное значение; пустой источник даёт SequenceSize. |
| [`math\product`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L38) | `product(items, initial)` | Перемножить числовые элементы с начальной записью `initial`. По умолчанию `initial` — `(1 record)`, указатель на `{int 1}`; см. [`call\record`](call.ru.md). |
| [`math\sign`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L150) | `sign(value)` | Вернуть int -1, 0 или 1 по знаку упорядоченного числового значения. |
| [`math\sum`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L30) | `sum(items, initial)` | Сложить числовые элементы с начальной записью `initial`. По умолчанию `initial` — `(0 record)`, указатель на `{int 0}`; см. [`call\record`](call.ru.md). |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Тригонометрические функции](#purpose-trigonometry)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Комплексная арифметика](#purpose-complex)
- [Вычисление полиномов](#purpose-polynomials)
- [Случайные числа и распределения](#purpose-random)
- [Процедурный шум](#purpose-noise)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование

**Аргументы:** `v`, `x` — Порядок `v` и вещественный аргумент `x` функции Struve.

- [`math\struve`](../../docs/core_catalog/bindings/math.lm2#L238)

  **Форма вызова [`lmx_cephes_struve`](../../docs/core_catalog/bindings/math.lm2#L238):**

  ```lm2
  math\cephes\struve(input_v input_x)
  ```

  <a id="worked-capi_e6aa6da07e327a33"></a>
  **Пример на LMX · `lmx_cephes_struve`**

  Измерим отклонение результата `struve` от опорного значения `reference`.

  ```lm2
  double: observed := math\cephes\struve(v x)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [struve.c:217 (struve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=ru#line-217)

  Источник: [lmx_cephes.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-225) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e6aa6da07e327a33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

Сравнение выбирает порядок значений, а классификация определяет свойства числа: знак, конечность или специальное значение. Результат классификации используется как условие дальнейшего вычисления.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Число для проверки конечности, NaN или знака. В `copysign` из `x` берётся модуль. |
| `y` | В `copysign` из `y` берётся знак результата. |

- [`math\copysign`](../../docs/core_catalog/bindings/math.lm2#L37631)

  Скопируйте знак одного значения с плавающей запятой в другое.

  **Результат:** значение с плавающей запятой со знаком y и величиной x.

  **Форма вызова [`SDL_copysign`](../../docs/core_catalog/bindings/math.lm2#L37631):**

  ```lm2
  math\sdl\copysign(input_x input_y)
  ```

  <a id="worked-capi_ed9461aaa7f3b238"></a>
  **Пример на LMX · `SDL_copysign`**

  Скорость равна 4,5 м/с, а направление движения задано отрицательным числом.

  ```lm2
  DirectedSpeed:
      return: double
      run:
          double: speed := 4.5
          double: direction := -1.0
          return: math\sdl\copysign(speed direction)
  ```

  Проекция скорости на ось равна −4,5 м/с.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение копиподписи заключается в том, что ``copysign(x, y) = abs(x) * sign(y)``.

  Домен: `-INF <= x <= INF`, ``-INF <= y <= f``

  Диапазон: `-INF <= z <= INF`

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_copysignf для чисел с плавающей запятой single precision.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_copysignf
  са: SDL_fabs

  </details>

  **Реализация C:** [SDL_stdlib.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-137)

  Источник: [SDL_stdinc.h:4807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4807) · [Адаптер LMX: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37622) · [SDL_stdinc.h:4831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4831) · [Адаптер LMX: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed9461aaa7f3b238).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_copysign](https://wiki.libsdl.org/SDL3/SDL_copysign) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\copysignf`](../../docs/core_catalog/bindings/math.lm2#L37813)

  Скопируйте знак одного значения с плавающей запятой в другое.

  **Результат:** значение с плавающей запятой со знаком y и величиной x.

  **Форма вызова [`SDL_copysignf`](../../docs/core_catalog/bindings/math.lm2#L37813):**

  ```lm2
  math\sdl\copysignf(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение копиподписи заключается в том, что ``copysign(x, y) = abs(x) * sign(y)``.

  Домен: `-INF <= x <= INF`, ``-INF <= y <= f``

  Диапазон: `-INF <= z <= INF`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_copysign для чисел с плавающей запятой double.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_copysign
  са: SDL_fabsf

  </details>

  **Реализация C:** [SDL_stdlib.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-148)

  Источник: [SDL_stdinc.h:4833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4833) · [Адаптер LMX: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37804) · [SDL_stdinc.h:4857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4857) · [Адаптер LMX: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1034248652ff335d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_copysignf](https://wiki.libsdl.org/SDL3/SDL_copysignf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isinf`](../../docs/core_catalog/bindings/math.lm2#L37600)

  Возвращает значение, равное бесконечности.

  **Результат:** ненулевое значение, если значение равно бесконечности, и 0 в противном случае.

  **Форма вызова [`SDL_isinf`](../../docs/core_catalog/bindings/math.lm2#L37600):**

  ```lm2
  math\sdl\isinf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_isinff

  </details>

  **Реализация C:** [SDL_stdlib.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-269)

  Источник: [SDL_stdinc.h:5195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5195) · [Адаптер LMX: math.lm2:37593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37593) · [SDL_stdinc.h:5207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5207) · [Адаптер LMX: math.lm2:37593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afb5d42bf1013bce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isinf](https://wiki.libsdl.org/SDL3/SDL_isinf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isinff`](../../docs/core_catalog/bindings/math.lm2#L37782)

  Возвращает значение, равное бесконечности.

  **Результат:** ненулевое значение, если значение равно бесконечности, и 0 в противном случае.

  **Форма вызова [`SDL_isinff`](../../docs/core_catalog/bindings/math.lm2#L37782):**

  ```lm2
  math\sdl\isinff(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_isinf

  </details>

  **Реализация C:** [SDL_stdlib.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-278)

  Источник: [SDL_stdinc.h:5209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5209) · [Адаптер LMX: math.lm2:37775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37775) · [SDL_stdinc.h:5221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5221) · [Адаптер LMX: math.lm2:37775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac31f8a0580bfdb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isinff](https://wiki.libsdl.org/SDL3/SDL_isinff) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isnan`](../../docs/core_catalog/bindings/math.lm2#L37607)

  Возвращает значение, является ли значение NaN.

  **Результат:** ненулевое значение, если значение равно NaN, и 0 в противном случае.

  **Форма вызова [`SDL_isnan`](../../docs/core_catalog/bindings/math.lm2#L37607):**

  ```lm2
  math\sdl\isnan(input_x)
  ```

  <a id="worked-capi_44585ec9065a82ba"></a>
  **Пример на LMX · `SDL_isnan`**

  Нулевой отсчёт может быть полноценным значением. Проверим его на признак NaN.

  ```lm2
  MissingSample:
      return: int
      run:
          double: sample := 0.0
          return: math\sdl\isnan(sample)
  ```

  Функция возвращает 0. Число 0,0 можно учитывать в расчёте.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_isnanf

  </details>

  **Реализация C:** [SDL_stdlib.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-289)

  Источник: [SDL_stdinc.h:5223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5223) · [Адаптер LMX: math.lm2:37593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37593) · [SDL_stdinc.h:5235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5235) · [Адаптер LMX: math.lm2:37593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44585ec9065a82ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isnan](https://wiki.libsdl.org/SDL3/SDL_isnan) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isnanf`](../../docs/core_catalog/bindings/math.lm2#L37789)

  Возвращает значение, является ли значение NaN.

  **Результат:** ненулевое значение, если значение равно NaN, и 0 в противном случае.

  **Форма вызова [`SDL_isnanf`](../../docs/core_catalog/bindings/math.lm2#L37789):**

  ```lm2
  math\sdl\isnanf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_isnan

  </details>

  **Реализация C:** [SDL_stdlib.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-298)

  Источник: [SDL_stdinc.h:5237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5237) · [Адаптер LMX: math.lm2:37775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37775) · [SDL_stdinc.h:5249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5249) · [Адаптер LMX: math.lm2:37775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_436f4a655c5e9282).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_isnanf](https://wiki.libsdl.org/SDL3/SDL_isnanf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\isfinite`](../../docs/core_catalog/bindings/math.lm2#L492)

  **Форма вызова [`lmx_cephes_isfinite`](../../docs/core_catalog/bindings/math.lm2#L492):**

  ```lm2
  math\cephes\isfinite(input_x)
  ```

  <a id="worked-capi_df723c3806466f09"></a>
  **Пример на LMX · `lmx_cephes_isfinite`**

  Перед расчётом среднего проверим показание датчика 23,5.

  ```lm2
  ValidReading:
      return: int
      run:
          double: reading := 23.5
          return: math\cephes\isfinite(reading)
  ```

  Ненулевой результат означает, что значение конечно.

  **Реализация C:** [isnan.c:188 (isfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=ru#line-188)

  Источник: [lmx_cephes.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-487) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_df723c3806466f09).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\isnan`](../../docs/core_catalog/bindings/math.lm2#L497)

  **Форма вызова [`lmx_cephes_isnan`](../../docs/core_catalog/bindings/math.lm2#L497):**

  ```lm2
  math\cephes\isnan(input_x)
  ```

  **Реализация C:** [isnan.c:119 (isnan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=ru#line-119)

  Источник: [lmx_cephes.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-487) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fb1d2f31c3d08586).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\signbit`](../../docs/core_catalog/bindings/math.lm2#L502)

  **Форма вызова [`lmx_cephes_signbit`](../../docs/core_catalog/bindings/math.lm2#L502):**

  ```lm2
  math\cephes\signbit(input_x)
  ```

  **Реализация C:** [isnan.c:78 (signbit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fisnan.c&lang=ru#line-78)

  Источник: [lmx_cephes.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-487) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_48b8519ef3f82eda).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-arithmetic"></a>
## Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `value` | Число для абсолютного значения; в `fmod` — делимое, в `modf` — число, разделяемое на целую и дробную части. |
| `y` | Делитель в `fmod`. В `modf` — адрес для целой части; дробная часть возвращается значением. |
| `a`, `b` | Целочисленные делимое `a` и делитель `b`; формы `div` возвращают частное и остаток. |
| `aa`, `bb`, `xx`, `yy0` | `aa` и `bb` — положительные параметры beta-распределения; `xx` — точка [0, 1] для `incbet`, `yy0` — вероятность [0, 1] для обратной `incbi`. |

- [`math\abs`](../../docs/core_catalog/bindings/math.lm2#L37855)

  Вычислите абсолютное значение `x`.

  **Результат:** абсолютное значение х.

  **Форма вызова [`SDL_abs`](../../docs/core_catalog/bindings/math.lm2#L37855):**

  ```lm2
  math\sdl\abs(input_x)
  ```

  <a id="worked-capi_5fb4d4a0b7cbe300"></a>
  **Пример на LMX · `SDL_abs`**

  Лифт спустился на семь этажей. Для расчёта пути нужно число этажей без знака.

  ```lm2
  FloorDistance:
      return: int
      run:
          int: difference := -7
          return: math\sdl\abs(difference)
  ```

  Пройдено семь этажей.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-502)

  Источник: [SDL_stdinc.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2111) · [Адаптер LMX: math.lm2:37848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37848) · [SDL_stdinc.h:2121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2121) · [Адаптер LMX: math.lm2:37848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37848)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fb4d4a0b7cbe300).

  **По теме:** [DevDocs: abs (связанная операция C)](https://devdocs.io/c/numeric/math/abs) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_abs](https://wiki.libsdl.org/SDL3/SDL_abs) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\fabs`](../../docs/core_catalog/bindings/math.lm2#L37533)

  Вычислите абсолютное значение `x`.

  **Результат:** абсолютное значение `x`.

  **Форма вызова [`SDL_fabs`](../../docs/core_catalog/bindings/math.lm2#L37533):**

  ```lm2
  math\sdl\fabs(input_x)
  ```

  <a id="worked-capi_e6199f465e4bc162"></a>
  **Пример на LMX · `SDL_fabs`**

  Точка находится в 2,75 м слева от начала координат.

  ```lm2
  DistanceFromZero:
      return: double
      run:
          double: coordinate := -2.75
          return: math\sdl\fabs(coordinate)
  ```

  Расстояние до начала координат равно 2,75 м.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`

  Диапазон: `0 <= y <= INF`

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_fabsf для чисел с плавающей запятой single precision.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_fabsf

  </details>

  **Реализация C:** [SDL_stdlib.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-193)

  Источник: [SDL_stdinc.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4979) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:4998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4998) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6199f465e4bc162).

  **По теме:** [DevDocs: fabs (связанная операция C)](https://devdocs.io/c/numeric/math/fabs) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_fabs](https://wiki.libsdl.org/SDL3/SDL_fabs) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\fabsf`](../../docs/core_catalog/bindings/math.lm2#L37715)

  Вычислите абсолютное значение `x`.

  **Результат:** абсолютное значение `x`.

  **Форма вызова [`SDL_fabsf`](../../docs/core_catalog/bindings/math.lm2#L37715):**

  ```lm2
  math\sdl\fabsf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`

  Диапазон: `0 <= y <= INF`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_fabs для чисел с плавающей запятой double.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_fabs

  </details>

  **Реализация C:** [SDL_stdlib.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-202)

  Источник: [SDL_stdinc.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5000) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5019) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db8f72160ab1d118).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_fabsf](https://wiki.libsdl.org/SDL3/SDL_fabsf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\fmod`](../../docs/core_catalog/bindings/math.lm2#L37639)

  Вернуть остаток с плавающей запятой от `x / y`.

  **Результат:** остаток `x / y`.

  **Форма вызова [`SDL_fmod`](../../docs/core_catalog/bindings/math.lm2#L37639):**

  ```lm2
  math\sdl\fmod(input_x input_y)
  ```

  <a id="worked-capi_611bc1b2246ea11b"></a>
  **Пример на LMX · `SDL_fmod`**

  С полуночи прошло 53,5 часа. Выделим время внутри текущих суток.

  ```lm2
  ClockHours:
      return: double
      run:
          double: elapsed := 53.5
          double: period := 24.0
          return: math\sdl\fmod(elapsed period)
  ```

  После двух полных суток остаётся 5,5 часа, то есть половина шестого утра.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Делит `x` на `y` и возвращает остаток.

  Домен: `-INF <= x <= INF`, `-INF <= y <= INF`, `y != 0`

  Диапазон: `-y <= z <= y`

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_fmodf для чисел с плавающей запятой single precision.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_fmodf
  са: SDL_modf
  са: SDL_trunc
  са: SDL_ceil
  са: SDL_floor
  са: SDL_round
  са: SDL_lround

  </details>

  **Реализация C:** [SDL_stdlib.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-251)

  Источник: [SDL_stdinc.h:5135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5135) · [Адаптер LMX: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37622) · [SDL_stdinc.h:5163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5163) · [Адаптер LMX: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_611bc1b2246ea11b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_fmod](https://wiki.libsdl.org/SDL3/SDL_fmod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\fmodf`](../../docs/core_catalog/bindings/math.lm2#L37821)

  Вернуть остаток с плавающей запятой от `x / y`.

  **Результат:** остаток `x / y`.

  **Форма вызова [`SDL_fmodf`](../../docs/core_catalog/bindings/math.lm2#L37821):**

  ```lm2
  math\sdl\fmodf(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Делит `x` на `y` и возвращает остаток.

  Домен: `-INF <= x <= INF`, `-INF <= y <= INF`, `y != 0`

  Диапазон: `-y <= z <= y`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_fmod для чисел с плавающей запятой double.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_fmod
  са: SDL_truncf
  са: SDL_modff
  са: SDL_ceilf
  са: SDL_floorf
  са: SDL_roundf
  са: SDL_lroundf

  </details>

  **Реализация C:** [SDL_stdlib.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-260)

  Источник: [SDL_stdinc.h:5165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5165) · [Адаптер LMX: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37804) · [SDL_stdinc.h:5193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5193) · [Адаптер LMX: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_967f83e3c689939f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_fmodf](https://wiki.libsdl.org/SDL3/SDL_fmodf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\modf`](../../docs/core_catalog/bindings/math.lm2#L37883)

  Разделить `x` на целую и дробную части

  **Результат:** дробная часть `x`.

  **Форма вызова [`SDL_modf`](../../docs/core_catalog/bindings/math.lm2#L37883):**

  ```lm2
  math\sdl\modf(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_modff для чисел с плавающей запятой single precision.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_modff
  са: SDL_trunc
  са: SDL_fmod

  </details>

  **Реализация C:** [SDL_stdlib.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-345)

  Источник: [SDL_stdinc.h:5370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5370) · [Адаптер LMX: math.lm2:37874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37874) · [SDL_stdinc.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5388) · [Адаптер LMX: math.lm2:37874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37874)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e8bcaf8eb46d4bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_modf](https://wiki.libsdl.org/SDL3/SDL_modf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\modff`](../../docs/core_catalog/bindings/math.lm2#L37911)

  Разделить `x` на целую и дробную части

  **Результат:** дробная часть `x`.

  **Форма вызова [`SDL_modff`](../../docs/core_catalog/bindings/math.lm2#L37911):**

  ```lm2
  math\sdl\modff(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_modf для чисел с плавающей запятой double.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_modf
  са: SDL_truncf
  са: SDL_fmodf

  </details>

  **Реализация C:** [SDL_stdlib.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-354)

  Источник: [SDL_stdinc.h:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5390) · [Адаптер LMX: math.lm2:37902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37902) · [SDL_stdinc.h:5408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5408) · [Адаптер LMX: math.lm2:37902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37902)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_261d3eec35aceebd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_modff](https://wiki.libsdl.org/SDL3/SDL_modff) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cephes\fabs`](../../docs/core_catalog/bindings/math.lm2#L343)

  **Форма вызова [`lmx_cephes_fabs`](../../docs/core_catalog/bindings/math.lm2#L343):**

  ```lm2
  math\cephes\fabs(input_x)
  ```

  **Реализация C:** [fabs.c:32 (fabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffabs.c&lang=ru#line-32)

  Источник: [lmx_cephes.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2603c5b1ed9f2fc2).

  **По теме:** [DevDocs: fabs (связанная операция C)](https://devdocs.io/c/numeric/math/fabs) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\incbet`](../../docs/core_catalog/bindings/math.lm2#L59)

  **Форма вызова [`lmx_cephes_incbet`](../../docs/core_catalog/bindings/math.lm2#L59):**

  ```lm2
  math\cephes\incbet(input_aa input_bb input_xx)
  ```

  **Реализация C:** [incbet.c:90 (incbet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fincbet.c&lang=ru#line-90)

  Источник: [lmx_cephes.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-50) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_be93f7badc87f7dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\incbi`](../../docs/core_catalog/bindings/math.lm2#L72)

  **Форма вызова [`lmx_cephes_incbi`](../../docs/core_catalog/bindings/math.lm2#L72):**

  ```lm2
  math\cephes\incbi(input_aa input_bb input_yy0)
  ```

  **Реализация C:** [incbi.c:62 (incbi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fincbi.c&lang=ru#line-62)

  Источник: [lmx_cephes.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-63) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_58112c544d8114ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\lmx_ea_abs`](../../docs/core_catalog/bindings/math.lm2#L1343)

  **Пример LMX:**

  ```lm2
  math\ea_libc\lmx_ea_abs(-17)
  ```

  Ожидаемый результат — `17`.

  **Форма вызова [`lmx_ea_abs`](../../docs/core_catalog/bindings/math.lm2#L1343):**

  ```lm2
  math\ea_libc\lmx_ea_abs(input_value)
  ```

  **Реализация C:** [abs.c:32 (abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fabs.c&lang=ru#line-32)

  Источник: [lmx_ea_libc.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_611d815c6d5a9e84).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_div`](../../docs/core_catalog/bindings/math.lm2#L1334)

  **Форма вызова [`lmx_ea_div`](../../docs/core_catalog/bindings/math.lm2#L1334):**

  ```lm2
  math\ea_libc\lmx_ea_div(input_a input_b)
  ```

  **Реализация C:** [div.c:35 (div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fdiv.c&lang=ru#line-35)

  Источник: [lmx_ea_libc.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:1327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1327)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_7a9c6b5ec7388ce2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_fabs`](../../docs/core_catalog/bindings/math.lm2#L1302)

  **Форма вызова [`lmx_ea_fabs`](../../docs/core_catalog/bindings/math.lm2#L1302):**

  ```lm2
  math\ea_libc\lmx_ea_fabs(input_value)
  ```

  **Реализация C:** [fabs.c:4 (fabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabs.c&lang=ru#line-4)

  Источник: [lmx_ea_libc.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1297)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_81358cc9833f4734).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_fabsf`](../../docs/core_catalog/bindings/math.lm2#L1312)

  **Форма вызова [`lmx_ea_fabsf`](../../docs/core_catalog/bindings/math.lm2#L1312):**

  ```lm2
  math\ea_libc\lmx_ea_fabsf(input_value)
  ```

  **Реализация C:** [fabsf.c:4 (fabsf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabsf.c&lang=ru#line-4)

  Источник: [lmx_ea_libc.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1307)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_deabe52783243778).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/bindings/math.lm2#L1369)

  **Форма вызова [`lmx_ea_imaxabs`](../../docs/core_catalog/bindings/math.lm2#L1369):**

  ```lm2
  math\ea_libc\lmx_ea_imaxabs(input_value)
  ```

  **Реализация C:** [imaxabs.c:29 (imaxabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxabs.c&lang=ru#line-29)

  Источник: [lmx_ea_libc.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1364)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_d2948e57fe591eb2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/math.lm2#L1360)

  **Форма вызова [`lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/math.lm2#L1360):**

  ```lm2
  math\ea_libc\lmx_ea_imaxdiv(input_a input_b)
  ```

  **Реализация C:** [imaxdiv.c:30 (imaxdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxdiv.c&lang=ru#line-30)

  Источник: [lmx_ea_libc.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:1353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1353)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_23d06dff8a7bf394).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_labs`](../../docs/core_catalog/bindings/math.lm2#L1390)

  **Форма вызова [`lmx_ea_labs`](../../docs/core_catalog/bindings/math.lm2#L1390):**

  ```lm2
  math\ea_libc\lmx_ea_labs(input_value)
  ```

  **Реализация C:** [labs.c:32 (labs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flabs.c&lang=ru#line-32)

  Источник: [lmx_ea_libc.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:1385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1385)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b72175bf5ca4bcf3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_ldiv`](../../docs/core_catalog/bindings/math.lm2#L1381)

  **Форма вызова [`lmx_ea_ldiv`](../../docs/core_catalog/bindings/math.lm2#L1381):**

  ```lm2
  math\ea_libc\lmx_ea_ldiv(input_a input_b)
  ```

  **Реализация C:** [ldiv.c:35 (ldiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fldiv.c&lang=ru#line-35)

  Источник: [lmx_ea_libc.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:1374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1374)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_5988ffbe970a835a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_llabs`](../../docs/core_catalog/bindings/math.lm2#L1420)

  **Форма вызова [`lmx_ea_llabs`](../../docs/core_catalog/bindings/math.lm2#L1420):**

  ```lm2
  math\ea_libc\lmx_ea_llabs(input_value)
  ```

  **Реализация C:** [llabs.c:29 (llabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fllabs.c&lang=ru#line-29)

  Источник: [lmx_ea_libc.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:1415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1415)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_50165eb495cd789e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_lldiv`](../../docs/core_catalog/bindings/math.lm2#L1411)

  **Форма вызова [`lmx_ea_lldiv`](../../docs/core_catalog/bindings/math.lm2#L1411):**

  ```lm2
  math\ea_libc\lmx_ea_lldiv(input_a input_b)
  ```

  **Реализация C:** [lldiv.c:30 (lldiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flldiv.c&lang=ru#line-30)

  Источник: [lmx_ea_libc.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1404)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_8d958d9728488890).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

<a id="example-capi_611d815c6d5a9e84"></a>
### Пример на LMX · `lmx_ea_abs`

На числовой прямой точка находится в позиции −17. Найдём расстояние до начала координат.

```lm2
DistanceFromOrigin:
    return: int
    run:
        int: coordinate := -17
        return: math\ea_libc\lmx_ea_abs(coordinate)
```

Модуль числа равен 17. Точка в позиции 17 находится на том же расстоянии.

[`lmx_ea_abs`](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_611d815c6d5a9e84) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2#L54)

**Практические примеры**

- [Удалить префикс с перекрытием областей памяти](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#scenario-more_systems_ea_overlap_move)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

**Аргументы:** `value`, `x` — Целочисленное слово: функция подсчитывает биты либо находит ближайшую степень двойки.

- [`math\HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/math.lm2#L37479)

  Определите, имеет ли unsigned значение 32-bit ровно один установленный bit.

  **Результат:** true, если в `x` установлен ровно один bit, в противном случае — false.

  **Форма вызова [`SDL_HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/math.lm2#L37479):**

  ```lm2
  math\sdl\HasExactlyOneBitSet32(input_x)
  ```

  <a id="worked-capi_26e10e247ede6e87"></a>
  **Пример на LMX · `SDL_HasExactlyOneBitSet32`**

  Сохраним ответ `HasExactlyOneBitSet32` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := math\sdl\HasExactlyOneBitSet32(x)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если не установлены bit (`x` равен нулю) или установлено более одного bit, возвращается значение false. Если какой-либо bit установлен исключительно, это возвращает true.

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_bits.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:37472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37472)

  Источник: [SDL_bits.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:37472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37472) · [SDL_bits.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:37472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26e10e247ede6e87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasExactlyOneBitSet32](https://wiki.libsdl.org/SDL3/SDL_HasExactlyOneBitSet32) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\MostSignificantBitIndex32`](../../docs/core_catalog/bindings/math.lm2#L37468)

  Получите index старшего (установленного) bit в битовом номере 32.

  **Результат:** index старшего bit или -1, если значение равно 0.

  **Форма вызова [`SDL_MostSignificantBitIndex32`](../../docs/core_catalog/bindings/math.lm2#L37468):**

  ```lm2
  math\sdl\MostSignificantBitIndex32(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту операцию также можно обозначить как "count leading zeroes" и "log base 2".

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_bits.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:37461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37461)

  Источник: [SDL_bits.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:37461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37461) · [SDL_bits.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_bits.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:37461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37461)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df7ad6531c06b3bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_MostSignificantBitIndex32](https://wiki.libsdl.org/SDL3/SDL_MostSignificantBitIndex32) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\lmx_ea_fls`](../../docs/core_catalog/bindings/math.lm2#L1348)

  **Форма вызова [`lmx_ea_fls`](../../docs/core_catalog/bindings/math.lm2#L1348):**

  ```lm2
  math\ea_libc\lmx_ea_fls(input_value)
  ```

  **Реализация C — варианты исходников:** [fls.c:36 (fls)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=ru#line-36) · [fls.c:66 (fls)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=ru#line-66)

  Источник: [lmx_ea_libc.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_f11f474f4e7dff2e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_flsl`](../../docs/core_catalog/bindings/math.lm2#L1399)

  **Форма вызова [`lmx_ea_flsl`](../../docs/core_catalog/bindings/math.lm2#L1399):**

  ```lm2
  math\ea_libc\lmx_ea_flsl(input_value)
  ```

  **Реализация C — варианты исходников:** [flsl.c:36 (flsl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=ru#line-36) · [flsl.c:66 (flsl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=ru#line-66)

  Источник: [lmx_ea_libc.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1394)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_2d108501493de904).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`math\lmx_ea_flsll`](../../docs/core_catalog/bindings/math.lm2#L1429)

  **Форма вызова [`lmx_ea_flsll`](../../docs/core_catalog/bindings/math.lm2#L1429):**

  ```lm2
  math\ea_libc\lmx_ea_flsll(input_value)
  ```

  **Реализация C — варианты исходников:** [flsll.c:36 (flsll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=ru#line-36) · [flsll.c:66 (flsll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=ru#line-66)

  Источник: [lmx_ea_libc.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-79) · [Адаптер LMX: math.lm2:1424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1424)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_e92da7a5a91c5453).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

<a id="purpose-rounding"></a>
## Округление и точность

`floor`, `ceil`, округление к ближайшему и усечение выбирают разные целые значения. Для отрицательного аргумента направление округления особенно существенно.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Округляемое число. |
| `n`, `pw2` | Целый показатель степени двойки в `ldexp`: результат равен `x × 2^n`. |

- [`math\ceil`](../../docs/core_catalog/bindings/math.lm2#L37512)

  Вычислите потолок `x`.

  **Результат:** потолок `x`.

  **Форма вызова [`SDL_ceil`](../../docs/core_catalog/bindings/math.lm2#L37512):**

  ```lm2
  math\sdl\ceil(input_x)
  ```

  <a id="worked-capi_917272fa6c63ad0c"></a>
  **Пример на LMX · `SDL_ceil`**

  Для заказа требуется 4,2 коробки. Сколько целых коробок взять?

  ```lm2
  ParcelBoxes:
      return: double
      run:
          double: boxes := 4.2
          return: math\sdl\ceil(boxes)
  ```

  Пятой коробки хватит для оставшейся части заказа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Потолком `x` является наименьшее integer `y`, такое, что `y >= x`, т. е. `x` округляется до ближайшего integer.

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`, y integer.

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_ceilf для чисел с плавающей запятой single precision.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ceilf
  са: SDL_floor
  са: SDL_trunc
  са: SDL_round
  са: SDL_lround

  </details>

  **Реализация C:** [SDL_stdlib.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-114)

  Источник: [SDL_stdinc.h:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4751) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:4777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4777) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_917272fa6c63ad0c).

  **По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ceil](https://wiki.libsdl.org/SDL3/SDL_ceil) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\ceilf`](../../docs/core_catalog/bindings/math.lm2#L37694)

  Вычислите потолок `x`.

  **Результат:** потолок `x`.

  **Форма вызова [`SDL_ceilf`](../../docs/core_catalog/bindings/math.lm2#L37694):**

  ```lm2
  math\sdl\ceilf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Потолком `x` является наименьшее integer `y`, такое, что `y >= x`, т. е. `x` округляется до ближайшего integer.

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`, y integer.

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_ceil для чисел с плавающей запятой double.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ceil
  са: SDL_floorf
  са: SDL_truncf
  са: SDL_roundf
  са: SDL_lroundf

  </details>

  **Реализация C:** [SDL_stdlib.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-128)

  Источник: [SDL_stdinc.h:4779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4779) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:4805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4805) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faf8650655693c2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ceilf](https://wiki.libsdl.org/SDL3/SDL_ceilf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\floor`](../../docs/core_catalog/bindings/math.lm2#L37540)

  Вычислите пол `x`.

  **Результат:** пол `x`.

  **Форма вызова [`SDL_floor`](../../docs/core_catalog/bindings/math.lm2#L37540):**

  ```lm2
  math\sdl\floor(input_x)
  ```

  <a id="worked-capi_b9f89a07fda81d6d"></a>
  **Пример на LMX · `SDL_floor`**

  В пути прошло 3,75 часа. Посчитаем только полные часы.

  ```lm2
  FullHours:
      return: double
      run:
          double: hours := 3.75
          return: math\sdl\floor(hours)
  ```

  Полностью прошли три часа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пол `x` — это наибольшее integer `y`, такое, что `y <= x`, т. е. `x` округляется до ближайшего integer.

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`, y integer.

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_floorf для чисел с плавающей запятой single precision.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_floorf
  са: SDL_ceil
  са: SDL_trunc
  са: SDL_round
  са: SDL_lround

  </details>

  **Реализация C:** [SDL_stdlib.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-211)

  Источник: [SDL_stdinc.h:5021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5021) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5047) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9f89a07fda81d6d).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_floor](https://wiki.libsdl.org/SDL3/SDL_floor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\floorf`](../../docs/core_catalog/bindings/math.lm2#L37722)

  Вычислите пол `x`.

  **Результат:** пол `x`.

  **Форма вызова [`SDL_floorf`](../../docs/core_catalog/bindings/math.lm2#L37722):**

  ```lm2
  math\sdl\floorf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пол `x` — это наибольшее integer `y`, такое, что `y <= x`, т. е. `x` округляется до ближайшего integer.

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`, y integer.

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_floor для чисел с плавающей запятой double.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_floor
  са: SDL_ceilf
  са: SDL_truncf
  са: SDL_roundf
  са: SDL_lroundf

  </details>

  **Реализация C:** [SDL_stdlib.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-220)

  Источник: [SDL_stdinc.h:5049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5049) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:5075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5075) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b112b4894c72a85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_floorf](https://wiki.libsdl.org/SDL3/SDL_floorf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\lround`](../../docs/core_catalog/bindings/math.lm2#L37618)

  Округлите `x` до ближайшего integer, которое можно представить в виде длинного числа.

  **Результат:** ближайшее integer к `x`.

  **Форма вызова [`SDL_lround`](../../docs/core_catalog/bindings/math.lm2#L37618):**

  ```lm2
  math\sdl\lround(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Округляет `x` до ближайшего integer. Значения, находящиеся посередине между integer, будут округлены от нуля.

  Домен: `-INF <= x <= INF`

  Диапазон: `MIN_LONG <= y <= MAX_LONG`

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_lroundf для чисел с плавающей запятой single precision. Чтобы получить результат в виде type с плавающей запятой, используйте SDL_round.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_lroundf
  са: SDL_round
  са: SDL_floor
  са: SDL_ceil
  са: SDL_trunc

  </details>

  **Реализация C:** [SDL_stdlib.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-406)

  Источник: [SDL_stdinc.h:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5532) · [Адаптер LMX: math.lm2:37611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37611) · [SDL_stdinc.h:5559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5559) · [Адаптер LMX: math.lm2:37611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37611)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29c63771af579090).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_lround](https://wiki.libsdl.org/SDL3/SDL_lround) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\lroundf`](../../docs/core_catalog/bindings/math.lm2#L37800)

  Округлите `x` до ближайшего integer, которое можно представить в виде длинного числа.

  **Результат:** ближайшее integer к `x`.

  **Форма вызова [`SDL_lroundf`](../../docs/core_catalog/bindings/math.lm2#L37800):**

  ```lm2
  math\sdl\lroundf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Округляет `x` до ближайшего integer. Значения, находящиеся посередине между integer, будут округлены от нуля.

  Домен: `-INF <= x <= INF`

  Диапазон: `MIN_LONG <= y <= MAX_LONG`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_lround для чисел с плавающей запятой double. Чтобы получить результат в виде type с плавающей запятой, используйте SDL_roundf.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_lround
  са: SDL_roundf
  са: SDL_floorf
  са: SDL_ceilf
  са: SDL_truncf

  </details>

  **Реализация C:** [SDL_stdlib.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-415)

  Источник: [SDL_stdinc.h:5561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5561) · [Адаптер LMX: math.lm2:37793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37793) · [SDL_stdinc.h:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5588) · [Адаптер LMX: math.lm2:37793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37793)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6dbbb5349e84ecf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_lroundf](https://wiki.libsdl.org/SDL3/SDL_lroundf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\round`](../../docs/core_catalog/bindings/math.lm2#L37561)

  Округлите `x` до ближайшего integer.

  **Результат:** ближайшее integer к `x`.

  **Форма вызова [`SDL_round`](../../docs/core_catalog/bindings/math.lm2#L37561):**

  ```lm2
  math\sdl\round(input_x)
  ```

  <a id="worked-capi_b0647afa0df71da8"></a>
  **Пример на LMX · `SDL_round`**

  Привяжем точку с координатой 12,7 к ближайшему целому узлу сетки.

  ```lm2
  NearestGrid:
      return: double
      run:
          double: coordinate := 12.7
          return: math\sdl\round(coordinate)
  ```

  Ближайший узел имеет координату 13.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Округляет `x` до ближайшего integer. Значения, находящиеся посередине между integer, будут округлены от нуля.

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`, y integer.

  Эта function работает со значениями с плавающей запятой точности double, используйте SDL_roundf для чисел с плавающей запятой single precision. Чтобы получить результат integer type, используйте SDL_lround.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_roundf
  са: SDL_lround
  са: SDL_floor
  са: SDL_ceil
  са: SDL_trunc

  </details>

  **Реализация C:** [SDL_stdlib.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-384)

  Источник: [SDL_stdinc.h:5474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5474) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5501) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0647afa0df71da8).

  **По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_round](https://wiki.libsdl.org/SDL3/SDL_round) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\roundf`](../../docs/core_catalog/bindings/math.lm2#L37743)

  Округлите `x` до ближайшего integer.

  **Результат:** ближайшее integer к `x`.

  **Форма вызова [`SDL_roundf`](../../docs/core_catalog/bindings/math.lm2#L37743):**

  ```lm2
  math\sdl\roundf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Округляет `x` до ближайшего integer. Значения, находящиеся посередине между integer, будут округлены от нуля.

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`, y integer.

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_round для чисел с плавающей запятой double. Чтобы получить результат integer type, используйте SDL_lroundf.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_round
  са: SDL_lroundf
  са: SDL_floorf
  са: SDL_ceilf
  са: SDL_truncf

  </details>

  **Реализация C:** [SDL_stdlib.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-397)

  Источник: [SDL_stdinc.h:5503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5503) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5530) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8fcd70bc14a5757).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_roundf](https://wiki.libsdl.org/SDL3/SDL_roundf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\scalbn`](../../docs/core_catalog/bindings/math.lm2#L37869)

  Масштабируйте `x` на целую степень двойки.

  **Результат:** `x * 2^n`.

  **Форма вызова [`SDL_scalbn`](../../docs/core_catalog/bindings/math.lm2#L37869):**

  ```lm2
  math\sdl\scalbn(input_x input_n)
  ```

  <a id="worked-capi_93f288959ec9b25e"></a>
  **Пример на LMX · `SDL_scalbn`**

  Уменьшим ширину изображения в четыре раза. Двоичный показатель равен −2.

  ```lm2
  SmallerImage:
      return: double
      run:
          double: width := 640.0
          int: exponent := -2
          return: math\sdl\scalbn(width exponent)
  ```

  Вместо 640 пикселей ширина составит 160 пикселей.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Умножает `x` на `n`-ю степень системы счисления с плавающей запятой (всегда 2).

  Домен: `-INF <= x <= INF`, `n` integer

  Диапазон: `-INF <= y <= INF`

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_scalbnf для чисел с плавающей запятой single precision.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_scalbnf
  са: SDL_pow

  </details>

  **Реализация C:** [SDL_stdlib.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-424)

  Источник: [SDL_stdinc.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5590) · [Адаптер LMX: math.lm2:37860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37860) · [SDL_stdinc.h:5613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5613) · [Адаптер LMX: math.lm2:37860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37860)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_93f288959ec9b25e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_scalbn](https://wiki.libsdl.org/SDL3/SDL_scalbn) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\scalbnf`](../../docs/core_catalog/bindings/math.lm2#L37897)

  Масштабируйте `x` на целую степень двойки.

  **Результат:** `x * 2^n`.

  **Форма вызова [`SDL_scalbnf`](../../docs/core_catalog/bindings/math.lm2#L37897):**

  ```lm2
  math\sdl\scalbnf(input_x input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Умножает `x` на `n`-ю степень системы счисления с плавающей запятой (всегда 2).

  Домен: `-INF <= x <= INF`, `n` integer

  Диапазон: `-INF <= y <= INF`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_scalbn для чисел с плавающей запятой double.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_scalbn
  са: SDL_powf

  </details>

  **Реализация C:** [SDL_stdlib.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-439)

  Источник: [SDL_stdinc.h:5615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5615) · [Адаптер LMX: math.lm2:37888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37888) · [SDL_stdinc.h:5638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5638) · [Адаптер LMX: math.lm2:37888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37888)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d49cf4bb74b9998).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_scalbnf](https://wiki.libsdl.org/SDL3/SDL_scalbnf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\trunc`](../../docs/core_catalog/bindings/math.lm2#L37589)

  Усеките `x` до integer.

  **Результат:** `x` усекается до integer.

  **Форма вызова [`SDL_trunc`](../../docs/core_catalog/bindings/math.lm2#L37589):**

  ```lm2
  math\sdl\trunc(input_x)
  ```

  <a id="worked-capi_eddaa15f2df2010e"></a>
  **Пример на LMX · `SDL_trunc`**

  Объект сместился влево на 3,8 деления. Оставим только целую часть смещения.

  ```lm2
  WholeDisplacement:
      return: double
      run:
          double: displacement := -3.8
          return: math\sdl\trunc(displacement)
  ```

  При отбрасывании дробной части получаем −3.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Округляет `x` до ближайшего к 0 integer. Это эквивалентно удалению дробной части `x`, оставляя только целую часть.

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`, y integer.

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_truncf для чисел с плавающей запятой single precision.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_truncf
  са: SDL_fmod
  са: SDL_ceil
  са: SDL_floor
  са: SDL_round
  са: SDL_lround

  </details>

  **Реализация C:** [SDL_stdlib.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-229)

  Источник: [SDL_stdinc.h:5077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5077) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5104) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eddaa15f2df2010e).

  **По теме:** [DevDocs: trunc (связанная операция C)](https://devdocs.io/c/numeric/math/trunc) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_trunc](https://wiki.libsdl.org/SDL3/SDL_trunc) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\truncf`](../../docs/core_catalog/bindings/math.lm2#L37771)

  Усеките `x` до integer.

  **Результат:** `x` усекается до integer.

  **Форма вызова [`SDL_truncf`](../../docs/core_catalog/bindings/math.lm2#L37771):**

  ```lm2
  math\sdl\truncf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Округляет `x` до ближайшего к 0 integer. Это эквивалентно удалению дробной части `x`, оставляя только целую часть.

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`, y integer.

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_trunc для чисел с плавающей запятой double.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_trunc
  са: SDL_fmodf
  са: SDL_ceilf
  са: SDL_floorf
  са: SDL_roundf
  са: SDL_lroundf

  </details>

  **Реализация C:** [SDL_stdlib.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-242)

  Источник: [SDL_stdinc.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5106) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:5133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5133) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3da1f4c6885b59d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_truncf](https://wiki.libsdl.org/SDL3/SDL_truncf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cephes\ceil`](../../docs/core_catalog/bindings/math.lm2#L283)

  **Форма вызова [`lmx_cephes_ceil`](../../docs/core_catalog/bindings/math.lm2#L283):**

  ```lm2
  math\cephes\ceil(input_x)
  ```

  **Реализация C:** [floor.c:109 (ceil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=ru#line-109)

  Источник: [lmx_cephes.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_33f193c05b17ea37).

  **По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\floor`](../../docs/core_catalog/bindings/math.lm2#L348)

  **Форма вызова [`lmx_cephes_floor`](../../docs/core_catalog/bindings/math.lm2#L348):**

  ```lm2
  math\cephes\floor(input_x)
  ```

  **Реализация C:** [floor.c:166 (floor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=ru#line-166)

  Источник: [lmx_cephes.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-73) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4865d2fab3cdfd57).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\frexp`](../../docs/core_catalog/bindings/math.lm2#L721)

  **Форма вызова [`lmx_cephes_frexp`](../../docs/core_catalog/bindings/math.lm2#L721):**

  ```lm2
  math\cephes\frexp(input_x input_pw2)
  ```

  **Реализация C:** [floor.c:252 (frexp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=ru#line-252)

  Источник: [lmx_cephes.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-713) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_0fe0ddce9b8a55e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ldexp`](../../docs/core_catalog/bindings/math.lm2#L645)

  **Форма вызова [`lmx_cephes_ldexp`](../../docs/core_catalog/bindings/math.lm2#L645):**

  ```lm2
  math\cephes\ldexp(input_x input_pw2)
  ```

  <a id="worked-capi_5a478906bb005183"></a>
  **Пример на LMX · `lmx_cephes_ldexp`**

  Увеличим 0,75 в 16 раз с помощью двоичного показателя 4.

  ```lm2
  EnlargeFraction:
      return: double
      run:
          double: fraction := 0.75
          int: shift := 4
          return: math\cephes\ldexp(fraction shift)
  ```

  Результат равен 12.

  **Реализация C:** [floor.c:359 (ldexp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ffloor.c&lang=ru#line-359)

  Источник: [lmx_cephes.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-637) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_5a478906bb005183).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\round`](../../docs/core_catalog/bindings/math.lm2#L438)

  **Форма вызова [`lmx_cephes_round`](../../docs/core_catalog/bindings/math.lm2#L438):**

  ```lm2
  math\cephes\round(input_x)
  ```

  **Реализация C:** [round.c:42 (round)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fround.c&lang=ru#line-42)

  Источник: [lmx_cephes.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3290dcc3350c1ec6).

  **По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `xx` | Аргумент функции. `sin`/`cos`/`tan`/`cot` принимают радианы, формы `*dg` — градусы; обратные тригонометрические функции возвращают радианы. |
| `y` | В `atan2(y, x)` — координата y; в `hypot(x, y)` — длина второго катета. |
| `d`, `m`, `s` | Градусы, угловые минуты и секунды для перевода в радианы методом `radian`. |

- [`math\acos`](../../docs/core_catalog/bindings/math.lm2#L37491)

  Вычислите арккосинус `x`.

  **Результат:** арккосинус `x` в радианах.

  **Форма вызова [`SDL_acos`](../../docs/core_catalog/bindings/math.lm2#L37491):**

  ```lm2
  math\sdl\acos(input_x)
  ```

  <a id="worked-capi_ee6b6391b1d342b7"></a>
  **Пример на LMX · `SDL_acos`**

  Косинус угла между двумя направлениями равен нулю. Восстановим угол.

  ```lm2
  RightAngle:
      return: double
      run:
          double: cosine := 0.0
          return: math\sdl\acos(cosine)
  ```

  Получаем π/2 радиана. Направления перпендикулярны.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение `y = acos(x)` — `x = cos(y)`.

  Домен: `-1 <= x <= 1`

  Диапазон: `0 <= y <= Pi`

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_acosf для чисел с плавающей запятой single precision.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. то есть он может возвращать разное значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_acosf
  са: SDL_asin
  са: SDL_cos

  </details>

  **Реализация C:** [SDL_stdlib.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-63)

  Источник: [SDL_stdinc.h:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4495) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:4523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4523) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee6b6391b1d342b7).

  **По теме:** [DevDocs: acos (связанная операция C)](https://devdocs.io/c/numeric/math/acos) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_acos](https://wiki.libsdl.org/SDL3/SDL_acos) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\acosf`](../../docs/core_catalog/bindings/math.lm2#L37673)

  Вычислите арккосинус `x`.

  **Результат:** арккосинус `x` в радианах.

  **Форма вызова [`SDL_acosf`](../../docs/core_catalog/bindings/math.lm2#L37673):**

  ```lm2
  math\sdl\acosf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение `y = acos(x)` — `x = cos(y)`.

  Домен: `-1 <= x <= 1`

  Диапазон: `0 <= y <= Pi`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_acos для чисел с плавающей запятой double.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. то есть он может возвращать разное значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_acos
  са: SDL_asinf
  са: SDL_cosf

  </details>

  **Реализация C:** [SDL_stdlib.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-81)

  Источник: [SDL_stdinc.h:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4525) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:4553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4553) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17363e900b48ad1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_acosf](https://wiki.libsdl.org/SDL3/SDL_acosf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\asin`](../../docs/core_catalog/bindings/math.lm2#L37498)

  Вычислите арксинус `x`.

  **Результат:** арксинус `x`, в радианах.

  **Форма вызова [`SDL_asin`](../../docs/core_catalog/bindings/math.lm2#L37498):**

  ```lm2
  math\sdl\asin(input_x)
  ```

  <a id="worked-capi_ff02207003697789"></a>
  **Пример на LMX · `SDL_asin`**

  Высота точки составляет половину расстояния до неё по прямой. Определим угол подъёма.

  ```lm2
  ElevationAngle:
      return: double
      run:
          double: ratio := 0.5
          return: math\sdl\asin(ratio)
  ```

  Угол равен π/6 радиана, или 30°.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение `y = asin(x)` — `x = sin(y)`.

  Домен: `-1 <= x <= 1`

  Диапазон: `-Pi/2 <= y <= Pi/2`

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_asinf для чисел с плавающей запятой single precision.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. то есть он может возвращать разное значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_asinf
  са: SDL_acos
  са: SDL_sin

  </details>

  **Реализация C:** [SDL_stdlib.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-90)

  Источник: [SDL_stdinc.h:4555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4555) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4583) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff02207003697789).

  **По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_asin](https://wiki.libsdl.org/SDL3/SDL_asin) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\asinf`](../../docs/core_catalog/bindings/math.lm2#L37680)

  Вычислите арксинус `x`.

  **Результат:** арксинус `x`, в радианах.

  **Форма вызова [`SDL_asinf`](../../docs/core_catalog/bindings/math.lm2#L37680):**

  ```lm2
  math\sdl\asinf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение `y = asin(x)` — `x = sin(y)`.

  Домен: `-1 <= x <= 1`

  Диапазон: `-Pi/2 <= y <= Pi/2`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_asin для чисел с плавающей запятой double.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. то есть он может возвращать разное значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_asin
  са: SDL_acosf
  са: SDL_sinf

  </details>

  **Реализация C:** [SDL_stdlib.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-105)

  Источник: [SDL_stdinc.h:4585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4585) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4613) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e628fb9435d7ed95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_asinf](https://wiki.libsdl.org/SDL3/SDL_asinf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\atan`](../../docs/core_catalog/bindings/math.lm2#L37505)

  Вычислить арктангенс `x`.

  **Результат:** Арктангенс `x` в радианах или 0, если `x = 0`.

  **Форма вызова [`SDL_atan`](../../docs/core_catalog/bindings/math.lm2#L37505):**

  ```lm2
  math\sdl\atan(input_x)
  ```

  <a id="worked-capi_8373998da5266bba"></a>
  **Пример на LMX · `SDL_atan`**

  Дорога поднимается на метр на каждый метр по горизонтали. Найдём угол наклона.

  ```lm2
  Incline:
      return: double
      run:
          double: gradient := 1.0
          return: math\sdl\atan(gradient)
  ```

  Это π/4 радиана, или 45°.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Равенство `y = atan(x)` означает, что `x = tan(y)`.

  Область определения: `-INF <= x <= INF`

  Область значений: `-Pi/2 <= y <= Pi/2`

  function работает со floating-point value double precision. Для single precision используйте SDL_atanf.

  Для вычисления арктангенса y / x используйте SDL_atan2.

  В разных версиях, на разных платформах и при разных конфигурациях function может использовать разные приближения. Поэтому при одинаковых входных данных результат может различаться на разных компьютерах и операционных системах, а также после обновления SDL.

  Этот файл содержит переносимые function стандартной библиотеки для SDL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_atanf
  См. также: SDL_atan2
  См. также: SDL_tan

  </details>

  **Реализация C:** [SDL_stdlib.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-27)

  Источник: [SDL_stdlib.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-23) · [SDL_stdinc.h:4615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4615) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8373998da5266bba).

  **По теме:** [DevDocs: atan (связанная операция C)](https://devdocs.io/c/numeric/math/atan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_atan](https://wiki.libsdl.org/SDL3/SDL_atan) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\atan2`](../../docs/core_catalog/bindings/math.lm2#L37661)

  Вычислите арктангенс `y / x`, используя знаки x и y для корректировки квадранта результата.

  **Результат:** арктангенс `y / x` в радианах или, если `x = 0`, либо `-Pi/2`, `0`, , либо `Pi/2`, в зависимости от значения `y`.

  **Форма вызова [`SDL_atan2`](../../docs/core_catalog/bindings/math.lm2#L37661):**

  ```lm2
  math\sdl\atan2(input_y input_x)
  ```

  <a id="worked-capi_7c1b6e066586510d"></a>
  **Пример на LMX · `SDL_atan2`**

  Вектор направлен на единицу вверх и на единицу вправо. Вертикальную координату передаём первой.

  ```lm2
  DirectionAngle:
      return: double
      run:
          double: vertical := 1.0
          double: horizontal := 1.0
          return: math\sdl\atan2(vertical horizontal)
  ```

  Угол с горизонталью равен π/4, примерно 0,7854 радиана.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение `z = atan2(x, y)` — `y = x tan(z)`, где квадрант z определяется на основе знаков x и y.

  Домен: `-INF <= x <= INF`, `-INF <= y <= INF`

  Диапазон: `-Pi <= y <= Pi`

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_atan2f для чисел с плавающей запятой single precision.

  Чтобы вычислить арктангенс одного значения, используйте SDL_atan.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atan2f
  са: SDL_atan
  са: SDL_tan

  </details>

  **Реализация C:** [SDL_stdlib.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-45)

  Источник: [SDL_stdinc.h:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4679) · [Адаптер LMX: math.lm2:37651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37651) · [SDL_stdinc.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4713) · [Адаптер LMX: math.lm2:37651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37651)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c1b6e066586510d).

  **По теме:** [DevDocs: atan2 (связанная операция C)](https://devdocs.io/c/numeric/math/atan2) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_atan2](https://wiki.libsdl.org/SDL3/SDL_atan2) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\atan2f`](../../docs/core_catalog/bindings/math.lm2#L37843)

  Вычислите арктангенс `y / x`, используя знаки x и y для корректировки квадранта результата.

  **Результат:** арктангенс `y / x` в радианах или, если `x = 0`, либо `-Pi/2`, `0`, , либо `Pi/2`, в зависимости от значения `y`.

  **Форма вызова [`SDL_atan2f`](../../docs/core_catalog/bindings/math.lm2#L37843):**

  ```lm2
  math\sdl\atan2f(input_y input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение `z = atan2(x, y)` — `y = x tan(z)`, где квадрант z определяется на основе знаков x и y.

  Домен: `-INF <= x <= INF`, `-INF <= y <= INF`

  Диапазон: `-Pi <= y <= Pi`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_atan2 для чисел с плавающей запятой double.

  Чтобы вычислить арктангенс одного значения, используйте SDL_atanf.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atan2
  са: SDL_atan
  са: SDL_tan

  </details>

  **Реализация C:** [SDL_stdlib.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-54)

  Источник: [SDL_stdinc.h:4715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4715) · [Адаптер LMX: math.lm2:37833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37833) · [SDL_stdinc.h:4749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4749) · [Адаптер LMX: math.lm2:37833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37833)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9df00d4294977000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_atan2f](https://wiki.libsdl.org/SDL3/SDL_atan2f) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\atanf`](../../docs/core_catalog/bindings/math.lm2#L37687)

  Вычислить арктангенс `x`.

  **Результат:** Арктангенс `x` в радианах или 0, если `x = 0`.

  **Форма вызова [`SDL_atanf`](../../docs/core_catalog/bindings/math.lm2#L37687):**

  ```lm2
  math\sdl\atanf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Равенство `y = atan(x)` означает, что `x = tan(y)`.

  Область определения: `-INF <= x <= INF`

  Область значений: `-Pi/2 <= y <= Pi/2`

  function работает со floating-point value single precision. Для двойной точности используйте SDL_atan.

  Для вычисления арктангенса y / x используйте SDL_atan2f.

  В разных версиях, на разных платформах и при разных конфигурациях function может использовать разные приближения. Поэтому при одинаковых входных данных результат может различаться на разных компьютерах и операционных системах, а также после обновления SDL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_atan
  См. также: SDL_atan2f
  См. также: SDL_tanf

  </details>

  **Реализация C:** [SDL_stdlib.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-36)

  Источник: [SDL_stdinc.h:4647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4647) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4677) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d7cca72ee289d82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_atanf](https://wiki.libsdl.org/SDL3/SDL_atanf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cos`](../../docs/core_catalog/bindings/math.lm2#L37519)

  Вычислите косинус `x`.

  **Результат:** косинус `x`.

  **Форма вызова [`SDL_cos`](../../docs/core_catalog/bindings/math.lm2#L37519):**

  ```lm2
  math\sdl\cos(input_x)
  ```

  <a id="worked-capi_05ceb9666eb3abe4"></a>
  **Пример на LMX · `SDL_cos`**

  Луч длиной 8 м наклонён на 60°. Найдём его горизонтальную проекцию, передав угол в радианах.

  ```lm2
  double: angle := 1.0471975512
  double: metres := 8.0 * math\sdl\cos(angle)
  ```

  Косинус угла равен 0,5. Проекция составит 4 м.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`

  Диапазон: `-1 <= y <= 1`

  Эта function работает со значениями с плавающей запятой точности double, используйте SDL_cosf для чисел с плавающей запятой single precision.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_cosf
  са: SDL_acos
  са: SDL_sin

  </details>

  **Реализация C:** [SDL_stdlib.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-157)

  Источник: [SDL_stdinc.h:4859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4859) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:4885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4885) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05ceb9666eb3abe4).

  **По теме:** [DevDocs: cos (связанная операция C)](https://devdocs.io/c/numeric/math/cos) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_cos](https://wiki.libsdl.org/SDL3/SDL_cos) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cosf`](../../docs/core_catalog/bindings/math.lm2#L37701)

  Вычислите косинус `x`.

  **Результат:** косинус `x`.

  **Форма вызова [`SDL_cosf`](../../docs/core_catalog/bindings/math.lm2#L37701):**

  ```lm2
  math\sdl\cosf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`

  Диапазон: `-1 <= y <= 1`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_cos для чисел с плавающей запятой double.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_cos
  са: SDL_acosf
  са: SDL_sinf

  </details>

  **Реализация C:** [SDL_stdlib.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-166)

  Источник: [SDL_stdinc.h:4887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4887) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4913) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8fe87ea73a1263b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_cosf](https://wiki.libsdl.org/SDL3/SDL_cosf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\sin`](../../docs/core_catalog/bindings/math.lm2#L37568)

  Вычислите синус `x`.

  **Результат:** синус `x`.

  **Форма вызова [`SDL_sin`](../../docs/core_catalog/bindings/math.lm2#L37568):**

  ```lm2
  math\sdl\sin(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`

  Диапазон: `-1 <= y <= 1`

  Эта function работает со значениями с плавающей запятой точности double, используйте SDL_sinf для чисел с плавающей запятой single precision.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_sinf
  са: SDL_asin
  са: SDL_cos

  </details>

  **Реализация C:** [SDL_stdlib.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-448)

  Источник: [SDL_stdinc.h:5640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5640) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:5666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5666) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b173df46fb211d1f).

  **По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_sin](https://wiki.libsdl.org/SDL3/SDL_sin) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\sinf`](../../docs/core_catalog/bindings/math.lm2#L37750)

  Вычислите синус `x`.

  **Результат:** синус `x`.

  **Форма вызова [`SDL_sinf`](../../docs/core_catalog/bindings/math.lm2#L37750):**

  ```lm2
  math\sdl\sinf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`

  Диапазон: `-1 <= y <= 1`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_sin для чисел с плавающей запятой double.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_sin
  са: SDL_asinf
  са: SDL_cosf

  </details>

  **Реализация C:** [SDL_stdlib.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-457)

  Источник: [SDL_stdinc.h:5668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5668) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:5694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5694) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7b4214873e771f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_sinf](https://wiki.libsdl.org/SDL3/SDL_sinf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\tan`](../../docs/core_catalog/bindings/math.lm2#L37582)

  Вычислите тангенс `x`.

  **Результат:** тангенс `x`.

  **Форма вызова [`SDL_tan`](../../docs/core_catalog/bindings/math.lm2#L37582):**

  ```lm2
  math\sdl\tan(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`

  Эта function работает со значениями с плавающей запятой точности double, используйте SDL_tanf для чисел с плавающей запятой single precision.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_tanf
  са: SDL_sin
  са: SDL_cos
  са: SDL_atan
  са: SDL_atan2

  </details>

  **Реализация C:** [SDL_stdlib.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-484)

  Источник: [SDL_stdinc.h:5748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5748) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:5776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5776) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_256735740e1c4b47).

  **По теме:** [DevDocs: tan (связанная операция C)](https://devdocs.io/c/numeric/math/tan) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_tan](https://wiki.libsdl.org/SDL3/SDL_tan) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\tanf`](../../docs/core_catalog/bindings/math.lm2#L37764)

  Вычислите тангенс `x`.

  **Результат:** тангенс `x`.

  **Форма вызова [`SDL_tanf`](../../docs/core_catalog/bindings/math.lm2#L37764):**

  ```lm2
  math\sdl\tanf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`

  Диапазон: `-INF <= y <= INF`

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_tan для чисел с плавающей запятой double.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_tan
  са: SDL_sinf
  са: SDL_cosf
  са: SDL_atanf
  са: SDL_atan2f

  </details>

  **Реализация C:** [SDL_stdlib.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-493)

  Источник: [SDL_stdinc.h:5778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5778) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:5806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5806) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c20da37238de5b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_tanf](https://wiki.libsdl.org/SDL3/SDL_tanf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\cephes\acos`](../../docs/core_catalog/bindings/math.lm2#L253)

  **Форма вызова [`lmx_cephes_acos`](../../docs/core_catalog/bindings/math.lm2#L253):**

  ```lm2
  math\cephes\acos(input_x)
  ```

  **Реализация C:** [asin.c:306 (acos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasin.c&lang=ru#line-306)

  Источник: [lmx_cephes.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-12) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_d0f76abc823ccaa5).

  **По теме:** [DevDocs: acos (связанная операция C)](https://devdocs.io/c/numeric/math/acos) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\acosh`](../../docs/core_catalog/bindings/math.lm2#L258)

  **Форма вызова [`lmx_cephes_acosh`](../../docs/core_catalog/bindings/math.lm2#L258):**

  ```lm2
  math\cephes\acosh(input_x)
  ```

  **Реализация C:** [acosh.c:137 (acosh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Facosh.c&lang=ru#line-137)

  Источник: [lmx_cephes.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-13) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_35a9f3429093c77c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\asin`](../../docs/core_catalog/bindings/math.lm2#L263)

  **Форма вызова [`lmx_cephes_asin`](../../docs/core_catalog/bindings/math.lm2#L263):**

  ```lm2
  math\cephes\asin(input_x)
  ```

  **Реализация C:** [asin.c:255 (asin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasin.c&lang=ru#line-255)

  Источник: [lmx_cephes.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_23f162730a07fe23).

  **По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\asinh`](../../docs/core_catalog/bindings/math.lm2#L511)

  **Форма вызова [`lmx_cephes_asinh`](../../docs/core_catalog/bindings/math.lm2#L511):**

  ```lm2
  math\cephes\asinh(input_xx)
  ```

  **Реализация C:** [asinh.c:123 (asinh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fasinh.c&lang=ru#line-123)

  Источник: [lmx_cephes.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-506) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4145cc15c4127cb7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\atan`](../../docs/core_catalog/bindings/math.lm2#L268)

  **Форма вызова [`lmx_cephes_atan`](../../docs/core_catalog/bindings/math.lm2#L268):**

  ```lm2
  math\cephes\atan(input_x)
  ```

  **Реализация C:** [atan.c:191 (atan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatan.c&lang=ru#line-191)

  Источник: [lmx_cephes.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a40fe436376db8ab).

  **По теме:** [DevDocs: atan (связанная операция C)](https://devdocs.io/c/numeric/math/atan) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\atan2`](../../docs/core_catalog/bindings/math.lm2#L557)

  **Форма вызова [`lmx_cephes_atan2`](../../docs/core_catalog/bindings/math.lm2#L557):**

  ```lm2
  math\cephes\atan2(input_y input_x)
  ```

  **Реализация C:** [atan.c:250 (atan2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatan.c&lang=ru#line-250)

  Источник: [lmx_cephes.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-550) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_24adec162d878b0d).

  **По теме:** [DevDocs: atan2 (связанная операция C)](https://devdocs.io/c/numeric/math/atan2) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\atanh`](../../docs/core_catalog/bindings/math.lm2#L273)

  **Форма вызова [`lmx_cephes_atanh`](../../docs/core_catalog/bindings/math.lm2#L273):**

  ```lm2
  math\cephes\atanh(input_x)
  ```

  **Реализация C:** [atanh.c:125 (atanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fatanh.c&lang=ru#line-125)

  Источник: [lmx_cephes.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-19) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_978f960de1e59f21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\cos`](../../docs/core_catalog/bindings/math.lm2#L288)

  **Форма вызова [`lmx_cephes_cos`](../../docs/core_catalog/bindings/math.lm2#L288):**

  ```lm2
  math\cephes\cos(input_x)
  ```

  **Реализация C:** [sin.c:297 (cos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=ru#line-297)

  Источник: [lmx_cephes.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_103ea02e017b27e8).

  **По теме:** [DevDocs: cos (связанная операция C)](https://devdocs.io/c/numeric/math/cos) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cosdg`](../../docs/core_catalog/bindings/math.lm2#L293)

  **Форма вызова [`lmx_cephes_cosdg`](../../docs/core_catalog/bindings/math.lm2#L293):**

  ```lm2
  math\cephes\cosdg(input_x)
  ```

  <a id="worked-capi_3b1a44b875dcf302"></a>
  **Пример на LMX · `lmx_cephes_cosdg`**

  Трос длиной 8 м наклонён к земле под углом 60°. Нужна длина его проекции на землю.

  ```lm2
  GroundDistance:
      return: double
      run:
          double: degrees := 60.0
          return: math\cephes\cosdg(degrees) * 8.0
  ```

  Проекция равна 4 м.

  **Реализация C:** [sindg.c:251 (cosdg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsindg.c&lang=ru#line-251)

  Источник: [lmx_cephes.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3b1a44b875dcf302).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cosh`](../../docs/core_catalog/bindings/math.lm2#L298)

  **Форма вызова [`lmx_cephes_cosh`](../../docs/core_catalog/bindings/math.lm2#L298):**

  ```lm2
  math\cephes\cosh(input_x)
  ```

  **Реализация C:** [cosh.c:58 (cosh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcosh.c&lang=ru#line-58)

  Источник: [lmx_cephes.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_762e6f1f1531a4a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cosm1`](../../docs/core_catalog/bindings/math.lm2#L303)

  **Форма вызова [`lmx_cephes_cosm1`](../../docs/core_catalog/bindings/math.lm2#L303):**

  ```lm2
  math\cephes\cosm1(input_x)
  ```

  **Реализация C:** [unity.c:128 (cosm1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=ru#line-128)

  Источник: [lmx_cephes.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_800edf20ab65f556).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cot`](../../docs/core_catalog/bindings/math.lm2#L308)

  **Форма вызова [`lmx_cephes_cot`](../../docs/core_catalog/bindings/math.lm2#L308):**

  ```lm2
  math\cephes\cot(input_x)
  ```

  **Реализация C:** [tan.c:219 (cot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftan.c&lang=ru#line-219)

  Источник: [lmx_cephes.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_20613088699937fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cotdg`](../../docs/core_catalog/bindings/math.lm2#L313)

  **Форма вызова [`lmx_cephes_cotdg`](../../docs/core_catalog/bindings/math.lm2#L313):**

  ```lm2
  math\cephes\cotdg(input_x)
  ```

  **Реализация C:** [tandg.c:171 (cotdg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftandg.c&lang=ru#line-171)

  Источник: [lmx_cephes.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ac1e6f999e920703).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\hypot`](../../docs/core_catalog/bindings/math.lm2#L522)

  **Форма вызова [`lmx_cephes_hypot`](../../docs/core_catalog/bindings/math.lm2#L522):**

  ```lm2
  math\cephes\hypot(input_x input_y)
  ```

  <a id="worked-capi_20a89ab2d387434d"></a>
  **Пример на LMX · `lmx_cephes_hypot`**

  Экран имеет ширину 12 см и высоту 5 см. Найдём диагональ.

  ```lm2
  ScreenDiagonal:
      return: double
      run:
          double: width := 12.0
          double: height := 5.0
          return: math\cephes\hypot(width height)
  ```

  Диагональ равна 13 см.

  **Реализация C:** [cmplx.c:453 (hypot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-453)

  Источник: [lmx_cephes.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-515) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_20a89ab2d387434d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\radian`](../../docs/core_catalog/bindings/math.lm2#L201)

  **Форма вызова [`lmx_cephes_radian`](../../docs/core_catalog/bindings/math.lm2#L201):**

  ```lm2
  math\cephes\radian(input_d input_m input_s)
  ```

  <a id="worked-capi_b34f901217b6203d"></a>
  **Пример на LMX · `lmx_cephes_radian`**

  Переведём прямой угол из градусов, минут и секунд в радианы.

  ```lm2
  QuarterTurn:
      return: double
      run:
          double: degrees := 90.0
          double: minutes := 0.0
          double: seconds := 0.0
          return: math\cephes\radian(degrees minutes seconds)
  ```

  Четверть оборота равна π/2, примерно 1,5708 радиана.

  **Реализация C:** [sin.c:382 (radian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=ru#line-382)

  Источник: [lmx_cephes.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-127) · [Адаптер LMX: math.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-192) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b34f901217b6203d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\sin`](../../docs/core_catalog/bindings/math.lm2#L443)

  **Форма вызова [`lmx_cephes_sin`](../../docs/core_catalog/bindings/math.lm2#L443):**

  ```lm2
  math\cephes\sin(input_x)
  ```

  **Реализация C:** [sin.c:217 (sin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsin.c&lang=ru#line-217)

  Источник: [lmx_cephes.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_094c01a96c8b3ba0).

  **По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\sindg`](../../docs/core_catalog/bindings/math.lm2#L448)

  **Форма вызова [`lmx_cephes_sindg`](../../docs/core_catalog/bindings/math.lm2#L448):**

  ```lm2
  math\cephes\sindg(input_x)
  ```

  <a id="worked-capi_e5fb67267e74e3fb"></a>
  **Пример на LMX · `lmx_cephes_sindg`**

  Лестница длиной 6 м образует с землёй угол 30°. Найдём высоту верхнего конца.

  ```lm2
  LadderHeight:
      return: double
      run:
          double: degrees := 30.0
          return: math\cephes\sindg(degrees) * 6.0
  ```

  Синус угла равен 0,5. Высота составляет 3 м.

  **Реализация C:** [sindg.c:186 (sindg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsindg.c&lang=ru#line-186)

  Источник: [lmx_cephes.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e5fb67267e74e3fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\sinh`](../../docs/core_catalog/bindings/math.lm2#L453)

  **Форма вызова [`lmx_cephes_sinh`](../../docs/core_catalog/bindings/math.lm2#L453):**

  ```lm2
  math\cephes\sinh(input_x)
  ```

  **Реализация C:** [sinh.c:111 (sinh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsinh.c&lang=ru#line-111)

  Источник: [lmx_cephes.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e158425d03ad201f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\tan`](../../docs/core_catalog/bindings/math.lm2#L463)

  **Форма вызова [`lmx_cephes_tan`](../../docs/core_catalog/bindings/math.lm2#L463):**

  ```lm2
  math\cephes\tan(input_x)
  ```

  **Реализация C:** [tan.c:199 (tan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftan.c&lang=ru#line-199)

  Источник: [lmx_cephes.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3ae68267f3453f3f).

  **По теме:** [DevDocs: tan (связанная операция C)](https://devdocs.io/c/numeric/math/tan) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\tandg`](../../docs/core_catalog/bindings/math.lm2#L468)

  **Форма вызова [`lmx_cephes_tandg`](../../docs/core_catalog/bindings/math.lm2#L468):**

  ```lm2
  math\cephes\tandg(input_x)
  ```

  <a id="worked-capi_7997c922227d0171"></a>
  **Пример на LMX · `lmx_cephes_tandg`**

  Горизонтальный отрезок длиной 3 м проходит под склоном в 45°. Найдём перепад высот.

  ```lm2
  RampRise:
      return: double
      run:
          double: degrees := 45.0
          return: math\cephes\tandg(degrees) * 3.0
  ```

  Тангенс 45° равен 1, поэтому перепад составляет 3 м.

  **Реализация C:** [tandg.c:163 (tandg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftandg.c&lang=ru#line-163)

  Источник: [lmx_cephes.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7997c922227d0171).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\tanh`](../../docs/core_catalog/bindings/math.lm2#L473)

  **Форма вызова [`lmx_cephes_tanh`](../../docs/core_catalog/bindings/math.lm2#L473):**

  ```lm2
  math\cephes\tanh(input_x)
  ```

  **Реализация C:** [tanh.c:107 (tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Ftanh.c&lang=ru#line-107)

  Источник: [lmx_cephes.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-141) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3f7b99dcac384602).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `b`, `c`, `n`, `nn`, `v` | Аргумент, степень, порядок или параметры функции: `pow(x, y)` вычисляет `x^y`; `n`/`nn`/`v` задают порядок Bessel, а `a`/`b`/`c` — параметры beta, gamma и гипергеометрических функций. |
| `ai`, `aip`, `bi`, `bip` | Четыре результата `airy`: Ai, её производная, Bi и её производная. |
| `y0` | Вероятность для обратной дополненной неполной gamma-функции `igami`. |
| `ret`, `err` | `ret` получает результат сложения или умножения с проверкой переполнения; `err` — оценку ошибки гипергеометрической функции. |
| `sign`, `type` | В `expx2` отрицательный `sign` выбирает `exp(−x²)`, иначе вычисляется `exp(x²)`. `type` выбирает поправку сходимости в `hyp2f0`. |

- [`math\exp`](../../docs/core_catalog/bindings/math.lm2#L37526)

  Вычислите экспоненту `x`.

  **Результат:** значение `e^x`.

  **Форма вызова [`SDL_exp`](../../docs/core_catalog/bindings/math.lm2#L37526):**

  ```lm2
  math\sdl\exp(input_x)
  ```

  <a id="worked-capi_1a35528d0998d0fe"></a>
  **Пример на LMX · `SDL_exp`**

  Величина убывает по экспоненте. Какая доля останется за одну постоянную времени?

  ```lm2
  RemainingShare:
      return: double
      run:
          double: exponent := -1.0
          return: math\sdl\exp(exponent)
  ```

  Останется примерно 0,3679 исходного значения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение `y = exp(x)` — `y = e^x`, где `e` — основание натурального логарифма. Обратным является натуральный логарифм SDL_log.

  Домен: `-INF <= x <= INF`

  Диапазон: `0 <= y <= INF`

  Вывод будет переполнен, если `exp(x)` слишком велик для представления.

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_expf для чисел с плавающей запятой single precision.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_expf
  са: SDL_log

  </details>

  **Реализация C:** [SDL_stdlib.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-175)

  Источник: [SDL_stdinc.h:4915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4915) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:4945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4945) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a35528d0998d0fe).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_exp](https://wiki.libsdl.org/SDL3/SDL_exp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\expf`](../../docs/core_catalog/bindings/math.lm2#L37708)

  Вычислите экспоненту `x`.

  **Результат:** значение `e^x`.

  **Форма вызова [`SDL_expf`](../../docs/core_catalog/bindings/math.lm2#L37708):**

  ```lm2
  math\sdl\expf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определение `y = exp(x)` — `y = e^x`, где `e` — основание натурального логарифма. Обратным является натуральный логарифм SDL_logf.

  Домен: `-INF <= x <= INF`

  Диапазон: `0 <= y <= INF`

  Вывод будет переполнен, если `exp(x)` слишком велик для представления.

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_exp для чисел с плавающей запятой double.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_exp
  са: SDL_logf

  </details>

  **Реализация C:** [SDL_stdlib.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-184)

  Источник: [SDL_stdinc.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4947) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:4977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4977) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_662b52111ee7bb69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_expf](https://wiki.libsdl.org/SDL3/SDL_expf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\log`](../../docs/core_catalog/bindings/math.lm2#L37547)

  Вычислите натуральный логарифм `x`.

  **Результат:** натуральный логарифм `x`.

  **Форма вызова [`SDL_log`](../../docs/core_catalog/bindings/math.lm2#L37547):**

  ```lm2
  math\sdl\log(input_x)
  ```

  <a id="worked-capi_825ccdf3542c4810"></a>
  **Пример на LMX · `SDL_log`**

  При непрерывном росте с единичным коэффициентом время удвоения задаёт натуральный логарифм двух.

  ```lm2
  DoublingInterval:
      return: double
      run:
          double: ratio := 2.0
          return: math\sdl\log(ratio)
  ```

  Удвоение займёт примерно 0,6931 единицы времени.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `0 < x <= INF`

  Диапазон: `-INF <= y <= INF`

  Если `x` меньше или равен 0, это ошибка.

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_logf для чисел с плавающей запятой single precision.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_logf
  са: SDL_log10
  са: SDL_exp

  </details>

  **Реализация C:** [SDL_stdlib.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-309)

  Источник: [SDL_stdinc.h:5251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5251) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:5279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5279) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_825ccdf3542c4810).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_log](https://wiki.libsdl.org/SDL3/SDL_log) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\log10`](../../docs/core_catalog/bindings/math.lm2#L37554)

  Вычислите логарифм по основанию 10 от `x`.

  **Результат:** логарифм `x`.

  **Форма вызова [`SDL_log10`](../../docs/core_catalog/bindings/math.lm2#L37554):**

  ```lm2
  math\sdl\log10(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `0 < x <= INF`

  Диапазон: `-INF <= y <= INF`

  Если `x` меньше или равен 0, это ошибка.

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_log10f для чисел с плавающей запятой single precision.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать другое значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_log10f
  са: SDL_log
  са: SDL_pow

  </details>

  **Реализация C:** [SDL_stdlib.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-327)

  Источник: [SDL_stdinc.h:5310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5310) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:5338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5338) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb6c2e16ee969c36).

  **По теме:** [DevDocs: log10 (связанная операция C)](https://devdocs.io/c/numeric/math/log10) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_log10](https://wiki.libsdl.org/SDL3/SDL_log10) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\log10f`](../../docs/core_catalog/bindings/math.lm2#L37729)

  Вычислите логарифм по основанию 10 от `x`.

  **Результат:** логарифм `x`.

  **Форма вызова [`SDL_log10f`](../../docs/core_catalog/bindings/math.lm2#L37729):**

  ```lm2
  math\sdl\log10f(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `0 < x <= INF`

  Диапазон: `-INF <= y <= INF`

  Если `x` меньше или равен 0, это ошибка.

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_log10 для чисел с плавающей запятой double.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. то есть он может возвращать разное значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_log10
  са: SDL_logf
  са: SDL_powf

  </details>

  **Реализация C:** [SDL_stdlib.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-336)

  Источник: [SDL_stdinc.h:5340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5340) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5368) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_517d3d24100297d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_log10f](https://wiki.libsdl.org/SDL3/SDL_log10f) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\logf`](../../docs/core_catalog/bindings/math.lm2#L37736)

  Вычислите натуральный логарифм `x`.

  **Результат:** натуральный логарифм `x`.

  **Форма вызова [`SDL_logf`](../../docs/core_catalog/bindings/math.lm2#L37736):**

  ```lm2
  math\sdl\logf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `0 < x <= INF`

  Диапазон: `-INF <= y <= INF`

  Если `x` меньше или равен 0, это ошибка.

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_log для чисел с плавающей запятой double.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. то есть он может возвращать разное значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_log
  са: SDL_expf

  </details>

  **Реализация C:** [SDL_stdlib.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-318)

  Источник: [SDL_stdinc.h:5281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5281) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5308) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80a7b2204e2fa6c8).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_logf](https://wiki.libsdl.org/SDL3/SDL_logf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\pow`](../../docs/core_catalog/bindings/math.lm2#L37647)

  Возведите `x` в степень `y`.

  **Результат:** `x` возведен в степень `y`.

  **Форма вызова [`SDL_pow`](../../docs/core_catalog/bindings/math.lm2#L37647):**

  ```lm2
  math\sdl\pow(input_x input_y)
  ```

  <a id="worked-capi_5c9cb8ccd0e102ae"></a>
  **Пример на LMX · `SDL_pow`**

  Значение дважды увеличили в полтора раза.

  ```lm2
  CompoundGrowth:
      return: double
      run:
          double: factor := 1.5
          double: periods := 2.0
          return: math\sdl\pow(factor periods)
  ```

  Итоговое значение в 2,25 раза больше исходного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`, `-INF <= y <= INF`

  Диапазон: `-INF <= z <= INF`

  Если `y` является основанием натурального логарифма (e), рассмотрите возможность использования вместо него SDL_exp.

  Эта function работает со значениями с плавающей запятой точностью double, используйте SDL_powf для чисел с плавающей запятой single precision.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать разное значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_powf
  са: SDL_exp
  са: SDL_log

  </details>

  **Реализация C:** [SDL_stdlib.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-366)

  Источник: [SDL_stdinc.h:5410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5410) · [Адаптер LMX: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37622) · [SDL_stdinc.h:5440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5440) · [Адаптер LMX: math.lm2:37622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c9cb8ccd0e102ae).

  **По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_pow](https://wiki.libsdl.org/SDL3/SDL_pow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\powf`](../../docs/core_catalog/bindings/math.lm2#L37829)

  Возведите `x` в степень `y`.

  **Результат:** `x` возведен в степень `y`.

  **Форма вызова [`SDL_powf`](../../docs/core_catalog/bindings/math.lm2#L37829):**

  ```lm2
  math\sdl\powf(input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Домен: `-INF <= x <= INF`, `-INF <= y <= INF`

  Диапазон: `-INF <= z <= INF`

  Если `y` является основанием натурального логарифма (e), рассмотрите возможность использования вместо него SDL_exp.

  Эта function работает со значениями с плавающей запятой single precision, используйте SDL_pow для чисел с плавающей запятой double.

  Эта function может использовать разное приближение в разных версиях, платформах и конфигурациях. т. е. он может возвращать разное значение при одних и тех же входных данных на разных машинах или в разных операционных системах, или если SDL обновлен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_pow
  са: SDL_expf
  са: SDL_logf

  </details>

  **Реализация C:** [SDL_stdlib.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-375)

  Источник: [SDL_stdinc.h:5442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5442) · [Адаптер LMX: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37804) · [SDL_stdinc.h:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5472) · [Адаптер LMX: math.lm2:37804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37804)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb339d9740740de7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_powf](https://wiki.libsdl.org/SDL3/SDL_powf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\size_add_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L37927)

  Добавьте два integer, проверив переполнение.

  **Результат:** false при переполнении, true, если результат добавляется без переполнения.

  **Форма вызова [`SDL_size_add_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L37927):**

  ```lm2
  math\sdl\size_add_check_overflow(input_a input_b input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `a + b` переполнится, верните false.

  В противном случае сохраните `a + b` через ret и верните true.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_stdinc.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6134) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916)

  Источник: [SDL_stdinc.h:6117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6117) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916) · [SDL_stdinc.h:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6134) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e49291e35864a44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_size_add_check_overflow](https://wiki.libsdl.org/SDL3/SDL_size_add_check_overflow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L37936)

  Это необходимо обернуть строкой, а не прямым #define, как и вызов __builtin_mul_overflow() выше.

  **Форма вызова [`SDL_size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L37936):**

  ```lm2
  math\sdl\size_add_check_overflow_builtin(input_a input_b input_ret)
  ```

  **Реализация в заголовке:** [SDL_stdinc.h:6147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6147) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916)

  Источник: [SDL_stdinc.h:6145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6145) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916) · [SDL_stdinc.h:6147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6147) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcd709730f631ad8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\size_mul_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L37945)

  Умножьте два integer, проверив на переполнение.

  **Результат:** false при переполнении, true, если результат умножается без переполнения.

  **Форма вызова [`SDL_size_mul_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L37945):**

  ```lm2
  math\sdl\size_mul_check_overflow(input_a input_b input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `a * b` переполнится, верните false.

  В противном случае сохраните `a * b` через ret и верните true.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_stdinc.h:6095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6095) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916)

  Источник: [SDL_stdinc.h:6078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6078) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916) · [SDL_stdinc.h:6095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6095) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b3c71e9704cbe86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_size_mul_check_overflow](https://wiki.libsdl.org/SDL3/SDL_size_mul_check_overflow) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L37954)

  Это необходимо обернуть строкой, а не прямым #define, поскольку __builtin_mul_overflow() является универсальным по type, но мы хотим быть последовательными в интерпретации a и b как size_t.

  **Форма вызова [`SDL_size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L37954):**

  ```lm2
  math\sdl\size_mul_check_overflow_builtin(input_a input_b input_ret)
  ```

  **Реализация в заголовке:** [SDL_stdinc.h:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6109) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916)

  Источник: [SDL_stdinc.h:6106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6106) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916) · [SDL_stdinc.h:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-6109) · [Адаптер LMX: math.lm2:37916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37916)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0cdbe3944ea49f52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\sqrt`](../../docs/core_catalog/bindings/math.lm2#L37575)

  Вычислить квадратный корень из `x`.

  **Результат:** Квадратный корень из `x`.

  **Пример LMX:**

  ```lm2
  math\sdl\sqrt(81.0)
  ```

  Ожидаемый результат — `9.0`.

  **Форма вызова [`SDL_sqrt`](../../docs/core_catalog/bindings/math.lm2#L37575):**

  ```lm2
  math\sdl\sqrt(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Область определения: `0 <= x <= INF`

  Область значений: `0 <= y <= INF`

  function работает со floating-point value double precision. Для single precision используйте SDL_sqrtf.

  В разных версиях, на разных платформах и при разных конфигурациях function может использовать разные приближения. Поэтому при одинаковых входных данных результат может различаться на разных компьютерах и операционных системах, а также после обновления SDL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_sqrtf

  </details>

  **Реализация C:** [SDL_stdlib.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-466)

  Источник: [SDL_stdinc.h:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5696) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484) · [SDL_stdinc.h:5720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5720) · [Адаптер LMX: math.lm2:37484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7cd9ed001749fd0e).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_sqrt](https://wiki.libsdl.org/SDL3/SDL_sqrt) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\sqrtf`](../../docs/core_catalog/bindings/math.lm2#L37757)

  Вычислить квадратный корень из `x`.

  **Результат:** Квадратный корень из `x`.

  **Форма вызова [`SDL_sqrtf`](../../docs/core_catalog/bindings/math.lm2#L37757):**

  ```lm2
  math\sdl\sqrtf(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Область определения: `0 <= x <= INF`

  Область значений: `0 <= y <= INF`

  function работает со floating-point value single precision. Для double precision используйте SDL_sqrt.

  В разных версиях, на разных платформах и при разных конфигурациях function может использовать разные приближения. Поэтому при одинаковых входных данных результат может различаться на разных компьютерах и операционных системах, а также после обновления SDL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  См. также: SDL_sqrt

  </details>

  **Реализация C:** [SDL_stdlib.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-475)

  Источник: [SDL_stdinc.h:5722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5722) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666) · [SDL_stdinc.h:5746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5746) · [Адаптер LMX: math.lm2:37666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-37666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_187058960e793da9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_sqrtf](https://wiki.libsdl.org/SDL3/SDL_sqrtf) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`math\airy`](../../docs/core_catalog/bindings/math.lm2#L708)

  **Форма вызова [`lmx_cephes_airy`](../../docs/core_catalog/bindings/math.lm2#L708):**

  ```lm2
  math\cephes\airy(input_x input_ai input_aip input_bi input_bip)
  ```

  **Реализация C:** [airy.c:838 (airy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fairy.c&lang=ru#line-838)

  Источник: [lmx_cephes.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-695) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4471672649e43562).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\beta`](../../docs/core_catalog/bindings/math.lm2#L83)

  **Форма вызова [`lmx_cephes_beta`](../../docs/core_catalog/bindings/math.lm2#L83):**

  ```lm2
  math\cephes\beta(input_a input_b)
  ```

  <a id="worked-capi_3d4cb6851988156f"></a>
  **Пример на LMX · `lmx_cephes_beta`**

  При двух единичных параметрах подынтегральная функция бета-интеграла постоянна.

  ```lm2
  UniformWeight:
      return: double
      run:
          double: first := 1.0
          double: second := 1.0
          return: math\cephes\beta(first second)
  ```

  Интеграл единицы от 0 до 1 равен 1.

  **Реализация C:** [beta.c:80 (beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fmisc%2Fbeta.c&lang=ru#line-80)

  Источник: [lmx_cephes.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-76) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3d4cb6851988156f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cbrt`](../../docs/core_catalog/bindings/math.lm2#L278)

  **Форма вызова [`lmx_cephes_cbrt`](../../docs/core_catalog/bindings/math.lm2#L278):**

  ```lm2
  math\cephes\cbrt(input_x)
  ```

  <a id="worked-capi_86d2aa733a3ead84"></a>
  **Пример на LMX · `lmx_cephes_cbrt`**

  Объём кубической коробки равен 125 см³.

  ```lm2
  CubeEdge:
      return: double
      run:
          double: volume := 125.0
          return: math\cephes\cbrt(volume)
  ```

  Длина ребра равна 5 см.

  **Реализация C:** [cbrt.c:61 (cbrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcbrt.c&lang=ru#line-61)

  Источник: [lmx_cephes.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_86d2aa733a3ead84).

  **По теме:** [DevDocs: cbrt (связанная операция C)](https://devdocs.io/c/numeric/math/cbrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\erf`](../../docs/core_catalog/bindings/math.lm2#L318)

  **Пример LMX:**

  ```lm2
  math\cephes\erf(0.0)
  ```

  Ожидаемый результат — `0.0`.

  **Форма вызова [`lmx_cephes_erf`](../../docs/core_catalog/bindings/math.lm2#L318):**

  ```lm2
  math\cephes\erf(input_x)
  ```

  **Реализация C:** [ndtr.c:513 (erf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=ru#line-513)

  Источник: [lmx_cephes.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_24f08cafb8396540).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\erfc`](../../docs/core_catalog/bindings/math.lm2#L30)

  **Форма вызова [`lmx_cephes_erfc`](../../docs/core_catalog/bindings/math.lm2#L30):**

  ```lm2
  math\cephes\erfc(input_a)
  ```

  **Реализация C:** [ndtr.c:435 (erfc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=ru#line-435)

  Источник: [lmx_cephes.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:25](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2244a9b566f386bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\exp`](../../docs/core_catalog/bindings/math.lm2#L323)

  **Форма вызова [`lmx_cephes_exp`](../../docs/core_catalog/bindings/math.lm2#L323):**

  ```lm2
  math\cephes\exp(input_x)
  ```

  **Реализация C:** [exp.c:154 (exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp.c&lang=ru#line-154)

  Источник: [lmx_cephes.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3a27dd670e4aa6a9).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\exp10`](../../docs/core_catalog/bindings/math.lm2#L328)

  **Форма вызова [`lmx_cephes_exp10`](../../docs/core_catalog/bindings/math.lm2#L328):**

  ```lm2
  math\cephes\exp10(input_x)
  ```

  <a id="worked-capi_97202826a3bde671"></a>
  **Пример на LMX · `lmx_cephes_exp10`**

  Приставка «кило» означает множитель десять в третьей степени.

  ```lm2
  KilometreInMetres:
      return: double
      run:
          double: exponent := 3.0
          return: math\cephes\exp10(exponent)
  ```

  Один километр содержит 1000 метров.

  **Реализация C:** [exp10.c:173 (exp10)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp10.c&lang=ru#line-173)

  Источник: [lmx_cephes.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_97202826a3bde671).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\exp2`](../../docs/core_catalog/bindings/math.lm2#L333)

  **Форма вызова [`lmx_cephes_exp2`](../../docs/core_catalog/bindings/math.lm2#L333):**

  ```lm2
  math\cephes\exp2(input_x)
  ```

  <a id="worked-capi_c88e9af4ff5e26f6"></a>
  **Пример на LMX · `lmx_cephes_exp2`**

  На код цвета отведено 8 бит. Сколько разных цветов можно обозначить?

  ```lm2
  ColorCount:
      return: double
      run:
          double: bits := 8.0
          return: math\cephes\exp2(bits)
  ```

  Восемь двоичных разрядов дают 256 кодов.

  **Реализация C:** [exp2.c:137 (exp2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fexp2.c&lang=ru#line-137)

  Источник: [lmx_cephes.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c88e9af4ff5e26f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\expm1`](../../docs/core_catalog/bindings/math.lm2#L338)

  **Форма вызова [`lmx_cephes_expm1`](../../docs/core_catalog/bindings/math.lm2#L338):**

  ```lm2
  math\cephes\expm1(input_x)
  ```

  **Реализация C:** [unity.c:89 (expm1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=ru#line-89)

  Источник: [lmx_cephes.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_967acf6696dc27a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\expx2`](../../docs/core_catalog/bindings/math.lm2#L656)

  **Форма вызова [`lmx_cephes_expx2`](../../docs/core_catalog/bindings/math.lm2#L656):**

  ```lm2
  math\cephes\expx2(input_x input_sign)
  ```

  **Реализация C:** [expx2.c:61 (expx2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fexpx2.c&lang=ru#line-61)

  Источник: [lmx_cephes.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-649) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_0bbde0c5eb7d50c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\gamma`](../../docs/core_catalog/bindings/math.lm2#L353)

  **Форма вызова [`lmx_cephes_gamma`](../../docs/core_catalog/bindings/math.lm2#L353):**

  ```lm2
  math\cephes\gamma(input_x)
  ```

  <a id="worked-capi_6bf54a6c5d8fab87"></a>
  **Пример на LMX · `lmx_cephes_gamma`**

  Сколькими способами можно расставить пять разных книг? Используем равенство Γ(6) = 5!.

  ```lm2
  Permutations:
      return: double
      run:
          double: argument := 6.0
          return: math\cephes\gamma(argument)
  ```

  Для пяти книг есть 120 перестановок.

  **Реализация C:** [gamma.c:324 (gamma)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgamma.c&lang=ru#line-324)

  Источник: [lmx_cephes.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_6bf54a6c5d8fab87).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-gamma-factorial"></a>
  **Число перестановок через гамма-функцию**

  Пять различных задач можно расставить в 5! порядках. Для положительного целого n гамма-функция удовлетворяет Γ(n+1)=n!, поэтому вычислим Γ(6). Дополнительно проверим значение Γ(1/2), равное √π.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesGammaFactorial:
      return: int
      run:
          double: orders := math\gamma(6.0)
          double: half := math\gamma(0.5)
          Standard\assert(orders = 120.0)
          Standard\assert(math\fabs(half - math\sqrt(3.14159265358979323846)) < 1e-12)
          Standard\puts("permutations of five tasks = 120")
          return: 0
  ```

  Получается 120 порядков. Проверка полуцелого аргумента показывает, что гамма-функция продолжает факториал на нецелые значения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-gamma-factorial.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-gamma-factorial.lm3&lang=ru&ref=main#line-1)

- [`math\hyp2f0`](../../docs/core_catalog/bindings/math.lm2#L621)

  **Форма вызова [`lmx_cephes_hyp2f0`](../../docs/core_catalog/bindings/math.lm2#L621):**

  ```lm2
  math\cephes\hyp2f0(input_a input_b input_x input_type input_err)
  ```

  **Реализация C:** [hyperg.c:288 (hyp2f0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyperg.c&lang=ru#line-288)

  Источник: [lmx_cephes.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-605) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c15fae9fbbe95bd2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\hyp2f1`](../../docs/core_catalog/bindings/math.lm2#L107)

  **Форма вызова [`lmx_cephes_hyp2f1`](../../docs/core_catalog/bindings/math.lm2#L107):**

  ```lm2
  math\cephes\hyp2f1(input_a input_b input_c input_x)
  ```

  **Реализация C:** [hyp2f1.c:111 (hyp2f1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyp2f1.c&lang=ru#line-111)

  Источник: [lmx_cephes.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-79) · [Адаптер LMX: math.lm2:93](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-93) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_50287f84c7eb321c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\hyperg`](../../docs/core_catalog/bindings/math.lm2#L143)

  **Форма вызова [`lmx_cephes_hyperg`](../../docs/core_catalog/bindings/math.lm2#L143):**

  ```lm2
  math\cephes\hyperg(input_a input_b input_x)
  ```

  **Реализация C:** [hyperg.c:87 (hyperg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fhyperg.c&lang=ru#line-87)

  Источник: [lmx_cephes.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2ab82dd99bb7d232).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\i0`](../../docs/core_catalog/bindings/math.lm2#L358)

  **Форма вызова [`lmx_cephes_i0`](../../docs/core_catalog/bindings/math.lm2#L358):**

  ```lm2
  math\cephes\i0(input_x)
  ```

  **Реализация C:** [i0.c:362 (i0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi0.c&lang=ru#line-362)

  Источник: [lmx_cephes.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7b69cf027ab912fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\i0e`](../../docs/core_catalog/bindings/math.lm2#L363)

  **Форма вызова [`lmx_cephes_i0e`](../../docs/core_catalog/bindings/math.lm2#L363):**

  ```lm2
  math\cephes\i0e(input_x)
  ```

  **Реализация C:** [i0.c:382 (i0e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi0.c&lang=ru#line-382)

  Источник: [lmx_cephes.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_59ef14d2fa826279).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\i1`](../../docs/core_catalog/bindings/math.lm2#L368)

  **Форма вызова [`lmx_cephes_i1`](../../docs/core_catalog/bindings/math.lm2#L368):**

  ```lm2
  math\cephes\i1(input_x)
  ```

  **Реализация C:** [i1.c:362 (i1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi1.c&lang=ru#line-362)

  Источник: [lmx_cephes.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b394033154b56874).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\i1e`](../../docs/core_catalog/bindings/math.lm2#L373)

  **Форма вызова [`lmx_cephes_i1e`](../../docs/core_catalog/bindings/math.lm2#L373):**

  ```lm2
  math\cephes\i1e(input_x)
  ```

  **Реализация C:** [i1.c:384 (i1e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fi1.c&lang=ru#line-384)

  Источник: [lmx_cephes.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-85) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_f40f329e00ddff66).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\igam`](../../docs/core_catalog/bindings/math.lm2#L154)

  **Форма вызова [`lmx_cephes_igam`](../../docs/core_catalog/bindings/math.lm2#L154):**

  ```lm2
  math\cephes\igam(input_a input_x)
  ```

  **Реализация C:** [igam.c:176 (igam)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figam.c&lang=ru#line-176)

  Источник: [lmx_cephes.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-147) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ed9f71827176b4eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\igamc`](../../docs/core_catalog/bindings/math.lm2#L160)

  **Форма вызова [`lmx_cephes_igamc`](../../docs/core_catalog/bindings/math.lm2#L160):**

  ```lm2
  math\cephes\igamc(input_a input_x)
  ```

  **Реализация C:** [igam.c:101 (igamc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figam.c&lang=ru#line-101)

  Источник: [lmx_cephes.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-87) · [Адаптер LMX: math.lm2:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-147) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ff5664c65ac90418).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\igami`](../../docs/core_catalog/bindings/math.lm2#L46)

  **Форма вызова [`lmx_cephes_igami`](../../docs/core_catalog/bindings/math.lm2#L46):**

  ```lm2
  math\cephes\igami(input_a input_y0)
  ```

  **Реализация C:** [igami.c:66 (igami)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Figami.c&lang=ru#line-66)

  Источник: [lmx_cephes.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:39](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_30214e8682b4a6d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\iv`](../../docs/core_catalog/bindings/math.lm2#L232)

  **Форма вызова [`lmx_cephes_iv`](../../docs/core_catalog/bindings/math.lm2#L232):**

  ```lm2
  math\cephes\iv(input_v input_x)
  ```

  **Реализация C:** [iv.c:68 (iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fiv.c&lang=ru#line-68)

  Источник: [lmx_cephes.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-225) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4c2d3f6dc47dd96f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\j0`](../../docs/core_catalog/bindings/math.lm2#L378)

  **Форма вызова [`lmx_cephes_j0`](../../docs/core_catalog/bindings/math.lm2#L378):**

  ```lm2
  math\cephes\j0(input_x)
  ```

  **Реализация C:** [j0.c:475 (j0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj0.c&lang=ru#line-475)

  Источник: [lmx_cephes.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_616cc384f435c862).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-bessel-radial-node"></a>
  **Первый узел радиального профиля**

  Радиальный профиль круглой мембраны описан функцией Бесселя J₀. В центре его нормированная амплитуда равна единице. Проверим первый узел профиля при безразмерном радиусе 2,4048255577 и смену знака по обе стороны от него.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesBesselRadialNode:
      return: int
      run:
          double: node := 2.4048255576957728
          Standard\assert(math\j0(0.0) = 1.0)
          Standard\assert(math\fabs(math\j0(node)) < 1e-12)
          Standard\assert(math\j0(2.0) > 0.0)
          Standard\assert(math\j0(3.0) < 0.0)
          Standard\puts("first radial node = 2.4048255577")
          return: 0
  ```

  J₀(0)=1, значение в узле близко к нулю, а между радиусами 2 и 3 знак меняется с плюса на минус. Это позволяет отделить центральную область профиля от следующего кольца.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-bessel-radial-node.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-bessel-radial-node.lm3&lang=ru&ref=main#line-1)

- [`math\j1`](../../docs/core_catalog/bindings/math.lm2#L383)

  **Форма вызова [`lmx_cephes_j1`](../../docs/core_catalog/bindings/math.lm2#L383):**

  ```lm2
  math\cephes\j1(input_x)
  ```

  **Реализация C:** [j1.c:461 (j1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj1.c&lang=ru#line-461)

  Источник: [lmx_cephes.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-95) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fde57f70be327a65).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\jn`](../../docs/core_catalog/bindings/math.lm2#L816)

  **Форма вызова [`lmx_cephes_jn`](../../docs/core_catalog/bindings/math.lm2#L816):**

  ```lm2
  math\cephes\jn(input_n input_x)
  ```

  **Реализация C:** [jn.c:58 (jn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fjn.c&lang=ru#line-58)

  Источник: [lmx_cephes.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-96) · [Адаптер LMX: math.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-809) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_017328047092df67).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\jv`](../../docs/core_catalog/bindings/math.lm2#L212)

  **Форма вызова [`lmx_cephes_jv`](../../docs/core_catalog/bindings/math.lm2#L212):**

  ```lm2
  math\cephes\jv(input_n input_x)
  ```

  **Реализация C:** [jv.c:92 (jv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fjv.c&lang=ru#line-92)

  Источник: [lmx_cephes.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-205) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fbe34eb57b8fec77).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\k0`](../../docs/core_catalog/bindings/math.lm2#L388)

  **Форма вызова [`lmx_cephes_k0`](../../docs/core_catalog/bindings/math.lm2#L388):**

  ```lm2
  math\cephes\k0(input_x)
  ```

  **Реализация C:** [k0.c:288 (k0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk0.c&lang=ru#line-288)

  Источник: [lmx_cephes.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8a8f219dc59e0f23).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\k0e`](../../docs/core_catalog/bindings/math.lm2#L393)

  **Форма вызова [`lmx_cephes_k0e`](../../docs/core_catalog/bindings/math.lm2#L393):**

  ```lm2
  math\cephes\k0e(input_x)
  ```

  **Реализация C:** [k0.c:313 (k0e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk0.c&lang=ru#line-313)

  Источник: [lmx_cephes.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7783b2f99901ada6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\k1`](../../docs/core_catalog/bindings/math.lm2#L398)

  **Форма вызова [`lmx_cephes_k1`](../../docs/core_catalog/bindings/math.lm2#L398):**

  ```lm2
  math\cephes\k1(input_x)
  ```

  **Реализация C:** [k1.c:291 (k1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk1.c&lang=ru#line-291)

  Источник: [lmx_cephes.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_082329147ff27dab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\k1e`](../../docs/core_catalog/bindings/math.lm2#L403)

  **Форма вызова [`lmx_cephes_k1e`](../../docs/core_catalog/bindings/math.lm2#L403):**

  ```lm2
  math\cephes\k1e(input_x)
  ```

  **Реализация C:** [k1.c:316 (k1e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fk1.c&lang=ru#line-316)

  Источник: [lmx_cephes.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-101) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fe3606bfbf803200).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\kn`](../../docs/core_catalog/bindings/math.lm2#L794)

  **Форма вызова [`lmx_cephes_kn`](../../docs/core_catalog/bindings/math.lm2#L794):**

  ```lm2
  math\cephes\kn(input_nn input_x)
  ```

  **Реализация C:** [kn.c:94 (kn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fkn.c&lang=ru#line-94)

  Источник: [lmx_cephes.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-787) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_1f8627eb51453e62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\lbeta`](../../docs/core_catalog/bindings/math.lm2#L89)

  **Форма вызова [`lmx_cephes_lbeta`](../../docs/core_catalog/bindings/math.lm2#L89):**

  ```lm2
  math\cephes\lbeta(input_a input_b)
  ```

  **Реализация C:** [beta.c:140 (lbeta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fmisc%2Fbeta.c&lang=ru#line-140)

  Источник: [lmx_cephes.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-76) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c9fb036b4deff8fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\lgam`](../../docs/core_catalog/bindings/math.lm2#L408)

  **Форма вызова [`lmx_cephes_lgam`](../../docs/core_catalog/bindings/math.lm2#L408):**

  ```lm2
  math\cephes\lgam(input_x)
  ```

  **Реализация C:** [gamma.c:577 (lgam)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgamma.c&lang=ru#line-577)

  Источник: [lmx_cephes.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_80a79e8e9c782b07).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\log`](../../docs/core_catalog/bindings/math.lm2#L413)

  **Форма вызова [`lmx_cephes_log`](../../docs/core_catalog/bindings/math.lm2#L413):**

  ```lm2
  math\cephes\log(input_x)
  ```

  **Реализация C:** [log.c:209 (log)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog.c&lang=ru#line-209)

  Источник: [lmx_cephes.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b3a357fa97b30a34).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\log10`](../../docs/core_catalog/bindings/math.lm2#L418)

  **Форма вызова [`lmx_cephes_log10`](../../docs/core_catalog/bindings/math.lm2#L418):**

  ```lm2
  math\cephes\log10(input_x)
  ```

  <a id="worked-capi_edf5bff2e4c2e8d0"></a>
  **Пример на LMX · `lmx_cephes_log10`**

  Во сколько десятичных порядков укладывается отношение 10 000 к 1?

  ```lm2
  ScaleOrders:
      return: double
      run:
          double: ratio := 10000.0
          return: math\cephes\log10(ratio)
  ```

  Масштабы различаются на четыре порядка.

  **Реализация C:** [log10.c:157 (log10)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog10.c&lang=ru#line-157)

  Источник: [lmx_cephes.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_edf5bff2e4c2e8d0).

  **По теме:** [DevDocs: log10 (связанная операция C)](https://devdocs.io/c/numeric/math/log10) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\log1p`](../../docs/core_catalog/bindings/math.lm2#L423)

  **Форма вызова [`lmx_cephes_log1p`](../../docs/core_catalog/bindings/math.lm2#L423):**

  ```lm2
  math\cephes\log1p(input_x)
  ```

  **Реализация C:** [unity.c:56 (log1p)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Funity.c&lang=ru#line-56)

  Источник: [lmx_cephes.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ac06760dd65e0edb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-small-relative-change"></a>
  **Малое относительное изменение без потери точности**

  Относительное изменение величины равно 10⁻¹². Переведём его в логарифмическую шкалу с помощью log1p, а затем восстановим исходное изменение через expm1. Эти функции вычисляют log(1+x) и exp(x)−1 непосредственно, без вычитания почти одинаковых чисел.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesSmallRelativeChange:
      return: int
      run:
          double: relativeChange := 1e-12
          double: logarithmicChange := math\log1p(relativeChange)
          double: recovered := math\expm1(logarithmicChange)
          Standard\assert(logarithmicChange > 0.0)
          Standard\assert(math\fabs(recovered - relativeChange) < 1e-27)
          Standard\puts("relative change recovered = 1e-12")
          return: 0
  ```

  Обратное преобразование сохраняет относительное изменение с погрешностью меньше 10⁻²⁷. Такой приём полезен для накопления очень малых изменений.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-small-relative-change.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-small-relative-change.lm3&lang=ru&ref=main#line-1)

- [`math\log2`](../../docs/core_catalog/bindings/math.lm2#L428)

  **Форма вызова [`lmx_cephes_log2`](../../docs/core_catalog/bindings/math.lm2#L428):**

  ```lm2
  math\cephes\log2(input_x)
  ```

  <a id="worked-capi_8e816e1b7f7cfe00"></a>
  **Пример на LMX · `lmx_cephes_log2`**

  Для выбора одного из 32 вариантов нужен двоичный код.

  ```lm2
  ChoiceBits:
      return: double
      run:
          double: choices := 32.0
          return: math\cephes\log2(choices)
  ```

  Достаточно пяти бит, поскольку 2⁵ = 32.

  **Реализация C:** [log2.c:218 (log2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Flog2.c&lang=ru#line-218)

  Источник: [lmx_cephes.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8e816e1b7f7cfe00).

  **По теме:** [DevDocs: log2 (связанная операция C)](https://devdocs.io/c/numeric/math/log2) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\onef2`](../../docs/core_catalog/bindings/math.lm2#L588)

  **Форма вызова [`lmx_cephes_onef2`](../../docs/core_catalog/bindings/math.lm2#L588):**

  ```lm2
  math\cephes\onef2(input_a input_b input_c input_x input_err)
  ```

  **Реализация C:** [struve.c:60 (onef2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=ru#line-60)

  Источник: [lmx_cephes.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-572) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3887f01ee3306290).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\pow`](../../docs/core_catalog/bindings/math.lm2#L528)

  **Форма вызова [`lmx_cephes_pow`](../../docs/core_catalog/bindings/math.lm2#L528):**

  ```lm2
  math\cephes\pow(input_x input_y)
  ```

  **Реализация C:** [pow.c:366 (pow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fpow.c&lang=ru#line-366)

  Источник: [lmx_cephes.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-515) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e6847b79377ea5d9).

  **По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\powi`](../../docs/core_catalog/bindings/math.lm2#L633)

  **Форма вызова [`lmx_cephes_powi`](../../docs/core_catalog/bindings/math.lm2#L633):**

  ```lm2
  math\cephes\powi(input_x input_nn)
  ```

  <a id="worked-capi_3e15da4c096424a9"></a>
  **Пример на LMX · `lmx_cephes_powi`**

  По каждому из трёх измерений сетки расположено восемь ячеек.

  ```lm2
  GridCells:
      return: double
      run:
          double: side := 8.0
          int: dimensions := 3
          return: math\cephes\powi(side dimensions)
  ```

  Всего в сетке 512 ячеек.

  **Реализация C:** [powi.c:57 (powi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fpowi.c&lang=ru#line-57)

  Источник: [lmx_cephes.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-626) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3e15da4c096424a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\psi`](../../docs/core_catalog/bindings/math.lm2#L433)

  **Форма вызова [`lmx_cephes_psi`](../../docs/core_catalog/bindings/math.lm2#L433):**

  ```lm2
  math\cephes\psi(input_x)
  ```

  **Реализация C:** [psi.c:122 (psi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fpsi.c&lang=ru#line-122)

  Источник: [lmx_cephes.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_9c1524978f2145f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cephes\sqrt`](../../docs/core_catalog/bindings/math.lm2#L458)

  **Форма вызова [`lmx_cephes_sqrt`](../../docs/core_catalog/bindings/math.lm2#L458):**

  ```lm2
  math\cephes\sqrt(input_x)
  ```

  <a id="worked-capi_ea061486af6a4996"></a>
  **Пример на LMX · `lmx_cephes_sqrt`**

  Площадь квадратного участка равна 144 м².

  ```lm2
  SquareSide:
      return: double
      run:
          double: area := 144.0
          return: math\cephes\sqrt(area)
  ```

  Сторона участка равна 12 м.

  **Реализация C:** [sqrt.c:57 (sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fsqrt.c&lang=ru#line-57)

  Источник: [lmx_cephes.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ea061486af6a4996).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\threef0`](../../docs/core_catalog/bindings/math.lm2#L600)

  **Форма вызова [`lmx_cephes_threef0`](../../docs/core_catalog/bindings/math.lm2#L600):**

  ```lm2
  math\cephes\threef0(input_a input_b input_c input_x input_err)
  ```

  **Реализация C:** [struve.c:129 (threef0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=ru#line-129)

  Источник: [lmx_cephes.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-572) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b682b2a0c3c3a97c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\y0`](../../docs/core_catalog/bindings/math.lm2#L478)

  **Форма вызова [`lmx_cephes_y0`](../../docs/core_catalog/bindings/math.lm2#L478):**

  ```lm2
  math\cephes\y0(input_x)
  ```

  **Реализация C:** [j0.c:518 (y0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj0.c&lang=ru#line-518)

  Источник: [lmx_cephes.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_85e7ada6e657044e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\y1`](../../docs/core_catalog/bindings/math.lm2#L483)

  **Форма вызова [`lmx_cephes_y1`](../../docs/core_catalog/bindings/math.lm2#L483):**

  ```lm2
  math\cephes\y1(input_x)
  ```

  **Реализация C:** [j1.c:490 (y1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fj1.c&lang=ru#line-490)

  Источник: [lmx_cephes.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-248) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_978dd0d6fe5fa5f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\yn`](../../docs/core_catalog/bindings/math.lm2#L822)

  **Форма вызова [`lmx_cephes_yn`](../../docs/core_catalog/bindings/math.lm2#L822):**

  ```lm2
  math\cephes\yn(input_n input_x)
  ```

  **Реализация C:** [yn.c:65 (yn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fyn.c&lang=ru#line-65)

  Источник: [lmx_cephes.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-809) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a8eb03180ce9191b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\yv`](../../docs/core_catalog/bindings/math.lm2#L244)

  **Форма вызова [`lmx_cephes_yv`](../../docs/core_catalog/bindings/math.lm2#L244):**

  ```lm2
  math\cephes\yv(input_v input_x)
  ```

  **Реализация C:** [struve.c:280 (yv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fbessel%2Fstruve.c&lang=ru#line-280)

  Источник: [lmx_cephes.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-225) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8c7bbe4f67ddc74f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

<a id="example-capi_7cd9ed001749fd0e"></a>
### Пример на LMX · `SDL_sqrt`

Площадь квадрата равна 81. Найдём сторону через квадратный корень, затем вычислим периметр.

```lm2
SquarePerimeter:
    return: double
    run:
        double: area := 81.0
        double: side := math\sdl\sqrt(area)
        return: side * 4.0
```

Длина стороны равна 9. Умножение на четыре даёт периметр 36.

[`SDL_sqrt`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7cd9ed001749fd0e) · [Исходные данные](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2#L59)

**Практические примеры**

- [Найти область пересечения прямоугольников](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#scenario-more_systems_sdl_rect_intersection)

<a id="example-capi_24f08cafb8396540"></a>
### Пример на LMX · `lmx_cephes_erf`

Оценим долю значений стандартного нормального распределения слева от центра. В центре аргумент функции ошибок равен нулю.

```lm2
NormalMidpoint:
    return: double
    run:
        double: offset := 0.0
        double: errorFunction := math\cephes\erf(offset)
        return: (errorFunction + 1.0) / 2.0
```

Функция ошибок возвращает 0. После пересчёта получается 0,5, то есть половина вероятности лежит слева от центра.

[`lmx_cephes_erf`](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_24f08cafb8396540) · [Исходные данные](../../docs/core_catalog/bindings/base_cephes.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/base_cephes.help.lm2#L54)

**Практические примеры**

- [Первый узел радиального профиля](../../docs/core_catalog/bindings/help/base_cephes.ru.md#scenario-cephes-bessel-radial-node)
- [Вероятность принять партию](../../docs/core_catalog/bindings/help/base_cephes.ru.md#scenario-cephes-binomial-inspection)
- [Полином калибровки датчика](../../docs/core_catalog/bindings/help/base_cephes.ru.md#scenario-cephes-calibration-polynomial)
- [Число перестановок через гамма-функцию](../../docs/core_catalog/bindings/help/base_cephes.ru.md#scenario-cephes-gamma-factorial)
- [Порог для верхних пяти процентов](../../docs/core_catalog/bindings/help/base_cephes.ru.md#scenario-cephes-normal-quantile)
- [Доля измерений в допуске](../../docs/core_catalog/bindings/help/base_cephes.ru.md#scenario-cephes-normal-tolerance)
- [Вероятность превысить пропускную способность](../../docs/core_catalog/bindings/help/base_cephes.ru.md#scenario-cephes-poisson-capacity)
- [Малое относительное изменение без потери точности](../../docs/core_catalog/bindings/help/base_cephes.ru.md#scenario-cephes-small-relative-change)

<a id="purpose-complex"></a>
## Комплексная арифметика

Комплексные операции обрабатывают действительную и мнимую части вместе. Модуль возвращает вещественную величину; арифметические операции сохраняют комплексный результат.

| Аргументы | Назначение и использование |
| --- | --- |
| `z`, `a`, `b` | Комплексные числа с действительной и мнимой частями. В `cmov(a, b)` копирование идёт из `a` в `b`; `cneg(a)` меняет `a` на месте. |
| `w`, `c` | Место для комплексного результата. Для `csub`/`cdiv` порядок в Cephes — `b−a` и `b/a`. |

- [`math\cabs`](../../docs/core_catalog/bindings/math.lm2#L1006)

  **Форма вызова [`lmx_cephes_cabs`](../../docs/core_catalog/bindings/math.lm2#L1006):**

  ```lm2
  math\cephes\cabs(input_z)
  ```

  <a id="worked-capi_c97bb84f7b8a882e"></a>
  **Пример на LMX · `lmx_cephes_cabs`**

  Измерим отклонение результата `cabs` от опорного значения `reference`.

  ```lm2
  double: observed := math\cephes\cabs(z)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [cmplx.c:276 (cabs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-276)

  Источник: [lmx_cephes.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:1001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1001) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c97bb84f7b8a882e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cacos`](../../docs/core_catalog/bindings/math.lm2#L1016)

  **Форма вызова [`lmx_cephes_cacos`](../../docs/core_catalog/bindings/math.lm2#L1016):**

  ```lm2
  math\cephes\cacos(input_z input_w)
  ```

  **Реализация C:** [clog.c:642 (cacos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-642)

  Источник: [lmx_cephes.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4b1dc55e36f737b4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cacosh`](../../docs/core_catalog/bindings/math.lm2#L1022)

  **Форма вызова [`lmx_cephes_cacosh`](../../docs/core_catalog/bindings/math.lm2#L1022):**

  ```lm2
  math\cephes\cacosh(input_z input_w)
  ```

  **Реализация C:** [clog.c:887 (cacosh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-887)

  Источник: [lmx_cephes.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_039f19eaace562ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cadd`](../../docs/core_catalog/bindings/math.lm2#L964)

  **Форма вызова [`lmx_cephes_cadd`](../../docs/core_catalog/bindings/math.lm2#L964):**

  ```lm2
  math\cephes\cadd(input_a input_b input_c)
  ```

  **Реализация C:** [cmplx.c:109 (cadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-109)

  Источник: [lmx_cephes.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-28) · [Адаптер LMX: math.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_1891ff982e551417).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\casin`](../../docs/core_catalog/bindings/math.lm2#L1028)

  **Форма вызова [`lmx_cephes_casin`](../../docs/core_catalog/bindings/math.lm2#L1028):**

  ```lm2
  math\cephes\casin(input_z input_w)
  ```

  **Реализация C:** [clog.c:524 (casin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-524)

  Источник: [lmx_cephes.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a4023a9b571e4acf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\casinh`](../../docs/core_catalog/bindings/math.lm2#L1034)

  **Форма вызова [`lmx_cephes_casinh`](../../docs/core_catalog/bindings/math.lm2#L1034):**

  ```lm2
  math\cephes\casinh(input_z input_w)
  ```

  **Реализация C:** [clog.c:805 (casinh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-805)

  Источник: [lmx_cephes.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8db993ade65f90c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\catan`](../../docs/core_catalog/bindings/math.lm2#L1040)

  **Форма вызова [`lmx_cephes_catan`](../../docs/core_catalog/bindings/math.lm2#L1040):**

  ```lm2
  math\cephes\catan(input_z input_w)
  ```

  **Реализация C:** [clog.c:697 (catan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-697)

  Источник: [lmx_cephes.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-31) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_780145de0f7f77a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\catanh`](../../docs/core_catalog/bindings/math.lm2#L1046)

  **Форма вызова [`lmx_cephes_catanh`](../../docs/core_catalog/bindings/math.lm2#L1046):**

  ```lm2
  math\cephes\catanh(input_z input_w)
  ```

  **Реализация C:** [clog.c:971 (catanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-971)

  Источник: [lmx_cephes.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-32) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_9d6ff6c332ef7299).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ccos`](../../docs/core_catalog/bindings/math.lm2#L1052)

  **Форма вызова [`lmx_cephes_ccos`](../../docs/core_catalog/bindings/math.lm2#L1052):**

  ```lm2
  math\cephes\ccos(input_z input_w)
  ```

  **Реализация C:** [clog.c:255 (ccos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-255)

  Источник: [lmx_cephes.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_9f23fa66d705619d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ccosh`](../../docs/core_catalog/bindings/math.lm2#L1058)

  **Форма вызова [`lmx_cephes_ccosh`](../../docs/core_catalog/bindings/math.lm2#L1058):**

  ```lm2
  math\cephes\ccosh(input_z input_w)
  ```

  **Реализация C:** [clog.c:847 (ccosh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-847)

  Источник: [lmx_cephes.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_f4edcf6aa4e1abbb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ccot`](../../docs/core_catalog/bindings/math.lm2#L1064)

  **Форма вызова [`lmx_cephes_ccot`](../../docs/core_catalog/bindings/math.lm2#L1064):**

  ```lm2
  math\cephes\ccot(input_z input_w)
  ```

  **Реализация C:** [clog.c:365 (ccot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-365)

  Источник: [lmx_cephes.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-36) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_21d837b2e725e75e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cdiv`](../../docs/core_catalog/bindings/math.lm2#L971)

  **Форма вызова [`lmx_cephes_cdiv`](../../docs/core_catalog/bindings/math.lm2#L971):**

  ```lm2
  math\cephes\cdiv(input_a input_b input_c)
  ```

  **Реализация C:** [cmplx.c:147 (cdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-147)

  Источник: [lmx_cephes.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_849cbfc54ee1a1ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cexp`](../../docs/core_catalog/bindings/math.lm2#L1070)

  **Форма вызова [`lmx_cephes_cexp`](../../docs/core_catalog/bindings/math.lm2#L1070):**

  ```lm2
  math\cephes\cexp(input_z input_w)
  ```

  **Реализация C:** [clog.c:142 (cexp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-142)

  Источник: [lmx_cephes.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_64ce623adcbb719c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\clog`](../../docs/core_catalog/bindings/math.lm2#L1076)

  **Форма вызова [`lmx_cephes_clog`](../../docs/core_catalog/bindings/math.lm2#L1076):**

  ```lm2
  math\cephes\clog(input_z input_w)
  ```

  **Реализация C:** [clog.c:86 (clog)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-86)

  Источник: [lmx_cephes.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_1bd2a7b9cb6cd14d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cmov`](../../docs/core_catalog/bindings/math.lm2#L933)

  **Форма вызова [`lmx_cephes_cmov`](../../docs/core_catalog/bindings/math.lm2#L933):**

  ```lm2
  math\cephes\cmov(input_a input_b)
  ```

  **Реализация C:** [cmplx.c:177 (cmov)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-177)

  Источник: [lmx_cephes.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-927) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b0d7f99d1ecf9620).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cmul`](../../docs/core_catalog/bindings/math.lm2#L978)

  **Форма вызова [`lmx_cephes_cmul`](../../docs/core_catalog/bindings/math.lm2#L978):**

  ```lm2
  math\cephes\cmul(input_a input_b input_c)
  ```

  **Реализация C:** [cmplx.c:132 (cmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-132)

  Источник: [lmx_cephes.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4a7215282768c204).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cneg`](../../docs/core_catalog/bindings/math.lm2#L952)

  **Форма вызова [`lmx_cephes_cneg`](../../docs/core_catalog/bindings/math.lm2#L952):**

  ```lm2
  math\cephes\cneg(input_a)
  ```

  **Реализация C:** [cmplx.c:192 (cneg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-192)

  Источник: [lmx_cephes.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-948) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_38193f032414c977).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\cpow`](../../docs/core_catalog/bindings/math.lm2#L997)

  **Форма вызова [`lmx_cephes_cpow`](../../docs/core_catalog/bindings/math.lm2#L997):**

  ```lm2
  math\cephes\cpow(input_a input_z input_w)
  ```

  **Реализация C:** [clog.c:1018 (cpow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-1018)

  Источник: [lmx_cephes.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-989) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2cdb10261f5d1854).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\csin`](../../docs/core_catalog/bindings/math.lm2#L1082)

  **Форма вызова [`lmx_cephes_csin`](../../docs/core_catalog/bindings/math.lm2#L1082):**

  ```lm2
  math\cephes\csin(input_z input_w)
  ```

  **Реализация C:** [clog.c:187 (csin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-187)

  Источник: [lmx_cephes.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_27e9f2e9c2935760).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\csinh`](../../docs/core_catalog/bindings/math.lm2#L1088)

  **Форма вызова [`lmx_cephes_csinh`](../../docs/core_catalog/bindings/math.lm2#L1088):**

  ```lm2
  math\cephes\csinh(input_z input_w)
  ```

  **Реализация C:** [clog.c:765 (csinh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-765)

  Источник: [lmx_cephes.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_87b33880182eb270).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\csqrt`](../../docs/core_catalog/bindings/math.lm2#L1094)

  **Форма вызова [`lmx_cephes_csqrt`](../../docs/core_catalog/bindings/math.lm2#L1094):**

  ```lm2
  math\cephes\csqrt(input_z input_w)
  ```

  **Реализация C:** [cmplx.c:390 (csqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-390)

  Источник: [lmx_cephes.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fa5883bd46bf232c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\csub`](../../docs/core_catalog/bindings/math.lm2#L985)

  **Форма вызова [`lmx_cephes_csub`](../../docs/core_catalog/bindings/math.lm2#L985):**

  ```lm2
  math\cephes\csub(input_a input_b input_c)
  ```

  **Реализация C:** [cmplx.c:121 (csub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fcmplx.c&lang=ru#line-121)

  Источник: [lmx_cephes.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-956) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_476aee6ffab92ca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ctan`](../../docs/core_catalog/bindings/math.lm2#L1100)

  **Форма вызова [`lmx_cephes_ctan`](../../docs/core_catalog/bindings/math.lm2#L1100):**

  ```lm2
  math\cephes\ctan(input_z input_w)
  ```

  **Реализация C:** [clog.c:304 (ctan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-304)

  Источник: [lmx_cephes.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a0e696bf7526bb41).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ctanh`](../../docs/core_catalog/bindings/math.lm2#L1106)

  **Форма вызова [`lmx_cephes_ctanh`](../../docs/core_catalog/bindings/math.lm2#L1106):**

  ```lm2
  math\cephes\ctanh(input_z input_w)
  ```

  **Реализация C:** [clog.c:929 (ctanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fclog.c&lang=ru#line-929)

  Источник: [lmx_cephes.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-60) · [Адаптер LMX: math.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1010) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_d851703cf6a9eb23).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Гиперболические функции](https://ru.wikipedia.org/wiki/%D0%93%D0%B8%D0%BF%D0%B5%D1%80%D0%B1%D0%BE%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-polynomials"></a>
## Вычисление полиномов

Передайте коэффициенты в порядке, который принимает выбранный вычислитель. Вычисление значения полинома и поиск его корней — отдельные задачи.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Точка вычисления полинома или ряда. |
| `coef`, `N` | Коэффициенты Horner по убыванию степени и степень N: `polevl` читает N+1 коэффициент; `p1evl` подразумевает старший коэффициент 1. |
| `array`, `n` | Коэффициенты ряда Chebyshev и их число. |

- [`math\chbevl`](../../docs/core_catalog/bindings/math.lm2#L670)

  **Форма вызова [`lmx_cephes_chbevl`](../../docs/core_catalog/bindings/math.lm2#L670):**

  ```lm2
  math\cephes\chbevl(input_x input_array input_n)
  ```

  **Реализация C:** [chbevl.c:60 (chbevl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcmath%2Fchbevl.c&lang=ru#line-60)

  Источник: [lmx_cephes.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-661) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_66074631b0733a60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\p1evl`](../../docs/core_catalog/bindings/math.lm2#L683)

  **Форма вызова [`lmx_cephes_p1evl`](../../docs/core_catalog/bindings/math.lm2#L683):**

  ```lm2
  math\cephes\p1evl(input_x input_coef input_N)
  ```

  <a id="worked-capi_a055bd6490b30c33"></a>
  **Пример на LMX · `lmx_cephes_p1evl`**

  Вычислим x² + 2x + 3 при x = 4. По адресу coefficients лежат числа 2 и 3. Старший коэффициент 1 подразумевается.

  ```lm2
  double: x := 4.0
  int: degree := 2
  double: value := math\cephes\p1evl(x coefficients degree)
  ```

  Получим 16 + 8 + 3 = 27.

  **Реализация C:** [polevl.c:79 (p1evl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpolevl.c&lang=ru#line-79)

  Источник: [lmx_cephes.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-674) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a055bd6490b30c33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\polevl`](../../docs/core_catalog/bindings/math.lm2#L690)

  **Форма вызова [`lmx_cephes_polevl`](../../docs/core_catalog/bindings/math.lm2#L690):**

  ```lm2
  math\cephes\polevl(input_x input_coef input_N)
  ```

  **Реализация C:** [polevl.c:53 (polevl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpolevl.c&lang=ru#line-53)

  Источник: [lmx_cephes.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-674) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_36c7d9582c3b9667).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-calibration-polynomial"></a>
  **Полином калибровки датчика**

  Сырой отсчёт датчика равен 3. Калибровочная формула 2x² − 3x + 5 переводит его в измеренную величину. Передадим коэффициенты Cephes в порядке от старшей степени к свободному члену и отдельно укажем степень 2.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CalibrationPolynomial:
      return: int
      run:
          [3]double: coefficients := [2.0, -3.0, 5.0]
          double: measurement := math\polevl(3.0 @coefficients[0] 2)
          Standard\assert(measurement = 14.0)
          Standard\puts("calibrated = 14")
          return: 0
  ```

  Вычисленное значение равно 14. Тот же массив коэффициентов можно применять к следующим отсчётам.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-calibration-polynomial.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-calibration-polynomial.lm3&lang=ru&ref=main#line-1)

<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `k`, `n`, `p` | Число событий/испытаний и вероятность для биномиального или отрицательного биномиального распределения. |
| `x`, `y`, `y0` | Точка вычисления функции распределения либо вероятность для обратной функции. |
| `a`, `b`, `ia`, `ib`, `df`, `m` | Параметры формы, степени свободы или среднее соответствующего распределения. |

- [`math\bdtr`](../../docs/core_catalog/bindings/math.lm2#L869)

  **Форма вызова [`lmx_cephes_bdtr`](../../docs/core_catalog/bindings/math.lm2#L869):**

  ```lm2
  math\cephes\bdtr(input_k input_n input_p)
  ```

  **Реализация C:** [bdtr.c:198 (bdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=ru#line-198)

  Источник: [lmx_cephes.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_944098d887a1b712).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-binomial-inspection"></a>
  **Вероятность принять партию**

  В партии проверяют 10 независимых изделий; вероятность дефекта у каждого равна 0,1. Партию принимают, если найдут не более одного дефекта. Биномиальная функция распределения bdtr суммирует вероятности нуля и одного дефекта.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesBinomialInspection:
      return: int
      run:
          double: accepted := math\bdtr(1 10 0.1)
          double: rejected := math\bdtrc(1 10 0.1)
          Standard\assert(math\fabs(accepted - 0.7360989291) < 1e-12)
          Standard\assert(math\fabs(accepted + rejected - 1.0) < 1e-12)
          Standard\puts("accept = 0.7360989291; reject = 0.2639010709")
          return: 0
  ```

  Вероятность приёмки равна 0,7360989291, отказа — 0,2639010709. Их сумма равна единице.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-binomial-inspection.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-binomial-inspection.lm3&lang=ru&ref=main#line-1)

- [`math\bdtrc`](../../docs/core_catalog/bindings/math.lm2#L876)

  **Форма вызова [`lmx_cephes_bdtrc`](../../docs/core_catalog/bindings/math.lm2#L876):**

  ```lm2
  math\cephes\bdtrc(input_k input_n input_p)
  ```

  **Реализация C:** [bdtr.c:160 (bdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=ru#line-160)

  Источник: [lmx_cephes.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_cade60fb8ada0294).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\bdtri`](../../docs/core_catalog/bindings/math.lm2#L910)

  **Форма вызова [`lmx_cephes_bdtri`](../../docs/core_catalog/bindings/math.lm2#L910):**

  ```lm2
  math\cephes\bdtri(input_k input_n input_y)
  ```

  **Реализация C:** [bdtr.c:230 (bdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbdtr.c&lang=ru#line-230)

  Источник: [lmx_cephes.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-901) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b89a6ce7ab3a785c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\btdtr`](../../docs/core_catalog/bindings/math.lm2#L120)

  **Форма вызова [`lmx_cephes_btdtr`](../../docs/core_catalog/bindings/math.lm2#L120):**

  ```lm2
  math\cephes\btdtr(input_a input_b input_x)
  ```

  **Реализация C:** [btdtr.c:59 (btdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fbtdtr.c&lang=ru#line-59)

  Источник: [lmx_cephes.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_97ca91320d4524d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\chdtr`](../../docs/core_catalog/bindings/math.lm2#L171)

  **Форма вызова [`lmx_cephes_chdtr`](../../docs/core_catalog/bindings/math.lm2#L171):**

  ```lm2
  math\cephes\chdtr(input_df input_x)
  ```

  **Реализация C:** [chdtr.c:173 (chdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=ru#line-173)

  Источник: [lmx_cephes.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-164) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4b624741c193ecc4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\chdtrc`](../../docs/core_catalog/bindings/math.lm2#L177)

  **Форма вызова [`lmx_cephes_chdtrc`](../../docs/core_catalog/bindings/math.lm2#L177):**

  ```lm2
  math\cephes\chdtrc(input_df input_x)
  ```

  **Реализация C:** [chdtr.c:159 (chdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=ru#line-159)

  Источник: [lmx_cephes.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-164) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7bd4717bd33137aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\chdtri`](../../docs/core_catalog/bindings/math.lm2#L188)

  **Форма вызова [`lmx_cephes_chdtri`](../../docs/core_catalog/bindings/math.lm2#L188):**

  ```lm2
  math\cephes\chdtri(input_df input_y)
  ```

  **Реализация C:** [chdtr.c:187 (chdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fchdtr.c&lang=ru#line-187)

  Источник: [lmx_cephes.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-181) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_604d86165337f9ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\drand`](../../docs/core_catalog/bindings/math.lm2#L943)

  **Форма вызова [`lmx_cephes_drand`](../../docs/core_catalog/bindings/math.lm2#L943):**

  ```lm2
  math\cephes\drand(input_a)
  ```

  **Реализация C:** [drand.c:106 (drand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fdrand.c&lang=ru#line-106)

  Источник: [lmx_cephes.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-938) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_abc34594e0e81356).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\fdtr`](../../docs/core_catalog/bindings/math.lm2#L836)

  **Форма вызова [`lmx_cephes_fdtr`](../../docs/core_catalog/bindings/math.lm2#L836):**

  ```lm2
  math\cephes\fdtr(input_ia input_ib input_x)
  ```

  **Реализация C:** [fdtr.c:190 (fdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=ru#line-190)

  Источник: [lmx_cephes.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-827) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c453e31f54c0feda).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\fdtrc`](../../docs/core_catalog/bindings/math.lm2#L843)

  **Форма вызова [`lmx_cephes_fdtrc`](../../docs/core_catalog/bindings/math.lm2#L843):**

  ```lm2
  math\cephes\fdtrc(input_ia input_ib input_x)
  ```

  **Реализация C:** [fdtr.c:171 (fdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=ru#line-171)

  Источник: [lmx_cephes.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-827) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_996fbef5919c8956).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\fdtri`](../../docs/core_catalog/bindings/math.lm2#L856)

  **Форма вызова [`lmx_cephes_fdtri`](../../docs/core_catalog/bindings/math.lm2#L856):**

  ```lm2
  math\cephes\fdtri(input_ia input_ib input_y)
  ```

  **Реализация C:** [fdtr.c:209 (fdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Ffdtr.c&lang=ru#line-209)

  Источник: [lmx_cephes.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-847) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_dcae7805832092b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\gdtr`](../../docs/core_catalog/bindings/math.lm2#L127)

  **Форма вызова [`lmx_cephes_gdtr`](../../docs/core_catalog/bindings/math.lm2#L127):**

  ```lm2
  math\cephes\gdtr(input_a input_b input_x)
  ```

  **Реализация C:** [gdtr.c:106 (gdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgdtr.c&lang=ru#line-106)

  Источник: [lmx_cephes.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-76) · [Адаптер LMX: math.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_41ebe945bc9f9968).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\gdtrc`](../../docs/core_catalog/bindings/math.lm2#L134)

  **Форма вызова [`lmx_cephes_gdtrc`](../../docs/core_catalog/bindings/math.lm2#L134):**

  ```lm2
  math\cephes\gdtrc(input_a input_b input_x)
  ```

  **Реализация C:** [gdtr.c:120 (gdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fgdtr.c&lang=ru#line-120)

  Источник: [lmx_cephes.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-111) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_566a23eb87d7595d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\kolmogi`](../../docs/core_catalog/bindings/math.lm2#L221)

  **Форма вызова [`lmx_cephes_kolmogi`](../../docs/core_catalog/bindings/math.lm2#L221):**

  ```lm2
  math\cephes\kolmogi(input_p)
  ```

  **Реализация C:** [kolmogorov.c:160 (kolmogi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=ru#line-160)

  Источник: [lmx_cephes.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-216) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8d0c572c6f8a0a5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\kolmogorov`](../../docs/core_catalog/bindings/math.lm2#L537)

  **Форма вызова [`lmx_cephes_kolmogorov`](../../docs/core_catalog/bindings/math.lm2#L537):**

  ```lm2
  math\cephes\kolmogorov(input_y)
  ```

  **Реализация C:** [kolmogorov.c:93 (kolmogorov)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=ru#line-93)

  Источник: [lmx_cephes.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-104) · [Адаптер LMX: math.lm2:532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-532) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_352d21b2df962a7b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\nbdtr`](../../docs/core_catalog/bindings/math.lm2#L883)

  **Форма вызова [`lmx_cephes_nbdtr`](../../docs/core_catalog/bindings/math.lm2#L883):**

  ```lm2
  math\cephes\nbdtr(input_k input_n input_p)
  ```

  **Реализация C:** [nbdtr.c:147 (nbdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=ru#line-147)

  Источник: [lmx_cephes.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ea507ad91d925964).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\nbdtrc`](../../docs/core_catalog/bindings/math.lm2#L890)

  **Форма вызова [`lmx_cephes_nbdtrc`](../../docs/core_catalog/bindings/math.lm2#L890):**

  ```lm2
  math\cephes\nbdtrc(input_k input_n input_p)
  ```

  **Реализация C:** [nbdtr.c:125 (nbdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=ru#line-125)

  Источник: [lmx_cephes.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7807d590b7e6205e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\nbdtri`](../../docs/core_catalog/bindings/math.lm2#L897)

  **Форма вызова [`lmx_cephes_nbdtri`](../../docs/core_catalog/bindings/math.lm2#L897):**

  ```lm2
  math\cephes\nbdtri(input_k input_n input_p)
  ```

  **Реализация C:** [nbdtr.c:168 (nbdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fnbdtr.c&lang=ru#line-168)

  Источник: [lmx_cephes.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-860) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b073c73baa3ee385).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\ndtr`](../../docs/core_catalog/bindings/math.lm2#L35)

  **Форма вызова [`lmx_cephes_ndtr`](../../docs/core_catalog/bindings/math.lm2#L35):**

  ```lm2
  math\cephes\ndtr(input_a)
  ```

  <a id="worked-capi_b6c2d7ef91645c69"></a>
  **Пример на LMX · `lmx_cephes_ndtr`**

  Какова вероятность, что нормально распределённая величина окажется ниже среднего?

  ```lm2
  BelowAverage:
      return: double
      run:
          double: deviations := 0.0
          return: math\cephes\ndtr(deviations)
  ```

  Из-за симметрии распределения вероятность равна 0,5.

  **Реализация C:** [ndtr.c:404 (ndtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtr.c&lang=ru#line-404)

  Источник: [lmx_cephes.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:25](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b6c2d7ef91645c69).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-normal-tolerance"></a>
  **Доля измерений в допуске**

  Погрешность измерения имеет нормальное распределение со средним 0 и стандартным отклонением 0,5 мм. Найдём долю измерений в пределах ±1 мм: переведём границы в единицы стандартного отклонения и вычтем два значения функции распределения.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesNormalTolerance:
      return: int
      run:
          double: sigma := 0.5
          double: probability := math\ndtr(1.0 / sigma) - math\ndtr(-1.0 / sigma)
          Standard\assert(math\fabs(probability - 0.9544997361036416) < 1e-12)
          Standard\puts("within tolerance = 95.45%")
          return: 0
  ```

  В допуск попадает около 95,45% измерений. Функция ndtr возвращает накопленную вероятность слева от границы, поэтому для интервала нужны два вызова.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-tolerance.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-tolerance.lm3&lang=ru&ref=main#line-1)

- [`math\ndtri`](../../docs/core_catalog/bindings/math.lm2#L546)

  **Форма вызова [`lmx_cephes_ndtri`](../../docs/core_catalog/bindings/math.lm2#L546):**

  ```lm2
  math\cephes\ndtri(input_y0)
  ```

  <a id="worked-capi_f95e398fdfa64a9a"></a>
  **Пример на LMX · `lmx_cephes_ndtri`**

  Найдём медиану стандартного нормального распределения по накопленной вероятности 0,5.

  ```lm2
  MedianPosition:
      return: double
      run:
          double: probability := 0.5
          return: math\cephes\ndtri(probability)
  ```

  Половина значений лежит ниже нуля. Медиана равна 0.

  **Реализация C:** [ndtri.c:372 (ndtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fndtri.c&lang=ru#line-372)

  Источник: [lmx_cephes.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-541) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_f95e398fdfa64a9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-normal-quantile"></a>
  **Порог для верхних пяти процентов**

  Распределение результатов имеет среднее 100 и стандартное отклонение 15. Найдём границу, выше которой лежат 5% результатов. Обратная функция распределения ndtri даёт стандартную координату для вероятности 0,95; затем вернёмся к исходной шкале.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesNormalQuantile:
      return: int
      run:
          double: z := math\ndtri(0.95)
          double: cutoff := 100.0 + 15.0 * z
          Standard\assert(math\fabs(cutoff - 124.67280440427209) < 1e-10)
          Standard\assert(math\fabs(math\ndtr(z) - 0.95) < 1e-12)
          Standard\puts("95th percentile = 124.673")
          return: 0
  ```

  Порог равен приблизительно 124,673. Обратная проверка через ndtr возвращает вероятность 0,95.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-quantile.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-normal-quantile.lm3&lang=ru&ref=main#line-1)

- [`math\pdtr`](../../docs/core_catalog/bindings/math.lm2#L733)

  **Форма вызова [`lmx_cephes_pdtr`](../../docs/core_catalog/bindings/math.lm2#L733):**

  ```lm2
  math\cephes\pdtr(input_k input_m)
  ```

  **Реализация C:** [pdtr.c:154 (pdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=ru#line-154)

  Источник: [lmx_cephes.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-726) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_16fdb4ea79d2f459).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\pdtrc`](../../docs/core_catalog/bindings/math.lm2#L739)

  **Форма вызова [`lmx_cephes_pdtrc`](../../docs/core_catalog/bindings/math.lm2#L739):**

  ```lm2
  math\cephes\pdtrc(input_k input_m)
  ```

  **Реализация C:** [pdtr.c:137 (pdtrc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=ru#line-137)

  Источник: [lmx_cephes.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-726) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_091c70c14424b659).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

  <a id="scenario-cephes-poisson-capacity"></a>
  **Вероятность превысить пропускную способность**

  За минуту поступает в среднем два независимых запроса, а обработчик успевает выполнить четыре. Для числа запросов используем распределение Пуассона. pdtrc(4, 2) сразу вычисляет вероятность получить больше четырёх запросов.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CephesPoissonCapacity:
      return: int
      run:
          double: overload := math\pdtrc(4 2.0)
          double: withinCapacity := math\pdtr(4 2.0)
          Standard\assert(math\fabs(overload - 0.05265301734371116) < 1e-12)
          Standard\assert(math\fabs(overload + withinCapacity - 1.0) < 1e-12)
          Standard\puts("overload probability = 0.0526530173")
          return: 0
  ```

  Вероятность перегрузки составляет около 5,2653%. Дополняющая вероятность для четырёх или меньшего числа запросов доводит сумму до единицы.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-poisson-capacity.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcephes-poisson-capacity.lm3&lang=ru&ref=main#line-1)

- [`math\pdtri`](../../docs/core_catalog/bindings/math.lm2#L772)

  **Форма вызова [`lmx_cephes_pdtri`](../../docs/core_catalog/bindings/math.lm2#L772):**

  ```lm2
  math\cephes\pdtri(input_k input_y)
  ```

  **Реализация C:** [pdtr.c:170 (pdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fpdtr.c&lang=ru#line-170)

  Источник: [lmx_cephes.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-765) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a5ad1332305dd793).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\smirnov`](../../docs/core_catalog/bindings/math.lm2#L783)

  **Форма вызова [`lmx_cephes_smirnov`](../../docs/core_catalog/bindings/math.lm2#L783):**

  ```lm2
  math\cephes\smirnov(input_n input_e)
  ```

  **Реализация C:** [kolmogorov.c:41 (smirnov)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=ru#line-41)

  Источник: [lmx_cephes.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-133) · [Адаптер LMX: math.lm2:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-776) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a81ee6f87fe5c0a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\smirnovi`](../../docs/core_catalog/bindings/math.lm2#L805)

  **Форма вызова [`lmx_cephes_smirnovi`](../../docs/core_catalog/bindings/math.lm2#L805):**

  ```lm2
  math\cephes\smirnovi(input_n input_p)
  ```

  **Реализация C:** [kolmogorov.c:118 (smirnovi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fkolmogorov.c&lang=ru#line-118)

  Источник: [lmx_cephes.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-798) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_63f7fc0bed4fb38b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\stdtr`](../../docs/core_catalog/bindings/math.lm2#L761)

  **Форма вызова [`lmx_cephes_stdtr`](../../docs/core_catalog/bindings/math.lm2#L761):**

  ```lm2
  math\cephes\stdtr(input_k input_t)
  ```

  **Реализация C:** [stdtr.c:100 (stdtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fstdtr.c&lang=ru#line-100)

  Источник: [lmx_cephes.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-754) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_bf6f05ddc57f5e64).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

- [`math\stdtri`](../../docs/core_catalog/bindings/math.lm2#L750)

  **Форма вызова [`lmx_cephes_stdtri`](../../docs/core_catalog/bindings/math.lm2#L750):**

  ```lm2
  math\cephes\stdtri(input_k input_p)
  ```

  **Реализация C:** [stdtr.c:187 (stdtri)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fstdtr.c&lang=ru#line-187)

  Источник: [lmx_cephes.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-743) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e26c6f443f5d18d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

<a id="purpose-noise"></a>
## Процедурный шум

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z` | Координаты точки трёхмерного шума. |
| `x_wrap`, `y_wrap`, `z_wrap` | Период повторения по осям; 0 выбирает стандартный период. |
| `lacunarity`, `gain`, `octaves`, `offset`, `seed` | Изменение частоты и амплитуды между октавами, число октав, смещение ridge и seed. |
| `dx`, `dy`, `dz` | Места для производных шума по координатам. |

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/math.lm2#L39758)

  **Форма вызова [`stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/math.lm2#L39758):**

  ```lm2
  math\stb\stb_perlin_fbm_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
  ```

  **Реализация в заголовке:** [stb_perlin.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-445) · [Адаптер LMX: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39743)

  Источник: [stb_perlin.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39743) · [stb_perlin.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f1c35c9c4e3f33b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_noise3`](../../docs/core_catalog/bindings/math.lm2#L39788)

  **Форма вызова [`stb_perlin_noise3`](../../docs/core_catalog/bindings/math.lm2#L39788):**

  ```lm2
  math\stb\stb_perlin_noise3(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap)
  ```

  **Реализация в заголовке:** [stb_perlin.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-410) · [Адаптер LMX: math.lm2:39773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39773)

  Источник: [stb_perlin.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:39773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39773) · [stb_perlin.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:39773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39773)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_43db81fc6c524cbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/math.lm2#L39838)

  **Форма вызова [`stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/math.lm2#L39838):**

  ```lm2
  math\stb\stb_perlin_noise3_derivatives(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed input_dx input_dy input_dz)
  ```

  **Реализация в заголовке:** [stb_perlin.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:39815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39815)

  Источник: [stb_perlin.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:39815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39815) · [stb_perlin.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:39815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39815)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_31e77bc04acc5963).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/math.lm2#L39810)

  **Форма вызова [`stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/math.lm2#L39810):**

  ```lm2
  math\stb\stb_perlin_noise3_seed(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
  ```

  **Реализация в заголовке:** [stb_perlin.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-415) · [Адаптер LMX: math.lm2:39793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39793)

  Источник: [stb_perlin.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:39793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39793) · [stb_perlin.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:39793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39793)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1ce1760ce1111811).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/math.lm2#L39860)

  **Форма вызова [`stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/math.lm2#L39860):**

  ```lm2
  math\stb\stb_perlin_noise3_wrap_nonpow2(input_x input_y input_z input_x_wrap input_y_wrap input_z_wrap input_seed)
  ```

  **Реализация в заголовке:** [stb_perlin.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:39843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39843)

  Источник: [stb_perlin.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:39843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39843) · [stb_perlin.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:39843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39843)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_83d6ee6775c718ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/math.lm2#L39738)

  **Форма вызова [`stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/math.lm2#L39738):**

  ```lm2
  math\stb\stb_perlin_ridge_noise3(input_x input_y input_z input_lacunarity input_gain input_offset input_octaves)
  ```

  **Реализация в заголовке:** [stb_perlin.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-425) · [Адаптер LMX: math.lm2:39721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39721)

  Источник: [stb_perlin.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:39721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39721) · [stb_perlin.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:39721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39721)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6193233e15f55521).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/math.lm2#L39768)

  **Форма вызова [`stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/math.lm2#L39768):**

  ```lm2
  math\stb\stb_perlin_turbulence_noise3(input_x input_y input_z input_lacunarity input_gain input_octaves)
  ```

  <a id="worked-capi_8740dbae905613df"></a>
  **Пример на LMX · `stb_perlin_turbulence_noise3`**

  Измерим отклонение результата `stb_perlin_turbulence_noise3` от опорного значения `reference`.

  ```lm2
  float: observed := math\stb\stb_perlin_turbulence_noise3(x y z lacunarity gain octaves)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [stb_perlin.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-460) · [Адаптер LMX: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39743)

  Источник: [stb_perlin.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39743) · [stb_perlin.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_perlin.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:39743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8740dbae905613df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Шум Перлина](https://ru.wikipedia.org/wiki/%D0%A8%D1%83%D0%BC_%D0%9F%D0%B5%D1%80%D0%BB%D0%B8%D0%BD%D0%B0) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `name`, `code` — Имя математической функции и код ошибки для обработчика диагностики Cephes.

- [`math\mtherr`](../../docs/core_catalog/bindings/math.lm2#L922)

  **Форма вызова [`lmx_cephes_mtherr`](../../docs/core_catalog/bindings/math.lm2#L922):**

  ```lm2
  math\cephes\mtherr(input_name input_code)
  ```

  <a id="worked-capi_2a187df77e099022"></a>
  **Пример на LMX · `lmx_cephes_mtherr`**

  Сверим ответ `mtherr` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := math\cephes\mtherr(name code)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [mtherr.c:77 (mtherr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcephes%2Fcprob%2Fmtherr.c&lang=ru#line-77)

  Источник: [lmx_cephes.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_cephes.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-915) · [Scientific.cmake:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Scientific.cmake#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2a187df77e099022).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Специальные функции](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D0%B5%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Репозиторий: cephes](https://github.com/jeremybarnes/cephes)

<a id="base-operators"></a>
## Базовые математические операторы

<a id="base-arithmetic"></a>
### Выражения и числовые операции

Бинарный оператор получает один левый и один правый операнд. Каждый из них может быть целой группой или массивом. Для аналогов C действуют те же относительные приоритеты и ассоциативность; дополнительные и пользовательские операции расширяют эту таблицу.

| Запись | Действие |
| --- | --- |
| `a + b`, `a - b` | Сложение и вычитание. |
| `+a`, `-a` | Унарный плюс и смена знака. |
| `a * b`, `a / b` | Умножение и деление по числовому контракту операндов. |
| `a % b` | Остаток от деления. |
| `a ** b` | Степень; цепочка группируется справа: `2 ** 3 ** 2` равно 512. |
| `a = b`, `a != b` | Равенство и неравенство. |
| `a < b`, `a <= b`, `a > b`, `a >= b` | Сравнение порядка. |
| `a & b`, `a \| b`, `a ^ b` | Побитовые AND, OR и XOR. |
| `~a` | Побитовая инверсия. |
| `a << n`, `a >> n` | Сдвиги битов. |
| `!a` | Логическое отрицание. |
| `a && b` | Логическое AND; правая часть нужна при истинной левой. |
| `a \|\| b` | Логическое OR; правая часть нужна при ложной левой. |
| `linear(expression)` | Вычислить операции слева направо на текущем уровне группировки. |

Степень связывается сильнее унарного знака слева и допускает его справа: `-2 ** 2` означает `-(2 ** 2)`, а `2 ** -2` — `2 ** (-2)`. Обычные операции над Array применяются поэлементно.

```lmx
int: normal 2 + 3 * 4
int: sequential linear(2 + 3 * 4)
```

Здесь `normal = 14`, `sequential = 20`. Вложенные группы в обоих случаях сохраняют собственные границы.

[Expression и приоритеты](../LMX_semantics.ru.md#assignment-inside-expression) · [Контракты форм операций](../../docs/spec/OPERATION_FORMS.md)

<a id="base-updates"></a>
### Операции с присваиванием

| Запись | Действие |
| --- | --- |
| `+=`, `-=`, `*=`, `/=`, `%=`, `**=` | Выполнить соответствующую числовую операцию и записать результат в левое место. |
| `<<=`, `>>=`, `&=`, `^=`, `\|=` | Выполнить сдвиг или побитовую операцию с записью в левое место. |
| `++place`, `--place` | Изменить место на единицу и вернуть новое значение. |
| `place++`, `place--` | Изменить место на единицу и вернуть прежнее значение. |

Составное присваивание и инкремент выбирают место один раз.

<a id="base-array-operations"></a>
### Массивные и матричные формы

| Запись | Действие |
| --- | --- |
| `A [+] B`, `A [-] B` | Сложение и вычитание целых матриц. |
| `[-] A` | Смена знака матрицы. |
| `A [*] B` | Векторное, матричное или batch-произведение. |
| `A [\] B` | Решить `A X = B` относительно X. |
| `A [/] B` | Решить `X B = A` относительно X. |
| `A [**] p` | Целая степень квадратной матрицы. |
| `A [=] B`, `A [!=] B` | Сравнить матрицы целиком и вернуть одно логическое значение. |
| `A [*: ()] B` | Внешнее произведение: список связанных осей явно пуст. |
| `A [*: i:j] B` | Связать оси i и j и суммировать по общей координате. |
| `A [op i=j] B` | Сохранить общую координату связанных осей в результате. |
| `A [op i*j] B` | Соединить две независимые координаты в одну ось. |
| `[+: axis:] A`, `[*: axis:] A` | Сумма или произведение вдоль выбранной оси. |
| `[+: :] A` | Сумма по всем осям. |
| `[+: i:j] A`, `[*: i:j] A` | Сумма или произведение по диагонали выбранных осей. |
| `[*: i=j] A` | Выбрать диагональ без reduction. |
| `[*: -> axes] A` | Переставить оси. |
| `A .(d)op B` | Передать операции параметр `depth`. |
| `fuse(expression)` | Выполнить выражение по выбранному поддерживаемому плану объединённого вычисления. |

Здесь `op` обозначает выбранный метод, а `axes` — список номеров осей. Для стандартного Map положительная глубина d проходит d внешних осей; явный 0 задаёт максимальную глубину. Отсутствие модификатора сохраняет поведение операции по умолчанию: `A * B` умножает элементы, `A [*] B` — матрицы.

Индексы осей начинаются с нуля. У `[\]` квадратной невырожденной должна быть A, у `[/]` — B. Методы факторизации, обратной матрицы и матричных функций входят в группу [`math\linear`](math-linear.ru.md).

[Массивные операции](../LMX_semantics.ru.md#array-operations) · [Полные матричные контракты](../../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts) · [Depth](../../docs/spec/OPERATOR_DEPTH.ru.md)

[Все группы операторов](../operators.ru.md)
