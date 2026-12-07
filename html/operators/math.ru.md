# Математические операторы

Математические операторы — библиотеки Cephes, Embedded Artistry libc, SDL 3 и stb.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math`.

Скалярные функции принимают числа; операции над последовательностями сводят несколько значений к результату. Матричные и поэлементные формы языка собраны в последнем разделе; отдельные матричные методы — в линейной алгебре.

[Базовые математические операторы](#base-operators).

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Cephes | [Справка](../../docs/core_catalog/bindings/base_cephes.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L22) | Элементарные и специальные математические функции, вероятностные распределения. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L37200) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L1268) | Строки, память и переносимые операции стандартной библиотеки. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L35011) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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
    @: sqrt @sqrtContext\sqrt

SqrtExampleClient:
    return: double
    run:
        return: mathExample\sqrt(9.0)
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

- [`math\struve`](../../docs/core_catalog/bindings/math.lm2#L233)

  **Форма вызова:**

  ```lm2
  math\cephes\struve(v := input_v; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e6aa6da07e327a33).

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

Сравнение выбирает порядок значений, а классификация определяет свойства числа: знак, конечность или специальное значение. Результат классификации используется как условие дальнейшего вычисления.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Число для проверки конечности, NaN или знака. В `copysign` из `x` берётся модуль. |
| `y` | В `copysign` из `y` берётся знак результата. |

- [`math\copysign`](../../docs/core_catalog/bindings/math.lm2#L35184)

  Скопируйте знак одного значения с плавающей запятой в другое.

  **Результат:** значение с плавающей запятой со знаком y и величиной x.

  **Форма вызова:**

  ```lm2
  math\sdl\copysign(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4807) · [SDL_stdinc.h:4831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4831)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed9461aaa7f3b238).

- [`math\copysignf`](../../docs/core_catalog/bindings/math.lm2#L35366)

  Скопируйте знак одного значения с плавающей запятой в другое.

  **Результат:** значение с плавающей запятой со знаком y и величиной x.

  **Форма вызова:**

  ```lm2
  math\sdl\copysignf(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4833) · [SDL_stdinc.h:4857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1034248652ff335d).

- [`math\isinf`](../../docs/core_catalog/bindings/math.lm2#L35164)

  Возвращает значение, равное бесконечности.

  **Результат:** ненулевое значение, если значение равно бесконечности, и 0 в противном случае.

  **Форма вызова:**

  ```lm2
  math\sdl\isinf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5195) · [SDL_stdinc.h:5207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5207)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afb5d42bf1013bce).

- [`math\isinff`](../../docs/core_catalog/bindings/math.lm2#L35346)

  Возвращает значение, равное бесконечности.

  **Результат:** ненулевое значение, если значение равно бесконечности, и 0 в противном случае.

  **Форма вызова:**

  ```lm2
  math\sdl\isinff(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5209) · [SDL_stdinc.h:5221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac31f8a0580bfdb9).

- [`math\isnan`](../../docs/core_catalog/bindings/math.lm2#L35171)

  Возвращает значение, является ли значение NaN.

  **Результат:** ненулевое значение, если значение равно NaN, и 0 в противном случае.

  **Форма вызова:**

  ```lm2
  math\sdl\isnan(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5223) · [SDL_stdinc.h:5235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5235)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44585ec9065a82ba).

- [`math\isnanf`](../../docs/core_catalog/bindings/math.lm2#L35353)

  Возвращает значение, является ли значение NaN.

  **Результат:** ненулевое значение, если значение равно NaN, и 0 в противном случае.

  **Форма вызова:**

  ```lm2
  math\sdl\isnanf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5237) · [SDL_stdinc.h:5249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5249)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_436f4a655c5e9282).

- [`math\isfinite`](../../docs/core_catalog/bindings/math.lm2#L487)

  **Форма вызова:**

  ```lm2
  math\cephes\isfinite(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_df723c3806466f09).

- [`math\cephes\isnan`](../../docs/core_catalog/bindings/math.lm2#L492)

  **Форма вызова:**

  ```lm2
  math\cephes\isnan(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fb1d2f31c3d08586).

- [`math\signbit`](../../docs/core_catalog/bindings/math.lm2#L497)

  **Форма вызова:**

  ```lm2
  math\cephes\signbit(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_48b8519ef3f82eda).

<a id="purpose-arithmetic"></a>
## Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `value` | Число для абсолютного значения; в `fmod` — делимое, в `modf` — число, разделяемое на целую и дробную части. |
| `y` | Делитель в `fmod`. В `modf` — адрес для целой части; дробная часть возвращается значением. |
| `a`, `b` | Целочисленные делимое `a` и делитель `b`; формы `div` возвращают частное и остаток. |
| `aa`, `bb`, `xx`, `yy0` | `aa` и `bb` — положительные параметры beta-распределения; `xx` — точка [0, 1] для `incbet`, `yy0` — вероятность [0, 1] для обратной `incbi`. |

- [`math\abs`](../../docs/core_catalog/bindings/math.lm2#L35408)

  Вычислите абсолютное значение `x`.

  **Результат:** абсолютное значение х.

  **Форма вызова:**

  ```lm2
  math\sdl\abs(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:2111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2111) · [SDL_stdinc.h:2121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2121)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fb4d4a0b7cbe300).

- [`math\fabs`](../../docs/core_catalog/bindings/math.lm2#L35086)

  Вычислите абсолютное значение `x`.

  **Результат:** абсолютное значение `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\fabs(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4979) · [SDL_stdinc.h:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4998)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6199f465e4bc162).

- [`math\fabsf`](../../docs/core_catalog/bindings/math.lm2#L35268)

  Вычислите абсолютное значение `x`.

  **Результат:** абсолютное значение `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\fabsf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5000) · [SDL_stdinc.h:5019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5019)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db8f72160ab1d118).

- [`math\fmod`](../../docs/core_catalog/bindings/math.lm2#L35192)

  Вернуть остаток с плавающей запятой от `x / y`.

  **Результат:** остаток `x / y`.

  **Форма вызова:**

  ```lm2
  math\sdl\fmod(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5135) · [SDL_stdinc.h:5163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5163)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_611bc1b2246ea11b).

- [`math\fmodf`](../../docs/core_catalog/bindings/math.lm2#L35374)

  Вернуть остаток с плавающей запятой от `x / y`.

  **Результат:** остаток `x / y`.

  **Форма вызова:**

  ```lm2
  math\sdl\fmodf(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5165) · [SDL_stdinc.h:5193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_967f83e3c689939f).

- [`math\modf`](../../docs/core_catalog/bindings/math.lm2#L35436)

  Разделить `x` на целую и дробную части

  **Результат:** дробная часть `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\modf(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5370) · [SDL_stdinc.h:5388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5388)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e8bcaf8eb46d4bb).

- [`math\modff`](../../docs/core_catalog/bindings/math.lm2#L35464)

  Разделить `x` на целую и дробную части

  **Результат:** дробная часть `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\modff(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5390) · [SDL_stdinc.h:5408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5408)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_261d3eec35aceebd).

- [`math\cephes\fabs`](../../docs/core_catalog/bindings/math.lm2#L338)

  **Форма вызова:**

  ```lm2
  math\cephes\fabs(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2603c5b1ed9f2fc2).

- [`math\incbet`](../../docs/core_catalog/bindings/math.lm2#L59)

  **Форма вызова:**

  ```lm2
  math\cephes\incbet(aa := input_aa; bb := input_bb; xx := input_xx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_be93f7badc87f7dd).

- [`math\incbi`](../../docs/core_catalog/bindings/math.lm2#L72)

  **Форма вызова:**

  ```lm2
  math\cephes\incbi(aa := input_aa; bb := input_bb; yy0 := input_yy0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_58112c544d8114ce).

- [`math\lmx_ea_abs`](../../docs/core_catalog/bindings/math.lm2#L1388)

  **Пример LMX:**

  ```lm2
  math\ea_libc\lmx_ea_abs(-17)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 17. Пример не запускался (NOT_RUN).

  Источник: [lmx_ea_libc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_611d815c6d5a9e84).

- [`math\lmx_ea_div`](../../docs/core_catalog/bindings/math.lm2#L1379)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_div(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_7a9c6b5ec7388ce2).

- [`math\lmx_ea_fabs`](../../docs/core_catalog/bindings/math.lm2#L1357)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_fabs(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_81358cc9833f4734).

- [`math\lmx_ea_fabsf`](../../docs/core_catalog/bindings/math.lm2#L1367)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_fabsf(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_deabe52783243778).

- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/bindings/math.lm2#L1287)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_imaxabs(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_d2948e57fe591eb2).

- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/math.lm2#L1278)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_imaxdiv(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_23d06dff8a7bf394).

- [`math\lmx_ea_labs`](../../docs/core_catalog/bindings/math.lm2#L1338)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_labs(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b72175bf5ca4bcf3).

- [`math\lmx_ea_ldiv`](../../docs/core_catalog/bindings/math.lm2#L1329)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_ldiv(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_5988ffbe970a835a).

- [`math\lmx_ea_llabs`](../../docs/core_catalog/bindings/math.lm2#L1308)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_llabs(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_50165eb495cd789e).

- [`math\lmx_ea_lldiv`](../../docs/core_catalog/bindings/math.lm2#L1299)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_lldiv(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_8d958d9728488890).

<a id="example-capi_611d815c6d5a9e84"></a>
### Пример: `math\lmx_ea_abs`

Вычисление абсолютного значения -17.

```lm2
Examples:
    usage:
        int: value -17
        return: int
        run:
            return: math\lmx_ea_abs(value := value)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_bundles_extra_ea_libc\Examples\usage\run()
```

Проверка ожидает нативный результат: `17`.

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

**Аргументы:** `value`, `x` — Целочисленное слово: функция подсчитывает биты либо находит ближайшую степень двойки.

- [`math\HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/math.lm2#L35021)

  Определите, имеет ли unsigned значение 32-bit ровно один установленный bit.

  **Результат:** true, если в `x` установлен ровно один bit, в противном случае — false.

  **Форма вызова:**

  ```lm2
  math\sdl\HasExactlyOneBitSet32(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_bits.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L114) · [SDL_bits.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26e10e247ede6e87).

- [`math\MostSignificantBitIndex32`](../../docs/core_catalog/bindings/math.lm2#L35032)

  Получите index старшего (установленного) bit в битовом номере 32.

  **Результат:** index старшего bit или -1, если значение равно 0.

  **Форма вызова:**

  ```lm2
  math\sdl\MostSignificantBitIndex32(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_bits.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L48) · [SDL_bits.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df7ad6531c06b3bc).

- [`math\lmx_ea_fls`](../../docs/core_catalog/bindings/math.lm2#L1393)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_fls(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_f11f474f4e7dff2e).

- [`math\lmx_ea_flsl`](../../docs/core_catalog/bindings/math.lm2#L1347)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_flsl(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_2d108501493de904).

- [`math\lmx_ea_flsll`](../../docs/core_catalog/bindings/math.lm2#L1317)

  **Форма вызова:**

  ```lm2
  math\ea_libc\lmx_ea_flsll(value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_ea_libc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_e92da7a5a91c5453).

<a id="purpose-rounding"></a>
## Округление и точность

`floor`, `ceil`, округление к ближайшему и усечение выбирают разные целые значения. Для отрицательного аргумента направление округления особенно существенно.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Округляемое число. |
| `n`, `pw2` | Целый показатель степени двойки в `ldexp`: результат равен `x × 2^n`. |

- [`math\ceil`](../../docs/core_catalog/bindings/math.lm2#L35065)

  Вычислите потолок `x`.

  **Результат:** потолок `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\ceil(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4751) · [SDL_stdinc.h:4777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4777)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_917272fa6c63ad0c).

- [`math\ceilf`](../../docs/core_catalog/bindings/math.lm2#L35247)

  Вычислите потолок `x`.

  **Результат:** потолок `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\ceilf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4779) · [SDL_stdinc.h:4805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_faf8650655693c2e).

- [`math\floor`](../../docs/core_catalog/bindings/math.lm2#L35093)

  Вычислите пол `x`.

  **Результат:** пол `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\floor(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5021) · [SDL_stdinc.h:5047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5047)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9f89a07fda81d6d).

- [`math\floorf`](../../docs/core_catalog/bindings/math.lm2#L35275)

  Вычислите пол `x`.

  **Результат:** пол `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\floorf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5049) · [SDL_stdinc.h:5075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5075)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b112b4894c72a85).

- [`math\lround`](../../docs/core_catalog/bindings/math.lm2#L35153)

  Округлите `x` до ближайшего integer, которое можно представить в виде длинного числа.

  **Результат:** ближайшее integer к `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\lround(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5532) · [SDL_stdinc.h:5559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5559)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29c63771af579090).

- [`math\lroundf`](../../docs/core_catalog/bindings/math.lm2#L35335)

  Округлите `x` до ближайшего integer, которое можно представить в виде длинного числа.

  **Результат:** ближайшее integer к `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\lroundf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5561) · [SDL_stdinc.h:5588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6dbbb5349e84ecf1).

- [`math\round`](../../docs/core_catalog/bindings/math.lm2#L35114)

  Округлите `x` до ближайшего integer.

  **Результат:** ближайшее integer к `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\round(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5474) · [SDL_stdinc.h:5501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5501)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0647afa0df71da8).

- [`math\roundf`](../../docs/core_catalog/bindings/math.lm2#L35296)

  Округлите `x` до ближайшего integer.

  **Результат:** ближайшее integer к `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\roundf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5503) · [SDL_stdinc.h:5530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5530)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8fcd70bc14a5757).

- [`math\scalbn`](../../docs/core_catalog/bindings/math.lm2#L35422)

  Масштабируйте `x` на целую степень двойки.

  **Результат:** `x * 2^n`.

  **Форма вызова:**

  ```lm2
  math\sdl\scalbn(x := input_x; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5590) · [SDL_stdinc.h:5613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5613)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_93f288959ec9b25e).

- [`math\scalbnf`](../../docs/core_catalog/bindings/math.lm2#L35450)

  Масштабируйте `x` на целую степень двойки.

  **Результат:** `x * 2^n`.

  **Форма вызова:**

  ```lm2
  math\sdl\scalbnf(x := input_x; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5615) · [SDL_stdinc.h:5638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5638)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d49cf4bb74b9998).

- [`math\trunc`](../../docs/core_catalog/bindings/math.lm2#L35142)

  Усеките `x` до integer.

  **Результат:** `x` усекается до integer.

  **Форма вызова:**

  ```lm2
  math\sdl\trunc(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5077) · [SDL_stdinc.h:5104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5104)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eddaa15f2df2010e).

- [`math\truncf`](../../docs/core_catalog/bindings/math.lm2#L35324)

  Усеките `x` до integer.

  **Результат:** `x` усекается до integer.

  **Форма вызова:**

  ```lm2
  math\sdl\truncf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5106) · [SDL_stdinc.h:5133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3da1f4c6885b59d).

- [`math\cephes\ceil`](../../docs/core_catalog/bindings/math.lm2#L278)

  **Форма вызова:**

  ```lm2
  math\cephes\ceil(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_33f193c05b17ea37).

- [`math\cephes\floor`](../../docs/core_catalog/bindings/math.lm2#L343)

  **Форма вызова:**

  ```lm2
  math\cephes\floor(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4865d2fab3cdfd57).

- [`math\frexp`](../../docs/core_catalog/bindings/math.lm2#L695)

  **Форма вызова:**

  ```lm2
  math\cephes\frexp(x := input_x; pw2 := input_pw2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_0fe0ddce9b8a55e6).

- [`math\ldexp`](../../docs/core_catalog/bindings/math.lm2#L620)

  **Форма вызова:**

  ```lm2
  math\cephes\ldexp(x := input_x; pw2 := input_pw2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_5a478906bb005183).

- [`math\cephes\round`](../../docs/core_catalog/bindings/math.lm2#L433)

  **Форма вызова:**

  ```lm2
  math\cephes\round(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3290dcc3350c1ec6).

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `xx` | Аргумент функции. `sin`/`cos`/`tan`/`cot` принимают радианы, формы `*dg` — градусы; обратные тригонометрические функции возвращают радианы. |
| `y` | В `atan2(y, x)` — координата y; в `hypot(x, y)` — длина второго катета. |
| `d`, `m`, `s` | Градусы, угловые минуты и секунды для перевода в радианы методом `radian`. |

- [`math\acos`](../../docs/core_catalog/bindings/math.lm2#L35044)

  Вычислите арккосинус `x`.

  **Результат:** арккосинус `x` в радианах.

  **Форма вызова:**

  ```lm2
  math\sdl\acos(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4495) · [SDL_stdinc.h:4523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4523)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee6b6391b1d342b7).

- [`math\acosf`](../../docs/core_catalog/bindings/math.lm2#L35226)

  Вычислите арккосинус `x`.

  **Результат:** арккосинус `x` в радианах.

  **Форма вызова:**

  ```lm2
  math\sdl\acosf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4525) · [SDL_stdinc.h:4553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4553)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17363e900b48ad1f).

- [`math\asin`](../../docs/core_catalog/bindings/math.lm2#L35051)

  Вычислите арксинус `x`.

  **Результат:** арксинус `x`, в радианах.

  **Форма вызова:**

  ```lm2
  math\sdl\asin(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4555) · [SDL_stdinc.h:4583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff02207003697789).

- [`math\asinf`](../../docs/core_catalog/bindings/math.lm2#L35233)

  Вычислите арксинус `x`.

  **Результат:** арксинус `x`, в радианах.

  **Форма вызова:**

  ```lm2
  math\sdl\asinf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4585) · [SDL_stdinc.h:4613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4613)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e628fb9435d7ed95).

- [`math\atan`](../../docs/core_catalog/bindings/math.lm2#L35058)

  Вычислить арктангенс `x`.

  **Результат:** Арктангенс `x` в радианах или 0, если `x = 0`.

  **Форма вызова:**

  ```lm2
  math\sdl\atan(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdlib.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_stdlib.c#L23) · [SDL_stdinc.h:4615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8373998da5266bba).

- [`math\atan2`](../../docs/core_catalog/bindings/math.lm2#L35214)

  Вычислите арктангенс `y / x`, используя знаки x и y для корректировки квадранта результата.

  **Результат:** арктангенс `y / x` в радианах или, если `x = 0`, либо `-Pi/2`, `0`, , либо `Pi/2`, в зависимости от значения `y`.

  **Форма вызова:**

  ```lm2
  math\sdl\atan2(y := input_y; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4679) · [SDL_stdinc.h:4713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4713)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c1b6e066586510d).

- [`math\atan2f`](../../docs/core_catalog/bindings/math.lm2#L35396)

  Вычислите арктангенс `y / x`, используя знаки x и y для корректировки квадранта результата.

  **Результат:** арктангенс `y / x` в радианах или, если `x = 0`, либо `-Pi/2`, `0`, , либо `Pi/2`, в зависимости от значения `y`.

  **Форма вызова:**

  ```lm2
  math\sdl\atan2f(y := input_y; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4715) · [SDL_stdinc.h:4749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9df00d4294977000).

- [`math\atanf`](../../docs/core_catalog/bindings/math.lm2#L35240)

  Вычислить арктангенс `x`.

  **Результат:** Арктангенс `x` в радианах или 0, если `x = 0`.

  **Форма вызова:**

  ```lm2
  math\sdl\atanf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4647) · [SDL_stdinc.h:4677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4677)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d7cca72ee289d82).

- [`math\cos`](../../docs/core_catalog/bindings/math.lm2#L35072)

  Вычислите косинус `x`.

  **Результат:** косинус `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\cos(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4859) · [SDL_stdinc.h:4885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05ceb9666eb3abe4).

- [`math\cosf`](../../docs/core_catalog/bindings/math.lm2#L35254)

  Вычислите косинус `x`.

  **Результат:** косинус `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\cosf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4887) · [SDL_stdinc.h:4913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4913)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8fe87ea73a1263b8).

- [`math\sin`](../../docs/core_catalog/bindings/math.lm2#L35121)

  Вычислите синус `x`.

  **Результат:** синус `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\sin(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5640) · [SDL_stdinc.h:5666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b173df46fb211d1f).

- [`math\sinf`](../../docs/core_catalog/bindings/math.lm2#L35303)

  Вычислите синус `x`.

  **Результат:** синус `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\sinf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5668) · [SDL_stdinc.h:5694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5694)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7b4214873e771f1).

- [`math\tan`](../../docs/core_catalog/bindings/math.lm2#L35135)

  Вычислите тангенс `x`.

  **Результат:** тангенс `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\tan(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5748) · [SDL_stdinc.h:5776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5776)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_256735740e1c4b47).

- [`math\tanf`](../../docs/core_catalog/bindings/math.lm2#L35317)

  Вычислите тангенс `x`.

  **Результат:** тангенс `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\tanf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5778) · [SDL_stdinc.h:5806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5806)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c20da37238de5b1).

- [`math\cephes\acos`](../../docs/core_catalog/bindings/math.lm2#L248)

  **Форма вызова:**

  ```lm2
  math\cephes\acos(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_d0f76abc823ccaa5).

- [`math\acosh`](../../docs/core_catalog/bindings/math.lm2#L253)

  **Форма вызова:**

  ```lm2
  math\cephes\acosh(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_35a9f3429093c77c).

- [`math\cephes\asin`](../../docs/core_catalog/bindings/math.lm2#L258)

  **Форма вызова:**

  ```lm2
  math\cephes\asin(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_23f162730a07fe23).

- [`math\asinh`](../../docs/core_catalog/bindings/math.lm2#L506)

  **Форма вызова:**

  ```lm2
  math\cephes\asinh(xx := input_xx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4145cc15c4127cb7).

- [`math\cephes\atan`](../../docs/core_catalog/bindings/math.lm2#L263)

  **Форма вызова:**

  ```lm2
  math\cephes\atan(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a40fe436376db8ab).

- [`math\cephes\atan2`](../../docs/core_catalog/bindings/math.lm2#L552)

  **Форма вызова:**

  ```lm2
  math\cephes\atan2(y := input_y; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_24adec162d878b0d).

- [`math\atanh`](../../docs/core_catalog/bindings/math.lm2#L268)

  **Форма вызова:**

  ```lm2
  math\cephes\atanh(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_978f960de1e59f21).

- [`math\cephes\cos`](../../docs/core_catalog/bindings/math.lm2#L283)

  **Форма вызова:**

  ```lm2
  math\cephes\cos(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_103ea02e017b27e8).

- [`math\cosdg`](../../docs/core_catalog/bindings/math.lm2#L288)

  **Форма вызова:**

  ```lm2
  math\cephes\cosdg(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3b1a44b875dcf302).

- [`math\cosh`](../../docs/core_catalog/bindings/math.lm2#L293)

  **Форма вызова:**

  ```lm2
  math\cephes\cosh(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_762e6f1f1531a4a1).

- [`math\cosm1`](../../docs/core_catalog/bindings/math.lm2#L298)

  **Форма вызова:**

  ```lm2
  math\cephes\cosm1(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_800edf20ab65f556).

- [`math\cot`](../../docs/core_catalog/bindings/math.lm2#L303)

  **Форма вызова:**

  ```lm2
  math\cephes\cot(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_20613088699937fa).

- [`math\cotdg`](../../docs/core_catalog/bindings/math.lm2#L308)

  **Форма вызова:**

  ```lm2
  math\cephes\cotdg(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ac1e6f999e920703).

- [`math\hypot`](../../docs/core_catalog/bindings/math.lm2#L517)

  **Форма вызова:**

  ```lm2
  math\cephes\hypot(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_20a89ab2d387434d).

- [`math\radian`](../../docs/core_catalog/bindings/math.lm2#L196)

  **Форма вызова:**

  ```lm2
  math\cephes\radian(d := input_d; m := input_m; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b34f901217b6203d).

- [`math\cephes\sin`](../../docs/core_catalog/bindings/math.lm2#L438)

  **Форма вызова:**

  ```lm2
  math\cephes\sin(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_094c01a96c8b3ba0).

- [`math\sindg`](../../docs/core_catalog/bindings/math.lm2#L443)

  **Форма вызова:**

  ```lm2
  math\cephes\sindg(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e5fb67267e74e3fb).

- [`math\sinh`](../../docs/core_catalog/bindings/math.lm2#L448)

  **Форма вызова:**

  ```lm2
  math\cephes\sinh(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e158425d03ad201f).

- [`math\cephes\tan`](../../docs/core_catalog/bindings/math.lm2#L458)

  **Форма вызова:**

  ```lm2
  math\cephes\tan(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3ae68267f3453f3f).

- [`math\tandg`](../../docs/core_catalog/bindings/math.lm2#L463)

  **Форма вызова:**

  ```lm2
  math\cephes\tandg(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7997c922227d0171).

- [`math\tanh`](../../docs/core_catalog/bindings/math.lm2#L468)

  **Форма вызова:**

  ```lm2
  math\cephes\tanh(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3f7b99dcac384602).

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `b`, `c`, `n`, `nn`, `v` | Аргумент, степень, порядок или параметры функции: `pow(x, y)` вычисляет `x^y`; `n`/`nn`/`v` задают порядок Bessel, а `a`/`b`/`c` — параметры beta, gamma и гипергеометрических функций. |
| `ai`, `aip`, `bi`, `bip` | Четыре результата `airy`: Ai, её производная, Bi и её производная. |
| `y0` | Вероятность для обратной дополненной неполной gamma-функции `igami`. |
| `ret`, `err` | `ret` получает результат сложения или умножения с проверкой переполнения; `err` — оценку ошибки гипергеометрической функции. |
| `sign`, `type` | В `expx2` отрицательный `sign` выбирает `exp(−x²)`, иначе вычисляется `exp(x²)`. `type` выбирает поправку сходимости в `hyp2f0`. |

- [`math\exp`](../../docs/core_catalog/bindings/math.lm2#L35079)

  Вычислите экспоненту `x`.

  **Результат:** значение `e^x`.

  **Форма вызова:**

  ```lm2
  math\sdl\exp(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4915) · [SDL_stdinc.h:4945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4945)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a35528d0998d0fe).

- [`math\expf`](../../docs/core_catalog/bindings/math.lm2#L35261)

  Вычислите экспоненту `x`.

  **Результат:** значение `e^x`.

  **Форма вызова:**

  ```lm2
  math\sdl\expf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:4947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4947) · [SDL_stdinc.h:4977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4977)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_662b52111ee7bb69).

- [`math\log`](../../docs/core_catalog/bindings/math.lm2#L35100)

  Вычислите натуральный логарифм `x`.

  **Результат:** натуральный логарифм `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\log(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5251) · [SDL_stdinc.h:5279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5279)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_825ccdf3542c4810).

- [`math\log10`](../../docs/core_catalog/bindings/math.lm2#L35107)

  Вычислите логарифм по основанию 10 от `x`.

  **Результат:** логарифм `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\log10(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5310) · [SDL_stdinc.h:5338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb6c2e16ee969c36).

- [`math\log10f`](../../docs/core_catalog/bindings/math.lm2#L35282)

  Вычислите логарифм по основанию 10 от `x`.

  **Результат:** логарифм `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\log10f(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5340) · [SDL_stdinc.h:5368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_517d3d24100297d0).

- [`math\logf`](../../docs/core_catalog/bindings/math.lm2#L35289)

  Вычислите натуральный логарифм `x`.

  **Результат:** натуральный логарифм `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\logf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5281) · [SDL_stdinc.h:5308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80a7b2204e2fa6c8).

- [`math\pow`](../../docs/core_catalog/bindings/math.lm2#L35200)

  Возведите `x` в степень `y`.

  **Результат:** `x` возведен в степень `y`.

  **Форма вызова:**

  ```lm2
  math\sdl\pow(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5410) · [SDL_stdinc.h:5440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c9cb8ccd0e102ae).

- [`math\powf`](../../docs/core_catalog/bindings/math.lm2#L35382)

  Возведите `x` в степень `y`.

  **Результат:** `x` возведен в степень `y`.

  **Форма вызова:**

  ```lm2
  math\sdl\powf(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5442) · [SDL_stdinc.h:5472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb339d9740740de7).

- [`math\size_add_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L35480)

  Добавьте два integer, проверив переполнение.

  **Результат:** false при переполнении, true, если результат добавляется без переполнения.

  **Форма вызова:**

  ```lm2
  math\sdl\size_add_check_overflow(a := input_a; b := input_b; ret := input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:6117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6117) · [SDL_stdinc.h:6134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e49291e35864a44).

- [`math\size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L35489)

  Это необходимо обернуть строкой, а не прямым #define, как и вызов __builtin_mul_overflow() выше.

  **Форма вызова:**

  ```lm2
  math\sdl\size_add_check_overflow_builtin(a := input_a; b := input_b; ret := input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:6145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6145) · [SDL_stdinc.h:6147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dcd709730f631ad8).

- [`math\size_mul_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L35498)

  Умножьте два integer, проверив на переполнение.

  **Результат:** false при переполнении, true, если результат умножается без переполнения.

  **Форма вызова:**

  ```lm2
  math\sdl\size_mul_check_overflow(a := input_a; b := input_b; ret := input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:6078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6078) · [SDL_stdinc.h:6095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6095)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b3c71e9704cbe86).

- [`math\size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L35507)

  Это необходимо обернуть строкой, а не прямым #define, поскольку __builtin_mul_overflow() является универсальным по type, но мы хотим быть последовательными в интерпретации a и b как size_t.

  **Форма вызова:**

  ```lm2
  math\sdl\size_mul_check_overflow_builtin(a := input_a; b := input_b; ret := input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:6106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6106) · [SDL_stdinc.h:6109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0cdbe3944ea49f52).

- [`math\sqrt`](../../docs/core_catalog/bindings/math.lm2#L35128)

  Вычислить квадратный корень из `x`.

  **Результат:** Квадратный корень из `x`.

  **Пример LMX:**

  ```lm2
  math\sdl\sqrt(81.0)
  ```

  Пример из справки компонента, основанный на его исходниках. Ожидаемый результат: 9.0. Пример не запускался (NOT_RUN).

  Источник: [SDL_stdinc.h:5696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5696) · [SDL_stdinc.h:5720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7cd9ed001749fd0e).

- [`math\sqrtf`](../../docs/core_catalog/bindings/math.lm2#L35310)

  Вычислить квадратный корень из `x`.

  **Результат:** Квадратный корень из `x`.

  **Форма вызова:**

  ```lm2
  math\sdl\sqrtf(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_stdinc.h:5722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5722) · [SDL_stdinc.h:5746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_187058960e793da9).

- [`math\airy`](../../docs/core_catalog/bindings/math.lm2#L683)

  **Форма вызова:**

  ```lm2
  math\cephes\airy(x := input_x; ai := input_ai; aip := input_aip; bi := input_bi; bip := input_bip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4471672649e43562).

- [`math\beta`](../../docs/core_catalog/bindings/math.lm2#L83)

  **Форма вызова:**

  ```lm2
  math\cephes\beta(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3d4cb6851988156f).

- [`math\cbrt`](../../docs/core_catalog/bindings/math.lm2#L273)

  **Форма вызова:**

  ```lm2
  math\cephes\cbrt(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_86d2aa733a3ead84).

- [`math\erf`](../../docs/core_catalog/bindings/math.lm2#L313)

  **Пример LMX:**

  ```lm2
  math\cephes\erf(0.0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0.0. Пример не запускался (NOT_RUN).

  Источник: [lmx_cephes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_24f08cafb8396540).

- [`math\erfc`](../../docs/core_catalog/bindings/math.lm2#L30)

  **Форма вызова:**

  ```lm2
  math\cephes\erfc(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2244a9b566f386bc).

- [`math\cephes\exp`](../../docs/core_catalog/bindings/math.lm2#L318)

  **Форма вызова:**

  ```lm2
  math\cephes\exp(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3a27dd670e4aa6a9).

- [`math\exp10`](../../docs/core_catalog/bindings/math.lm2#L323)

  **Форма вызова:**

  ```lm2
  math\cephes\exp10(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_97202826a3bde671).

- [`math\exp2`](../../docs/core_catalog/bindings/math.lm2#L328)

  **Форма вызова:**

  ```lm2
  math\cephes\exp2(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c88e9af4ff5e26f6).

- [`math\expm1`](../../docs/core_catalog/bindings/math.lm2#L333)

  **Форма вызова:**

  ```lm2
  math\cephes\expm1(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_967acf6696dc27a8).

- [`math\expx2`](../../docs/core_catalog/bindings/math.lm2#L631)

  **Форма вызова:**

  ```lm2
  math\cephes\expx2(x := input_x; sign := input_sign)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_0bbde0c5eb7d50c6).

- [`math\gamma`](../../docs/core_catalog/bindings/math.lm2#L348)

  **Форма вызова:**

  ```lm2
  math\cephes\gamma(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_6bf54a6c5d8fab87).

- [`math\hyp2f0`](../../docs/core_catalog/bindings/math.lm2#L597)

  **Форма вызова:**

  ```lm2
  math\cephes\hyp2f0(a := input_a; b := input_b; x := input_x; type := input_type; err := input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c15fae9fbbe95bd2).

- [`math\hyp2f1`](../../docs/core_catalog/bindings/math.lm2#L104)

  **Форма вызова:**

  ```lm2
  math\cephes\hyp2f1(a := input_a; b := input_b; c := input_c; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_50287f84c7eb321c).

- [`math\hyperg`](../../docs/core_catalog/bindings/math.lm2#L138)

  **Форма вызова:**

  ```lm2
  math\cephes\hyperg(a := input_a; b := input_b; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2ab82dd99bb7d232).

- [`math\i0`](../../docs/core_catalog/bindings/math.lm2#L353)

  **Форма вызова:**

  ```lm2
  math\cephes\i0(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7b69cf027ab912fc).

- [`math\i0e`](../../docs/core_catalog/bindings/math.lm2#L358)

  **Форма вызова:**

  ```lm2
  math\cephes\i0e(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_59ef14d2fa826279).

- [`math\i1`](../../docs/core_catalog/bindings/math.lm2#L363)

  **Форма вызова:**

  ```lm2
  math\cephes\i1(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b394033154b56874).

- [`math\i1e`](../../docs/core_catalog/bindings/math.lm2#L368)

  **Форма вызова:**

  ```lm2
  math\cephes\i1e(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_f40f329e00ddff66).

- [`math\igam`](../../docs/core_catalog/bindings/math.lm2#L149)

  **Форма вызова:**

  ```lm2
  math\cephes\igam(a := input_a; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ed9f71827176b4eb).

- [`math\igamc`](../../docs/core_catalog/bindings/math.lm2#L155)

  **Форма вызова:**

  ```lm2
  math\cephes\igamc(a := input_a; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ff5664c65ac90418).

- [`math\igami`](../../docs/core_catalog/bindings/math.lm2#L46)

  **Форма вызова:**

  ```lm2
  math\cephes\igami(a := input_a; y0 := input_y0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_30214e8682b4a6d1).

- [`math\iv`](../../docs/core_catalog/bindings/math.lm2#L227)

  **Форма вызова:**

  ```lm2
  math\cephes\iv(v := input_v; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4c2d3f6dc47dd96f).

- [`math\j0`](../../docs/core_catalog/bindings/math.lm2#L373)

  **Форма вызова:**

  ```lm2
  math\cephes\j0(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_616cc384f435c862).

- [`math\j1`](../../docs/core_catalog/bindings/math.lm2#L378)

  **Форма вызова:**

  ```lm2
  math\cephes\j1(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fde57f70be327a65).

- [`math\jn`](../../docs/core_catalog/bindings/math.lm2#L790)

  **Форма вызова:**

  ```lm2
  math\cephes\jn(n := input_n; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_017328047092df67).

- [`math\jv`](../../docs/core_catalog/bindings/math.lm2#L207)

  **Форма вызова:**

  ```lm2
  math\cephes\jv(n := input_n; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fbe34eb57b8fec77).

- [`math\k0`](../../docs/core_catalog/bindings/math.lm2#L383)

  **Форма вызова:**

  ```lm2
  math\cephes\k0(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8a8f219dc59e0f23).

- [`math\k0e`](../../docs/core_catalog/bindings/math.lm2#L388)

  **Форма вызова:**

  ```lm2
  math\cephes\k0e(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7783b2f99901ada6).

- [`math\k1`](../../docs/core_catalog/bindings/math.lm2#L393)

  **Форма вызова:**

  ```lm2
  math\cephes\k1(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_082329147ff27dab).

- [`math\k1e`](../../docs/core_catalog/bindings/math.lm2#L398)

  **Форма вызова:**

  ```lm2
  math\cephes\k1e(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fe3606bfbf803200).

- [`math\kn`](../../docs/core_catalog/bindings/math.lm2#L768)

  **Форма вызова:**

  ```lm2
  math\cephes\kn(nn := input_nn; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_1f8627eb51453e62).

- [`math\lbeta`](../../docs/core_catalog/bindings/math.lm2#L89)

  **Форма вызова:**

  ```lm2
  math\cephes\lbeta(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c9fb036b4deff8fa).

- [`math\lgam`](../../docs/core_catalog/bindings/math.lm2#L403)

  **Форма вызова:**

  ```lm2
  math\cephes\lgam(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_80a79e8e9c782b07).

- [`math\cephes\log`](../../docs/core_catalog/bindings/math.lm2#L408)

  **Форма вызова:**

  ```lm2
  math\cephes\log(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b3a357fa97b30a34).

- [`math\cephes\log10`](../../docs/core_catalog/bindings/math.lm2#L413)

  **Форма вызова:**

  ```lm2
  math\cephes\log10(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_edf5bff2e4c2e8d0).

- [`math\log1p`](../../docs/core_catalog/bindings/math.lm2#L418)

  **Форма вызова:**

  ```lm2
  math\cephes\log1p(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ac06760dd65e0edb).

- [`math\log2`](../../docs/core_catalog/bindings/math.lm2#L423)

  **Форма вызова:**

  ```lm2
  math\cephes\log2(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8e816e1b7f7cfe00).

- [`math\onef2`](../../docs/core_catalog/bindings/math.lm2#L570)

  **Форма вызова:**

  ```lm2
  math\cephes\onef2(a := input_a; b := input_b; c := input_c; x := input_x; err := input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3887f01ee3306290).

- [`math\cephes\pow`](../../docs/core_catalog/bindings/math.lm2#L523)

  **Форма вызова:**

  ```lm2
  math\cephes\pow(x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e6847b79377ea5d9).

- [`math\powi`](../../docs/core_catalog/bindings/math.lm2#L609)

  **Форма вызова:**

  ```lm2
  math\cephes\powi(x := input_x; nn := input_nn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_3e15da4c096424a9).

- [`math\psi`](../../docs/core_catalog/bindings/math.lm2#L428)

  **Форма вызова:**

  ```lm2
  math\cephes\psi(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_9c1524978f2145f9).

- [`math\cephes\sqrt`](../../docs/core_catalog/bindings/math.lm2#L453)

  **Форма вызова:**

  ```lm2
  math\cephes\sqrt(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ea061486af6a4996).

- [`math\threef0`](../../docs/core_catalog/bindings/math.lm2#L579)

  **Форма вызова:**

  ```lm2
  math\cephes\threef0(a := input_a; b := input_b; c := input_c; x := input_x; err := input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b682b2a0c3c3a97c).

- [`math\y0`](../../docs/core_catalog/bindings/math.lm2#L473)

  **Форма вызова:**

  ```lm2
  math\cephes\y0(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_85e7ada6e657044e).

- [`math\y1`](../../docs/core_catalog/bindings/math.lm2#L478)

  **Форма вызова:**

  ```lm2
  math\cephes\y1(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_978dd0d6fe5fa5f7).

- [`math\yn`](../../docs/core_catalog/bindings/math.lm2#L796)

  **Форма вызова:**

  ```lm2
  math\cephes\yn(n := input_n; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a8eb03180ce9191b).

- [`math\yv`](../../docs/core_catalog/bindings/math.lm2#L239)

  **Форма вызова:**

  ```lm2
  math\cephes\yv(v := input_v; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8c7bbe4f67ddc74f).

<a id="example-capi_7cd9ed001749fd0e"></a>
### Пример: `math\sqrt`

Вычисление квадратного корня из 81 без инициализации экрана или аудиоустройства.

```lm2
Examples:
    usage:
        double: x 81.0
        return: double
        run:
            return: math\sqrt(x := x)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_platform_extra_sdl3\Examples\usage\run()
```

Условия этого примера:

- SDL_sqrt is a utility function and does not require SDL_Init; the native library must still be admitted for the selected platform profile.

Проверка ожидает нативный результат: `9.0`.

[Пример LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2#L58)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_24f08cafb8396540"></a>
### Пример: `math\erf`

Вычисление нечётной функции ошибок в нуле.

```lm2
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: math\erf(x := x)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_cephes\Examples\usage\run()
```

Проверка ожидает нативный результат: `0.0`.

[Пример LMX](../../docs/core_catalog/bindings/base_cephes.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/base_cephes.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-complex"></a>
## Комплексная арифметика

Комплексные операции обрабатывают действительную и мнимую части вместе. Модуль возвращает вещественную величину; арифметические операции сохраняют комплексный результат.

| Аргументы | Назначение и использование |
| --- | --- |
| `z`, `a`, `b` | Комплексные числа с действительной и мнимой частями. В `cmov(a, b)` копирование идёт из `a` в `b`; `cneg(a)` меняет `a` на месте. |
| `w`, `c` | Место для комплексного результата. Для `csub`/`cdiv` порядок в Cephes — `b−a` и `b/a`. |

- [`math\cabs`](../../docs/core_catalog/bindings/math.lm2#L970)

  **Форма вызова:**

  ```lm2
  math\cephes\cabs(z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c97bb84f7b8a882e).

- [`math\cacos`](../../docs/core_catalog/bindings/math.lm2#L980)

  **Форма вызова:**

  ```lm2
  math\cephes\cacos(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4b1dc55e36f737b4).

- [`math\cacosh`](../../docs/core_catalog/bindings/math.lm2#L986)

  **Форма вызова:**

  ```lm2
  math\cephes\cacosh(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_039f19eaace562ba).

- [`math\cadd`](../../docs/core_catalog/bindings/math.lm2#L928)

  **Форма вызова:**

  ```lm2
  math\cephes\cadd(a := input_a; b := input_b; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_1891ff982e551417).

- [`math\casin`](../../docs/core_catalog/bindings/math.lm2#L992)

  **Форма вызова:**

  ```lm2
  math\cephes\casin(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a4023a9b571e4acf).

- [`math\casinh`](../../docs/core_catalog/bindings/math.lm2#L998)

  **Форма вызова:**

  ```lm2
  math\cephes\casinh(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8db993ade65f90c8).

- [`math\catan`](../../docs/core_catalog/bindings/math.lm2#L1004)

  **Форма вызова:**

  ```lm2
  math\cephes\catan(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_780145de0f7f77a2).

- [`math\catanh`](../../docs/core_catalog/bindings/math.lm2#L1010)

  **Форма вызова:**

  ```lm2
  math\cephes\catanh(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_9d6ff6c332ef7299).

- [`math\ccos`](../../docs/core_catalog/bindings/math.lm2#L1016)

  **Форма вызова:**

  ```lm2
  math\cephes\ccos(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_9f23fa66d705619d).

- [`math\ccosh`](../../docs/core_catalog/bindings/math.lm2#L1022)

  **Форма вызова:**

  ```lm2
  math\cephes\ccosh(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_f4edcf6aa4e1abbb).

- [`math\ccot`](../../docs/core_catalog/bindings/math.lm2#L1028)

  **Форма вызова:**

  ```lm2
  math\cephes\ccot(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_21d837b2e725e75e).

- [`math\cdiv`](../../docs/core_catalog/bindings/math.lm2#L935)

  **Форма вызова:**

  ```lm2
  math\cephes\cdiv(a := input_a; b := input_b; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_849cbfc54ee1a1ad).

- [`math\cexp`](../../docs/core_catalog/bindings/math.lm2#L1034)

  **Форма вызова:**

  ```lm2
  math\cephes\cexp(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_64ce623adcbb719c).

- [`math\clog`](../../docs/core_catalog/bindings/math.lm2#L1040)

  **Форма вызова:**

  ```lm2
  math\cephes\clog(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_1bd2a7b9cb6cd14d).

- [`math\cmov`](../../docs/core_catalog/bindings/math.lm2#L907)

  **Форма вызова:**

  ```lm2
  math\cephes\cmov(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b0d7f99d1ecf9620).

- [`math\cmul`](../../docs/core_catalog/bindings/math.lm2#L942)

  **Форма вызова:**

  ```lm2
  math\cephes\cmul(a := input_a; b := input_b; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4a7215282768c204).

- [`math\cneg`](../../docs/core_catalog/bindings/math.lm2#L916)

  **Форма вызова:**

  ```lm2
  math\cephes\cneg(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_38193f032414c977).

- [`math\cpow`](../../docs/core_catalog/bindings/math.lm2#L961)

  **Форма вызова:**

  ```lm2
  math\cephes\cpow(a := input_a; z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2cdb10261f5d1854).

- [`math\csin`](../../docs/core_catalog/bindings/math.lm2#L1046)

  **Форма вызова:**

  ```lm2
  math\cephes\csin(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_27e9f2e9c2935760).

- [`math\csinh`](../../docs/core_catalog/bindings/math.lm2#L1052)

  **Форма вызова:**

  ```lm2
  math\cephes\csinh(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_87b33880182eb270).

- [`math\csqrt`](../../docs/core_catalog/bindings/math.lm2#L1058)

  **Форма вызова:**

  ```lm2
  math\cephes\csqrt(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_fa5883bd46bf232c).

- [`math\csub`](../../docs/core_catalog/bindings/math.lm2#L949)

  **Форма вызова:**

  ```lm2
  math\cephes\csub(a := input_a; b := input_b; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_476aee6ffab92ca6).

- [`math\ctan`](../../docs/core_catalog/bindings/math.lm2#L1064)

  **Форма вызова:**

  ```lm2
  math\cephes\ctan(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a0e696bf7526bb41).

- [`math\ctanh`](../../docs/core_catalog/bindings/math.lm2#L1070)

  **Форма вызова:**

  ```lm2
  math\cephes\ctanh(z := input_z; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_d851703cf6a9eb23).

<a id="purpose-polynomials"></a>
## Вычисление полиномов

Передайте коэффициенты в порядке, который принимает выбранный вычислитель. Вычисление значения полинома и поиск его корней — отдельные задачи.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Точка вычисления полинома или ряда. |
| `coef`, `N` | Коэффициенты Horner по убыванию степени и степень N: `polevl` читает N+1 коэффициент; `p1evl` подразумевает старший коэффициент 1. |
| `array`, `n` | Коэффициенты ряда Chebyshev и их число. |

- [`math\chbevl`](../../docs/core_catalog/bindings/math.lm2#L645)

  **Форма вызова:**

  ```lm2
  math\cephes\chbevl(x := input_x; array := input_array; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_66074631b0733a60).

- [`math\p1evl`](../../docs/core_catalog/bindings/math.lm2#L658)

  **Форма вызова:**

  ```lm2
  math\cephes\p1evl(x := input_x; coef := input_coef; N := input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a055bd6490b30c33).

- [`math\polevl`](../../docs/core_catalog/bindings/math.lm2#L665)

  **Форма вызова:**

  ```lm2
  math\cephes\polevl(x := input_x; coef := input_coef; N := input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_36c7d9582c3b9667).

<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `k`, `n`, `p` | Число событий/испытаний и вероятность для биномиального или отрицательного биномиального распределения. |
| `x`, `y`, `y0` | Точка вычисления функции распределения либо вероятность для обратной функции. |
| `a`, `b`, `ia`, `ib`, `df`, `m` | Параметры формы, степени свободы или среднее соответствующего распределения. |

- [`math\bdtr`](../../docs/core_catalog/bindings/math.lm2#L843)

  **Форма вызова:**

  ```lm2
  math\cephes\bdtr(k := input_k; n := input_n; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_944098d887a1b712).

- [`math\bdtrc`](../../docs/core_catalog/bindings/math.lm2#L850)

  **Форма вызова:**

  ```lm2
  math\cephes\bdtrc(k := input_k; n := input_n; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_cade60fb8ada0294).

- [`math\bdtri`](../../docs/core_catalog/bindings/math.lm2#L884)

  **Форма вызова:**

  ```lm2
  math\cephes\bdtri(k := input_k; n := input_n; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b89a6ce7ab3a785c).

- [`math\btdtr`](../../docs/core_catalog/bindings/math.lm2#L117)

  **Форма вызова:**

  ```lm2
  math\cephes\btdtr(a := input_a; b := input_b; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_97ca91320d4524d0).

- [`math\chdtr`](../../docs/core_catalog/bindings/math.lm2#L166)

  **Форма вызова:**

  ```lm2
  math\cephes\chdtr(df := input_df; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_4b624741c193ecc4).

- [`math\chdtrc`](../../docs/core_catalog/bindings/math.lm2#L172)

  **Форма вызова:**

  ```lm2
  math\cephes\chdtrc(df := input_df; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7bd4717bd33137aa).

- [`math\chdtri`](../../docs/core_catalog/bindings/math.lm2#L183)

  **Форма вызова:**

  ```lm2
  math\cephes\chdtri(df := input_df; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_604d86165337f9ca).

- [`math\drand`](../../docs/core_catalog/bindings/math.lm2#L1080)

  **Форма вызова:**

  ```lm2
  math\cephes\drand(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_abc34594e0e81356).

- [`math\fdtr`](../../docs/core_catalog/bindings/math.lm2#L810)

  **Форма вызова:**

  ```lm2
  math\cephes\fdtr(ia := input_ia; ib := input_ib; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_c453e31f54c0feda).

- [`math\fdtrc`](../../docs/core_catalog/bindings/math.lm2#L817)

  **Форма вызова:**

  ```lm2
  math\cephes\fdtrc(ia := input_ia; ib := input_ib; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_996fbef5919c8956).

- [`math\fdtri`](../../docs/core_catalog/bindings/math.lm2#L830)

  **Форма вызова:**

  ```lm2
  math\cephes\fdtri(ia := input_ia; ib := input_ib; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_dcae7805832092b5).

- [`math\gdtr`](../../docs/core_catalog/bindings/math.lm2#L124)

  **Форма вызова:**

  ```lm2
  math\cephes\gdtr(a := input_a; b := input_b; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_41ebe945bc9f9968).

- [`math\gdtrc`](../../docs/core_catalog/bindings/math.lm2#L131)

  **Форма вызова:**

  ```lm2
  math\cephes\gdtrc(a := input_a; b := input_b; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_566a23eb87d7595d).

- [`math\kolmogi`](../../docs/core_catalog/bindings/math.lm2#L216)

  **Форма вызова:**

  ```lm2
  math\cephes\kolmogi(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_8d0c572c6f8a0a5f).

- [`math\kolmogorov`](../../docs/core_catalog/bindings/math.lm2#L532)

  **Форма вызова:**

  ```lm2
  math\cephes\kolmogorov(y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_352d21b2df962a7b).

- [`math\nbdtr`](../../docs/core_catalog/bindings/math.lm2#L857)

  **Форма вызова:**

  ```lm2
  math\cephes\nbdtr(k := input_k; n := input_n; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_ea507ad91d925964).

- [`math\nbdtrc`](../../docs/core_catalog/bindings/math.lm2#L864)

  **Форма вызова:**

  ```lm2
  math\cephes\nbdtrc(k := input_k; n := input_n; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_7807d590b7e6205e).

- [`math\nbdtri`](../../docs/core_catalog/bindings/math.lm2#L871)

  **Форма вызова:**

  ```lm2
  math\cephes\nbdtri(k := input_k; n := input_n; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b073c73baa3ee385).

- [`math\ndtr`](../../docs/core_catalog/bindings/math.lm2#L35)

  **Форма вызова:**

  ```lm2
  math\cephes\ndtr(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_b6c2d7ef91645c69).

- [`math\ndtri`](../../docs/core_catalog/bindings/math.lm2#L541)

  **Форма вызова:**

  ```lm2
  math\cephes\ndtri(y0 := input_y0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_f95e398fdfa64a9a).

- [`math\pdtr`](../../docs/core_catalog/bindings/math.lm2#L707)

  **Форма вызова:**

  ```lm2
  math\cephes\pdtr(k := input_k; m := input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_16fdb4ea79d2f459).

- [`math\pdtrc`](../../docs/core_catalog/bindings/math.lm2#L713)

  **Форма вызова:**

  ```lm2
  math\cephes\pdtrc(k := input_k; m := input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_091c70c14424b659).

- [`math\pdtri`](../../docs/core_catalog/bindings/math.lm2#L746)

  **Форма вызова:**

  ```lm2
  math\cephes\pdtri(k := input_k; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a5ad1332305dd793).

- [`math\smirnov`](../../docs/core_catalog/bindings/math.lm2#L757)

  **Форма вызова:**

  ```lm2
  math\cephes\smirnov(n := input_n; e := input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_a81ee6f87fe5c0a3).

- [`math\smirnovi`](../../docs/core_catalog/bindings/math.lm2#L779)

  **Форма вызова:**

  ```lm2
  math\cephes\smirnovi(n := input_n; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_63f7fc0bed4fb38b).

- [`math\stdtr`](../../docs/core_catalog/bindings/math.lm2#L735)

  **Форма вызова:**

  ```lm2
  math\cephes\stdtr(k := input_k; t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_bf6f05ddc57f5e64).

- [`math\stdtri`](../../docs/core_catalog/bindings/math.lm2#L724)

  **Форма вызова:**

  ```lm2
  math\cephes\stdtri(k := input_k; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_e26c6f443f5d18d0).

<a id="purpose-noise"></a>
## Процедурный шум

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z` | Координаты точки трёхмерного шума. |
| `x_wrap`, `y_wrap`, `z_wrap` | Период повторения по осям; 0 выбирает стандартный период. |
| `lacunarity`, `gain`, `octaves`, `offset`, `seed` | Изменение частоты и амплитуды между октавами, число октав, смещение ridge и seed. |
| `dx`, `dy`, `dz` | Места для производных шума по координатам. |

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/math.lm2#L37240)

  **Форма вызова:**

  ```lm2
  math\stb\stb_perlin_fbm_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; octaves := input_octaves)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_perlin.h:121](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f1c35c9c4e3f33b4).

- [`math\stb_perlin_noise3`](../../docs/core_catalog/bindings/math.lm2#L37270)

  **Форма вызова:**

  ```lm2
  math\stb\stb_perlin_noise3(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_perlin.h:111](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_43db81fc6c524cbf).

- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/math.lm2#L37342)

  **Форма вызова:**

  ```lm2
  math\stb\stb_perlin_noise3_derivatives(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed; dx := input_dx; dy := input_dy; dz := input_dz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_perlin.h:119](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_31e77bc04acc5963).

- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/math.lm2#L37314)

  **Форма вызова:**

  ```lm2
  math\stb\stb_perlin_noise3_seed(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_perlin.h:117](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1ce1760ce1111811).

- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/math.lm2#L37292)

  **Форма вызова:**

  ```lm2
  math\stb\stb_perlin_noise3_wrap_nonpow2(x := input_x; y := input_y; z := input_z; x_wrap := input_x_wrap; y_wrap := input_y_wrap; z_wrap := input_z_wrap; seed := input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_perlin.h:118](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_83d6ee6775c718ed).

- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/math.lm2#L37220)

  **Форма вызова:**

  ```lm2
  math\stb\stb_perlin_ridge_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; offset := input_offset; octaves := input_octaves)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_perlin.h:120](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6193233e15f55521).

- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/math.lm2#L37250)

  **Форма вызова:**

  ```lm2
  math\stb\stb_perlin_turbulence_noise3(x := input_x; y := input_y; z := input_z; lacunarity := input_lacunarity; gain := input_gain; octaves := input_octaves)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_perlin.h:122](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_perlin.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8740dbae905613df).

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `name`, `code` — Имя математической функции и код ошибки для обработчика диагностики Cephes.

- [`math\mtherr`](../../docs/core_catalog/bindings/math.lm2#L896)

  **Форма вызова:**

  ```lm2
  math\cephes\mtherr(name := input_name; code := input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_cephes.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_cephes.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cephes.ru.md#method-capi_2a187df77e099022).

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
| `A [* ()] B` | Внешнее произведение: список связанных осей явно пуст. |
| `A [* i:j] B` | Связать оси i и j и суммировать по общей координате. |
| `A [op i=j] B` | Сохранить общую координату связанных осей в результате. |
| `A [op i*j] B` | Соединить две независимые координаты в одну ось. |
| `[+ axis:] A`, `[* axis:] A` | Сумма или произведение вдоль выбранной оси. |
| `[+ :] A` | Сумма по всем осям. |
| `[+ i:j] A`, `[* i:j] A` | Сумма или произведение по диагонали выбранных осей. |
| `[* i=j] A` | Выбрать диагональ без reduction. |
| `[* -> axes] A` | Переставить оси. |
| `A .(d)op B` | Передать операции параметр `depth`. |
| `fuse(expression)` | Выполнить выражение по выбранному поддерживаемому плану объединённого вычисления. |

Здесь `op` обозначает выбранный метод, а `axes` — список номеров осей. Для стандартного Map положительная глубина d проходит d внешних осей; явный 0 задаёт максимальную глубину. Отсутствие модификатора сохраняет поведение операции по умолчанию: `A * B` умножает элементы, `A [*] B` — матрицы.

Индексы осей начинаются с нуля. У `[\]` квадратной невырожденной должна быть A, у `[/]` — B. Методы факторизации, обратной матрицы и матричных функций входят в группу [`math\linear`](math-linear.ru.md).

[Массивные операции](../LMX_semantics.ru.md#array-operations) · [Полные матричные контракты](../../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts) · [Depth](../../docs/spec/OPERATOR_DEPTH.ru.md)

[Все группы операторов](../operators.ru.md)
