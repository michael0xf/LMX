# Линейная алгебра

Линейная алгебра — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Именованные матричные методы работают с матрицей целиком. В адаптерах векторов и матриц размер, тип элементов и место результата заданы сигнатурой: `vec3` содержит три `float`, `ivec3` — три `int`, а `dest` указывает, куда записать результат.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L7752) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L30890) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

## Матричные методы

Эти методы работают с матрицей целиком. Размеры, профили результатов и численные параметры описаны в матричных контрактах.

| Метод | Действие |
| --- | --- |
| `math\linear\inv(A)` | Обратная квадратная невырожденная матрица. |
| `math\linear\transpose(A)` | Транспонирование без комплексного сопряжения. |
| `math\linear\adjoint(A)` | Транспонирование с комплексным сопряжением. |
| `math\linear\det(A)` | Определитель квадратной матрицы. |
| `math\linear\slogdet(A)` | Знак или фаза определителя и логарифм его модуля: sign и logAbsDet. |
| `math\linear\trace(A)` | Сумма элементов главной диагонали. |
| `math\linear\rank(A)` | Алгебраический или численный ранг матрицы. |
| `math\linear\norm(A)` | Матричная норма; по умолчанию Frobenius. |
| `math\linear\cond(A)` | Число обусловленности; по умолчанию order := 2. |
| `math\linear\lu(A)` | LU-разложение с описанными профилем перестановками. |
| `math\linear\qr(A)` | QR-разложение. |
| `math\linear\cholesky(A)` | Разложение Cholesky положительно определённой матрицы. |
| `math\linear\eig(A)` | Собственные значения и выбранные собственные векторы. |
| `math\linear\svd(A)` | Сингулярное разложение. |
| `math\linear\schur(A)` | Разложение Schur. |
| `math\linear\pinv(A)` | Псевдообратная матрица. |
| `math\linear\nullspace(A)` | Базис ядра матрицы. |
| `math\linear\leastSquares(A, B)` | Решение задачи least squares. |
| `math\linear\kron(A, B)` | Произведение Kronecker. |
| `math\linear\exp(A)` | Матричная экспонента. |
| `math\linear\log(A)` | Матричный логарифм. |
| `math\linear\sqrt(A)` | Матричный квадратный корень. |
| `math\linear\sin(A)` | Матричный синус. |
| `math\linear\cos(A)` | Матричный косинус. |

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

- [`math\linear\luminance`](../../docs/core_catalog/bindings/math.lm2#L13016)

  усредняет цветовые каналы в одно значение

  **Форма вызова [`glm_luminance`](../../docs/core_catalog/bindings/math.lm2#L13016):**

  ```lm2
  math\linear\cglm\luminance(input_rgb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [color.h:14](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/color.h#L14) · [color.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/color.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16b5adbc4650f446).

- [`math\linear\glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L13964)

  усредняет цветовые каналы в одно значение

  **Форма вызова [`glms_luminance`](../../docs/core_catalog/bindings/math.lm2#L13964):**

  ```lm2
  math\linear\cglm\glms_luminance(input_rgb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [color.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/color.h#L16) · [color.h:23](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/color.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1674b50997c9926).

<a id="purpose-utilities"></a>
## Числовые преобразования и сравнения

| Аргументы | Назначение и использование |
| --- | --- |
| `rad`, `deg` | Угол в радианах либо градусах для перевода между этими единицами. |
| `a`, `b`, `val`, `x` | Скалярные значения для сравнения, округления и других числовых операций. |
| `from`, `to`, `current`, `minVal`, `maxVal`, `edge`, `value` | Границы интервала, текущее значение или порог выбранной операции. |
| `vector`, `matrix`, `quat`, `stream`, `ostream`, `width`, `decimals` | Объект и поток для печати; у Q16.16 `width` задаёт ширину поля, `decimals` — число десятичных знаков. |

- [`math\linear\arch_print`](../../docs/core_catalog/bindings/math.lm2#L9499)

  печатает текущий путь SIMD в целом

  **Форма вызова [`glm_arch_print`](../../docs/core_catalog/bindings/math.lm2#L9499):**

  ```lm2
  math\linear\cglm\arch_print(input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L75) · [io.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4369e74c7573a9c1).

- [`math\linear\arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L9505)

  печатает текущий путь SIMD в целом

  **Форма вызова [`glm_arch_print_name`](../../docs/core_catalog/bindings/math.lm2#L9505):**

  ```lm2
  math\linear\cglm\arch_print_name(input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L105) · [io.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ea3957ebcddba47).

- [`math\linear\clamp`](../../docs/core_catalog/bindings/math.lm2#L16673)

  зафиксировать число между минимумом и максимумом

  **Форма вызова [`glm_clamp`](../../docs/core_catalog/bindings/math.lm2#L16673):**

  ```lm2
  math\linear\cglm\clamp(input_val input_minVal input_maxVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L182) · [util.h:191](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b9c75118d6b4929).

- [`math\linear\clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L16653)

  закрепить число до нуля и единицы

  **Форма вызова [`glm_clamp_zo`](../../docs/core_catalog/bindings/math.lm2#L16653):**

  ```lm2
  math\linear\cglm\clamp_zo(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L195) · [util.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb5cb30a5258e6fa).

- [`math\linear\deg`](../../docs/core_catalog/bindings/math.lm2#L16224)

  перевести радианы в градусы

  **Форма вызова [`glm_deg`](../../docs/core_catalog/bindings/math.lm2#L16224):**

  ```lm2
  math\linear\cglm\deg(input_rad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L78) · [util.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa2c1a7627ff263c).

- [`math\linear\eq`](../../docs/core_catalog/bindings/math.lm2#L15748)

  проверьте, равны ли два float с помощью EPSILON

  **Форма вызова [`glm_eq`](../../docs/core_catalog/bindings/math.lm2#L15748):**

  ```lm2
  math\linear\cglm\eq(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:315](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L315) · [util.h:323](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ea397df27d00e438).

- [`math\linear\imax`](../../docs/core_catalog/bindings/math.lm2#L16749)

  найти максимум из заданных двух значений

  **Результат:** наибольшее из двух значений

  **Форма вызова [`glm_imax`](../../docs/core_catalog/bindings/math.lm2#L16749):**

  ```lm2
  math\linear\cglm\imax(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L166) · [util.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3041c9f6ae823a45).

- [`math\linear\imin`](../../docs/core_catalog/bindings/math.lm2#L16757)

  найти минимум из заданных двух значений

  **Результат:** наименьшее из двух значений

  **Форма вызова [`glm_imin`](../../docs/core_catalog/bindings/math.lm2#L16757):**

  ```lm2
  math\linear\cglm\imin(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L150) · [util.h:160](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c08bf4a226025e09).

- [`math\linear\make_deg`](../../docs/core_catalog/bindings/math.lm2#L27823)

  преобразовать существующие радианы в градусы. это переопределит значение радиан

  **Форма вызова [`glm_make_deg`](../../docs/core_catalog/bindings/math.lm2#L27823):**

  ```lm2
  math\linear\cglm\make_deg(input_rad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L100) · [util.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1e365e07fc78c2c1).

- [`math\linear\make_rad`](../../docs/core_catalog/bindings/math.lm2#L27814)

  преобразовать существующие степени в радианы. это переопределит значение градусов

  **Форма вызова [`glm_make_rad`](../../docs/core_catalog/bindings/math.lm2#L27814):**

  ```lm2
  math\linear\cglm\make_rad(input_deg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L89) · [util.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d35a809b957ef7b7).

- [`math\linear\max`](../../docs/core_catalog/bindings/math.lm2#L15729)

  найти максимум из заданных двух значений

  **Форма вызова [`glm_max`](../../docs/core_catalog/bindings/math.lm2#L15729):**

  ```lm2
  math\linear\cglm\max(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L136) · [util.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4655a1a723e649f8).

- [`math\linear\min`](../../docs/core_catalog/bindings/math.lm2#L15736)

  найти минимум из заданных двух значений

  **Форма вызова [`glm_min`](../../docs/core_catalog/bindings/math.lm2#L15736):**

  ```lm2
  math\linear\cglm\min(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L122) · [util.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba1f1e5c7bb04976).

- [`math\linear\percent`](../../docs/core_catalog/bindings/math.lm2#L16011)

  процент текущего значения между начальным и конечным значением

  **Форма вызова [`glm_percent`](../../docs/core_catalog/bindings/math.lm2#L16011):**

  ```lm2
  math\linear\cglm\percent(input_from input_to input_current)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:327](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L327) · [util.h:338](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db998023a8d4af9b).

- [`math\linear\percentc`](../../docs/core_catalog/bindings/math.lm2#L16019)

  фиксированный процент текущего значения между начальным и конечным значением

  **Форма вызова [`glm_percentc`](../../docs/core_catalog/bindings/math.lm2#L16019):**

  ```lm2
  math\linear\cglm\percentc(input_from input_to input_current)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:347](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L347) · [util.h:356](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3c8f7775dde7b04).

- [`math\linear\pow2`](../../docs/core_catalog/bindings/math.lm2#L16720)

  умножает заданный parameter на самого себя = x * x или powf(x, 2)

  **Форма вызова [`glm_pow2`](../../docs/core_catalog/bindings/math.lm2#L16720):**

  ```lm2
  math\linear\cglm\pow2(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L111) · [util.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79a6696ba8eccf8f).

- [`math\linear\rad`](../../docs/core_catalog/bindings/math.lm2#L15913)

  перевести градусы в радианы

  **Форма вызова [`glm_rad`](../../docs/core_catalog/bindings/math.lm2#L15913):**

  ```lm2
  math\linear\cglm\rad(input_deg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L67) · [util.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c92b1e964bf1b08f).

- [`math\linear\sign`](../../docs/core_catalog/bindings/math.lm2#L16767)

  получить знак битового integer 32 как +1, -1, 0

  **Форма вызова [`glm_sign`](../../docs/core_catalog/bindings/math.lm2#L16767):**

  ```lm2
  math\linear\cglm\sign(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L41) · [util.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6a42943e1541c55).

- [`math\linear\signf`](../../docs/core_catalog/bindings/math.lm2#L16659)

  получить знак bit 32 float как +1, -1, 0

  **Форма вызова [`glm_signf`](../../docs/core_catalog/bindings/math.lm2#L16659):**

  ```lm2
  math\linear\cglm\signf(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L54) · [util.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f804af333bd69550).

- [`math\linear\step`](../../docs/core_catalog/bindings/math.lm2#L15940)

  пороговая function

  **Результат:** возвращает 0.0, если x < ребро, иначе 1.0

  **Форма вызова [`glm_step`](../../docs/core_catalog/bindings/math.lm2#L15940):**

  ```lm2
  math\linear\cglm\step(input_edge input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:236](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L236) · [util.h:245](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e36f5d7584ee4b2).

- [`math\linear\swapf`](../../docs/core_catalog/bindings/math.lm2#L9517)

  поменять местами два значения float

  **Форма вызова [`glm_swapf`](../../docs/core_catalog/bindings/math.lm2#L9517):**

  ```lm2
  math\linear\cglm\swapf(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:360](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L360) · [util.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_271834d97495eeef).

- [`math\linear\print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L31026)

  Все function print_*() имеют интерфейс, аналогичный fprintf().

  **Форма вызова [`print_fix16_t`](../../docs/core_catalog/bindings/math.lm2#L31026):**

  ```lm2
  math\linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixstring.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L13) · [fixstring.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_53fa2f5972d1b2e0).

- [`math\linear\print_mf16`](../../docs/core_catalog/bindings/math.lm2#L31037)

  **Форма вызова [`print_mf16`](../../docs/core_catalog/bindings/math.lm2#L31037):**

  ```lm2
  math\linear\libfixmatrix\print_mf16(input_stream input_matrix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixstring.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_a489ae06ca7ad3c9).

- [`math\linear\print_qf16`](../../docs/core_catalog/bindings/math.lm2#L31048)

  **Форма вызова [`print_qf16`](../../docs/core_catalog/bindings/math.lm2#L31048):**

  ```lm2
  math\linear\libfixmatrix\print_qf16(input_stream input_quat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixstring.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_2025b4c3e6e2cbd4).

- [`math\linear\print_v2d`](../../docs/core_catalog/bindings/math.lm2#L31059)

  **Форма вызова [`print_v2d`](../../docs/core_catalog/bindings/math.lm2#L31059):**

  ```lm2
  math\linear\libfixmatrix\print_v2d(input_stream input_vector)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixstring.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_c621a06c648f2082).

- [`math\linear\print_v3d`](../../docs/core_catalog/bindings/math.lm2#L31070)

  **Форма вызова [`print_v3d`](../../docs/core_catalog/bindings/math.lm2#L31070):**

  ```lm2
  math\linear\libfixmatrix\print_v3d(input_stream input_vector)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixstring.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_e8fd47bd9eae80d1).

[Все группы операторов](../operators.ru.md)
