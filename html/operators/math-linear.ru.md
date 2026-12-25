# Линейная алгебра

Линейная алгебра — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Именованные матричные методы работают с матрицей целиком. В adapters векторов и матриц размер, тип элементов и место результата заданы сигнатурой: `vec3` содержит три `float`, `ivec3` — три `int`, а `dest` указывает, куда записать результат.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32319) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

## Матричные методы

Эти методы работают с матрицей целиком. Размеры, профили результатов и численные параметры описаны в матричных контрактах.

| Метод | Действие |
| --- | --- |
| `math.linear\inv(A)` | Обратная квадратная невырожденная матрица. |
| `math.linear\transpose(A)` | Транспонирование без комплексного сопряжения. |
| `math.linear\adjoint(A)` | Транспонирование с комплексным сопряжением. |
| `math.linear\det(A)` | Определитель квадратной матрицы. |
| `math.linear\slogdet(A)` | Знак или фаза определителя и логарифм его модуля: sign и logAbsDet. |
| `math.linear\trace(A)` | Сумма элементов главной диагонали. |
| `math.linear\rank(A)` | Алгебраический или численный ранг матрицы. |
| `math.linear\norm(A)` | Матричная норма; по умолчанию Frobenius. |
| `math.linear\cond(A)` | Число обусловленности; по умолчанию order := 2. |
| `math.linear\lu(A)` | LU-разложение с описанными профилем перестановками. |
| `math.linear\qr(A)` | QR-разложение. |
| `math.linear\cholesky(A)` | Разложение Cholesky положительно определённой матрицы. |
| `math.linear\eig(A)` | Собственные значения и выбранные собственные векторы. |
| `math.linear\svd(A)` | Сингулярное разложение. |
| `math.linear\schur(A)` | Разложение Schur. |
| `math.linear\pinv(A)` | Псевдообратная матрица. |
| `math.linear\nullspace(A)` | Базис ядра матрицы. |
| `math.linear\leastSquares(A, B)` | Решение задачи least squares. |
| `math.linear\kron(A, B)` | Произведение Kronecker. |
| `math.linear\exp(A)` | Матричная экспонента. |
| `math.linear\log(A)` | Матричный логарифм. |
| `math.linear\sqrt(A)` | Матричный квадратный корень. |
| `math.linear\sin(A)` | Матричный синус. |
| `math.linear\cos(A)` | Матричный косинус. |

[Матричные контракты](../../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts) · [Примеры вычислений](../LMX_semantics.ru.md#matrix-depth-example)

[Базовые массивные и матричные формы](math.ru.md#base-array-operations).

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Векторы — 1](math-linear--vectors-01.ru.md) | 300 |
| [Векторы — 2](math-linear--vectors-02.ru.md) | 300 |
| [Векторы — 3](math-linear--vectors-03.ru.md) | 300 |
| [Векторы — 4](math-linear--vectors-04.ru.md) | 207 |
| [Матрицы и системы уравнений — 1](math-linear--matrices-01.ru.md) | 300 |
| [Матрицы и системы уравнений — 2](math-linear--matrices-02.ru.md) | 54 |
| [Кватернионы](math-linear--quaternions.ru.md) | 188 |
| [Перенос, поворот и масштаб](math-linear--transforms.ru.md) | 172 |
| [Камеры и проекции — 1](math-linear--projection-01.ru.md) | 300 |
| [Камеры и проекции — 2](math-linear--projection-02.ru.md) | 122 |
| [Границы, пересечения и видимость](math-linear--bounds.ru.md) | 103 |
| [Кривые и интерполяция](math-linear--interpolation.ru.md) | 77 |

## Содержание

- [Цветовые вычисления](#purpose-colors)
- [Числовые преобразования и сравнения](#purpose-utilities)

<a id="purpose-colors"></a>
## Цветовые вычисления

**Аргументы:** `rgb` — Три компонента RGB; функция возвращает скалярную яркость.

- [`math.linear\luminance`](../../docs/core_catalog/bindings/math.lm2#L25940)

  усредняет цветовые каналы в одно значение

  **Форма вызова [`glm_luminance`](../../docs/core_catalog/bindings/math.lm2#L25940):**

  ```lm2
  math.linear\cglm\luminance(input_rgb)
  ```

  <a id="worked-capi_16b5adbc4650f446"></a>
  **Пример на LMX · `glm_luminance`**

  Сравним яркость чистого зелёного цвета с половиной яркости белого. Компоненты rgb равны 0, 1 и 0.

  ```lm2
  brightness :float math.linear\cglm\luminance(rgb)
  bright :int (brightness > 0.5)
  ```

  Зелёный канал даёт около 0,715. Проверка вернёт единицу.

  **Реализация в заголовке:** [color.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=ru#line-21) · [LMX adapter: math.lm2:25934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25934)

  Источник: [color.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=ru#line-14) · [LMX adapter: math.lm2:25934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25934) · [color.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcolor.h&lang=ru#line-21) · [LMX adapter: math.lm2:25934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25934)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16b5adbc4650f446).

  <a id="reading-method-capi_16b5adbc4650f446"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L26902)

  усредняет цветовые каналы в одно значение

  **Форма вызова [`glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L26902):**

  ```lm2
  math.linear\cglm\glms_luminance(input_rgb)
  ```

  **Реализация в заголовке:** [color.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=ru#line-23) · [LMX adapter: math.lm2:26896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26896)

  Источник: [color.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=ru#line-16) · [LMX adapter: math.lm2:26896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26896) · [color.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcolor.h&lang=ru#line-23) · [LMX adapter: math.lm2:26896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26896)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1674b50997c9926).

  <a id="reading-method-capi_a1674b50997c9926"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="purpose-utilities"></a>
## Числовые преобразования и сравнения

| Аргументы | Назначение и использование |
| --- | --- |
| `rad`, `deg` | Угол в радианах либо градусах для перевода между этими единицами. |
| `a`, `b`, `val`, `x` | Скалярные значения для сравнения, округления и других числовых операций. |
| `from`, `to`, `current`, `minVal`, `maxVal`, `edge`, `value` | Границы интервала, текущее значение или порог выбранной операции. |
| `vector`, `matrix`, `quat`, `stream`, `ostream`, `width`, `decimals` | Объект и поток для печати; у Q16.16 `width` задаёт ширину поля, `decimals` — число десятичных знаков. |

- [`math.linear\arch_print`](../../docs/core_catalog/bindings/math.lm2#L8605)

  печатает текущий путь SIMD в целом

  **Форма вызова [`glm_arch_print`](../../docs/core_catalog/bindings/math.lm2#L8605):**

  ```lm2
  math.linear\cglm\arch_print(input_ostream)
  ```

  **Реализация в заголовке:** [io.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-82) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8600)

  Источник: [io.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-75) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8600) · [io.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-82) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8600)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4369e74c7573a9c1).

  <a id="reading-method-capi_4369e74c7573a9c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L8611)

  печатает текущий путь SIMD в целом

  **Форма вызова [`glm_arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L8611):**

  ```lm2
  math.linear\cglm\arch_print_name(input_ostream)
  ```

  **Реализация в заголовке:** [io.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-112) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8600)

  Источник: [io.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-105) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8600) · [io.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-112) · [LMX adapter: math.lm2:8600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8600)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ea3957ebcddba47).

  <a id="reading-method-capi_7ea3957ebcddba47"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\clamp`](../../docs/core_catalog/bindings/math.lm2#L9725)

  зафиксировать число между минимумом и максимумом

  **Форма вызова [`glm_clamp`](../../docs/core_catalog/bindings/math.lm2#L9725):**

  ```lm2
  math.linear\cglm\clamp(input_val input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [util.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-191) · [LMX adapter: math.lm2:9717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9717)

  Источник: [util.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-182) · [LMX adapter: math.lm2:9717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9717) · [util.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-191) · [LMX adapter: math.lm2:9717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9717)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b9c75118d6b4929).

  <a id="reading-method-capi_6b9c75118d6b4929"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L9707)

  закрепить число до нуля и единицы

  **Форма вызова [`glm_clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L9707):**

  ```lm2
  math.linear\cglm\clamp_zo(input_val)
  ```

  **Реализация в заголовке:** [util.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-202) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9701)

  Источник: [util.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-195) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9701) · [util.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-202) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9701)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb5cb30a5258e6fa).

  <a id="reading-method-capi_eb5cb30a5258e6fa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\deg`](../../docs/core_catalog/bindings/math.lm2#L9283)

  перевести радианы в градусы

  **Форма вызова [`glm_deg`](../../docs/core_catalog/bindings/math.lm2#L9283):**

  ```lm2
  math.linear\cglm\deg(input_rad)
  ```

  **Реализация в заголовке:** [util.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-85) · [LMX adapter: math.lm2:9277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9277)

  Источник: [util.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-78) · [LMX adapter: math.lm2:9277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9277) · [util.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-85) · [LMX adapter: math.lm2:9277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa2c1a7627ff263c).

  <a id="reading-method-capi_aa2c1a7627ff263c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\eq`](../../docs/core_catalog/bindings/math.lm2#L8830)

  проверьте, равны ли два float с помощью EPSILON

  **Форма вызова [`glm_eq`](../../docs/core_catalog/bindings/math.lm2#L8830):**

  ```lm2
  math.linear\cglm\eq(input_a input_b)
  ```

  **Реализация в заголовке:** [util.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-323) · [LMX adapter: math.lm2:8823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8823)

  Источник: [util.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-315) · [LMX adapter: math.lm2:8823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8823) · [util.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-323) · [LMX adapter: math.lm2:8823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8823)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ea397df27d00e438).

  <a id="reading-method-capi_ea397df27d00e438"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\imax`](../../docs/core_catalog/bindings/math.lm2#L9825)

  найти максимум из заданных двух значений

  **Результат:** наибольшее из двух значений

  **Форма вызова [`glm_imax`](../../docs/core_catalog/bindings/math.lm2#L9825):**

  ```lm2
  math.linear\cglm\imax(input_a input_b)
  ```

  **Реализация в заголовке:** [util.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-176) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9817)

  Источник: [util.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-166) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9817) · [util.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-176) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9817)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3041c9f6ae823a45).

  <a id="reading-method-capi_3041c9f6ae823a45"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\imin`](../../docs/core_catalog/bindings/math.lm2#L9833)

  найти минимум из заданных двух значений

  **Результат:** наименьшее из двух значений

  **Форма вызова [`glm_imin`](../../docs/core_catalog/bindings/math.lm2#L9833):**

  ```lm2
  math.linear\cglm\imin(input_a input_b)
  ```

  **Реализация в заголовке:** [util.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-160) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9817)

  Источник: [util.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-150) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9817) · [util.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-160) · [LMX adapter: math.lm2:9817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9817)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c08bf4a226025e09).

  <a id="reading-method-capi_c08bf4a226025e09"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\make_deg`](../../docs/core_catalog/bindings/math.lm2#L23998)

  преобразовать существующие радианы в градусы. это переопределит значение радиан

  **Форма вызова [`glm_make_deg`](../../docs/core_catalog/bindings/math.lm2#L23998):**

  ```lm2
  math.linear\cglm\make_deg(input_rad)
  ```

  **Реализация в заголовке:** [util.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-107) · [LMX adapter: math.lm2:23993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23993)

  Источник: [util.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-100) · [LMX adapter: math.lm2:23993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23993) · [util.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-107) · [LMX adapter: math.lm2:23993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23993)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1e365e07fc78c2c1).

  <a id="reading-method-capi_1e365e07fc78c2c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\make_rad`](../../docs/core_catalog/bindings/math.lm2#L23989)

  преобразовать существующие степени в радианы. это переопределит значение градусов

  **Форма вызова [`glm_make_rad`](../../docs/core_catalog/bindings/math.lm2#L23989):**

  ```lm2
  math.linear\cglm\make_rad(input_deg)
  ```

  **Реализация в заголовке:** [util.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-96) · [LMX adapter: math.lm2:23984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23984)

  Источник: [util.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-89) · [LMX adapter: math.lm2:23984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23984) · [util.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-96) · [LMX adapter: math.lm2:23984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23984)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d35a809b957ef7b7).

  <a id="reading-method-capi_d35a809b957ef7b7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\max`](../../docs/core_catalog/bindings/math.lm2#L8812)

  найти максимум из заданных двух значений

  **Форма вызова [`glm_max`](../../docs/core_catalog/bindings/math.lm2#L8812):**

  ```lm2
  math.linear\cglm\max(input_a input_b)
  ```

  **Реализация в заголовке:** [util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-144) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8805)

  Источник: [util.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-136) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8805) · [util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-144) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8805)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4655a1a723e649f8).

  <a id="reading-method-capi_4655a1a723e649f8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\min`](../../docs/core_catalog/bindings/math.lm2#L8819)

  найти минимум из заданных двух значений

  **Форма вызова [`glm_min`](../../docs/core_catalog/bindings/math.lm2#L8819):**

  ```lm2
  math.linear\cglm\min(input_a input_b)
  ```

  **Реализация в заголовке:** [util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-130) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8805)

  Источник: [util.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-122) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8805) · [util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-130) · [LMX adapter: math.lm2:8805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8805)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba1f1e5c7bb04976).

  <a id="reading-method-capi_ba1f1e5c7bb04976"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\percent`](../../docs/core_catalog/bindings/math.lm2#L9081)

  процент текущего значения между начальным и конечным значением

  **Форма вызова [`glm_percent`](../../docs/core_catalog/bindings/math.lm2#L9081):**

  ```lm2
  math.linear\cglm\percent(input_from input_to input_current)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возможно, дробь могла бы быть альтернативным названием.

  </details>

  **Реализация в заголовке:** [util.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-338) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9073)

  Источник: [util.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-327) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9073) · [util.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-338) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9073)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db998023a8d4af9b).

  <a id="reading-method-capi_db998023a8d4af9b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\percentc`](../../docs/core_catalog/bindings/math.lm2#L9089)

  фиксированный процент текущего значения между начальным и конечным значением

  **Форма вызова [`glm_percentc`](../../docs/core_catalog/bindings/math.lm2#L9089):**

  ```lm2
  math.linear\cglm\percentc(input_from input_to input_current)
  ```

  **Реализация в заголовке:** [util.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-356) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9073)

  Источник: [util.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-347) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9073) · [util.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-356) · [LMX adapter: math.lm2:9073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9073)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3c8f7775dde7b04).

  <a id="reading-method-capi_b3c8f7775dde7b04"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

  <a id="scenario-cglm-bounded-progress"></a>
  **Шкала прогресса с ограниченными краями**

  Рабочий интервал датчика — от 20 до 80. Показания 10, 35 и 90 переведём в долю заполнения шкалы. percentc ограничивает её диапазоном от нуля до единицы, а lerpc переводит долю в длину полосы от 0 до 200 пикселей.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  CglmBoundedProgress:
      return: int
      run:
          [3]float:
              readings := [10.0, 35.0, 90.0]
              expected := [0.0, 50.0, 200.0]
          i :int 0
          while: i < 3
              float:
                  fraction := math.linear\percentc(20.0 80.0 readings[i])
                  pixels := math.linear\lerpc(0.0 200.0 fraction)
              standard.assert(pixels = expected[i])
              i := i + 1
          standard.puts("progress bars = 0, 50, 200 pixels")
          return: 0
  ```

  Получаются доли 0, 0,25 и 1; соответствующие длины — 0, 50 и 200 пикселей. Выход за рабочий интервал не выводит индикатор за его границы.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-bounded-progress.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-bounded-progress.lm3&lang=ru&ref=main#line-1)

- [`math.linear\pow2`](../../docs/core_catalog/bindings/math.lm2#L9772)

  умножает заданный parameter на самого себя = x * x или powf(x, 2)

  **Форма вызова [`glm_pow2`](../../docs/core_catalog/bindings/math.lm2#L9772):**

  ```lm2
  math.linear\cglm\pow2(input_x)
  ```

  **Реализация в заголовке:** [util.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-118) · [LMX adapter: math.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9766)

  Источник: [util.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-111) · [LMX adapter: math.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9766) · [util.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-118) · [LMX adapter: math.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9766)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79a6696ba8eccf8f).

  <a id="reading-method-capi_79a6696ba8eccf8f"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`math.linear\rad`](../../docs/core_catalog/bindings/math.lm2#L8991)

  перевести градусы в радианы

  **Форма вызова [`glm_rad`](../../docs/core_catalog/bindings/math.lm2#L8991):**

  ```lm2
  math.linear\cglm\rad(input_deg)
  ```

  **Реализация в заголовке:** [util.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-74) · [LMX adapter: math.lm2:8985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8985)

  Источник: [util.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-67) · [LMX adapter: math.lm2:8985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8985) · [util.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-74) · [LMX adapter: math.lm2:8985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8985)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c92b1e964bf1b08f).

  <a id="reading-method-capi_c92b1e964bf1b08f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\sign`](../../docs/core_catalog/bindings/math.lm2#L9843)

  получить знак битового integer 32 как +1, -1, 0

  **Форма вызова [`glm_sign`](../../docs/core_catalog/bindings/math.lm2#L9843):**

  ```lm2
  math.linear\cglm\sign(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Важно: он возвращает 0 для нулевого ввода.

  </details>

  **Реализация в заголовке:** [util.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-50) · [LMX adapter: math.lm2:9837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9837)

  Источник: [util.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-41) · [LMX adapter: math.lm2:9837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9837) · [util.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-50) · [LMX adapter: math.lm2:9837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9837)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6a42943e1541c55).

  <a id="reading-method-capi_e6a42943e1541c55"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\signf`](../../docs/core_catalog/bindings/math.lm2#L9713)

  получить знак bit 32 float как +1, -1, 0

  **Форма вызова [`glm_signf`](../../docs/core_catalog/bindings/math.lm2#L9713):**

  ```lm2
  math.linear\cglm\signf(input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Важно: он возвращает 0 для ввода нуля/NaN.

  </details>

  **Реализация в заголовке:** [util.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-63) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9701)

  Источник: [util.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-54) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9701) · [util.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-63) · [LMX adapter: math.lm2:9701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9701)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f804af333bd69550).

  <a id="reading-method-capi_f804af333bd69550"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\step`](../../docs/core_catalog/bindings/math.lm2#L9015)

  пороговая function

  **Результат:** возвращает 0.0, если x < ребро, иначе 1.0

  **Форма вызова [`glm_step`](../../docs/core_catalog/bindings/math.lm2#L9015):**

  ```lm2
  math.linear\cglm\step(input_edge input_x)
  ```

  <a id="worked-capi_6e36f5d7584ee4b2"></a>
  **Пример на LMX · `glm_step`**

  Сравним уровень сигнала с порогом 0,6.

  ```lm2
  float:
      threshold := 0.6
      level := 0.8
      high := math.linear\cglm\step(threshold level)
  ```

  Сигнал выше порога, поэтому `high` равен 1.

  **Реализация в заголовке:** [util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-245) · [LMX adapter: math.lm2:9007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9007)

  Источник: [util.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-236) · [LMX adapter: math.lm2:9007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9007) · [util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-245) · [LMX adapter: math.lm2:9007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9007)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e36f5d7584ee4b2).

  <a id="reading-method-capi_6e36f5d7584ee4b2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\swapf`](../../docs/core_catalog/bindings/math.lm2#L9799)

  поменять местами два значения float

  **Форма вызова [`glm_swapf`](../../docs/core_catalog/bindings/math.lm2#L9799):**

  ```lm2
  math.linear\cglm\swapf(input_a input_b)
  ```

  **Реализация в заголовке:** [util.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-368) · [LMX adapter: math.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9793)

  Источник: [util.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-360) · [LMX adapter: math.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9793) · [util.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-368) · [LMX adapter: math.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9793)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_271834d97495eeef).

  <a id="reading-method-capi_271834d97495eeef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L32333)

  Все function print_*() имеют интерфейс, аналогичный fprintf().

  **Форма вызова [`print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L32333):**

  ```lm2
  math.linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
  ```

  **Реализация C:** [fixstring.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-4)

  Источник: [fixstring.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-13) · [LMX adapter: math.lm2:32323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32323) · [fixstring.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-15) · [LMX adapter: math.lm2:32323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32323)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_53fa2f5972d1b2e0).

  <a id="reading-method-capi_53fa2f5972d1b2e0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\print_mf16`](../../docs/core_catalog/bindings/math.lm2#L32344)

  **Форма вызова [`print_mf16`](../../docs/core_catalog/bindings/math.lm2#L32344):**

  ```lm2
  math.linear\libfixmatrix\print_mf16(input_stream input_matrix)
  ```

  **Реализация C:** [fixstring.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-20)

  Источник: [fixstring.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-16) · [LMX adapter: math.lm2:32338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32338)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_a489ae06ca7ad3c9).

  <a id="reading-method-capi_a489ae06ca7ad3c9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\print_qf16`](../../docs/core_catalog/bindings/math.lm2#L32355)

  **Форма вызова [`print_qf16`](../../docs/core_catalog/bindings/math.lm2#L32355):**

  ```lm2
  math.linear\libfixmatrix\print_qf16(input_stream input_quat)
  ```

  **Реализация C:** [fixstring.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-40)

  Источник: [fixstring.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-17) · [LMX adapter: math.lm2:32349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32349)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_2025b4c3e6e2cbd4).

  <a id="reading-method-capi_2025b4c3e6e2cbd4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\print_v2d`](../../docs/core_catalog/bindings/math.lm2#L32366)

  **Форма вызова [`print_v2d`](../../docs/core_catalog/bindings/math.lm2#L32366):**

  ```lm2
  math.linear\libfixmatrix\print_v2d(input_stream input_vector)
  ```

  **Реализация C:** [fixstring.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-63)

  Источник: [fixstring.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-19) · [LMX adapter: math.lm2:32360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32360)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_c621a06c648f2082).

  <a id="reading-method-capi_c621a06c648f2082"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\print_v3d`](../../docs/core_catalog/bindings/math.lm2#L32377)

  **Форма вызова [`print_v3d`](../../docs/core_catalog/bindings/math.lm2#L32377):**

  ```lm2
  math.linear\libfixmatrix\print_v3d(input_stream input_vector)
  ```

  **Реализация C:** [fixstring.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=ru#line-52)

  Источник: [fixstring.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=ru#line-18) · [LMX adapter: math.lm2:32371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_e8fd47bd9eae80d1).

  <a id="reading-method-capi_e8fd47bd9eae80d1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
