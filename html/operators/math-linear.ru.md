# Линейная алгебра

Линейная алгебра — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Именованные матричные методы работают с матрицей целиком. В адаптерах векторов и матриц размер, тип элементов и место результата заданы сигнатурой: `vec3` содержит три `float`, `ivec3` — три `int`, а `dest` указывает, куда записать результат.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Умножение матриц через `MatrixNativePrepared\liquidFloatMul`](../../docs/core_catalog/signatures/examples/usage.lm3#L46)

### Общая сигнатура подготовленного матричного вызова

Аргумент `request` содержит подготовленные нативные аргументы матричного умножения. Сигнатура `Prepared` описывает вызов, а указатель `@MatrixNativePrepared\liquidFloatMul` выбирает конкретный метод.

```lmx
PreparedSignatureExample:
    @BridgeData\CallRequest: request
    required: request
    return: @BridgeData\CallResult
    run:
        throws: BridgeLowerError
        @C99MatrixSignatures\Prepared: multiply @MatrixNativePrepared\liquidFloatMul
        return: multiply(request := request)
```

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

- [`math\linear\glm_luminance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24435) — Свести цветовые каналы к одному значению.
- [`math\linear\glms_luminance`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44739) — Свести цветовые каналы к одному значению.

<a id="purpose-utilities"></a>
## Числовые преобразования и сравнения

| Аргументы | Назначение и использование |
| --- | --- |
| `rad`, `deg` | Угол в радианах либо градусах для перевода между этими единицами. |
| `a`, `b`, `val`, `x` | Скалярные значения для сравнения, округления и других числовых операций. |
| `from`, `to`, `current`, `minVal`, `maxVal`, `edge`, `value` | Границы интервала, текущее значение или порог выбранной операции. |
| `vector`, `matrix`, `quat`, `stream`, `ostream`, `width`, `decimals` | Объект и поток для печати; у Q16.16 `width` задаёт ширину поля, `decimals` — число десятичных знаков. |

- [`math\linear\glm_arch_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21393) — Вывести текущий вариант SIMD.
- [`math\linear\glm_arch_print_name`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21405) — Вывести текущий вариант SIMD.
- [`math\linear\glm_clamp`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21433) — Ограничить число диапазоном от минимума до максимума.
- [`math\linear\glm_clamp_zo`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21447) — Ограничить число диапазоном `[0, 1]`.
- [`math\linear\glm_deg`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21531) — Преобразовать радианы в градусы.
- [`math\linear\glm_eq`](../../docs/core_catalog/bindings/extras_cglm.lm3#L21928) — Проверить равенство двух `float` с допуском `EPSILON`.
- [`math\linear\glm_imax`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22479) — Найти максимум двух значений.
- [`math\linear\glm_imin`](../../docs/core_catalog/bindings/extras_cglm.lm3#L22492) — Найти минимум двух значений.
- [`math\linear\glm_make_deg`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24447) — Преобразовать радианы в градусы, заменив исходное значение.
- [`math\linear\glm_make_rad`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24459) — Преобразовать градусы в радианы, заменив исходное значение.
- [`math\linear\glm_max`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25889) — Найти максимум двух значений.
- [`math\linear\glm_min`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25902) — Найти минимум двух значений.
- [`math\linear\glm_percent`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26398) — Определить процентное положение текущего значения между начальным и конечным.
- [`math\linear\glm_percentc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L26412) — Получить ограниченную диапазоном долю текущего значения между начальным и конечным.
- [`math\linear\glm_pow2`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27589) — Умножить параметр на себя: `x * x` или `powf(x, 2)`.
- [`math\linear\glm_rad`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28215) — Преобразовать градусы в радианы.
- [`math\linear\glm_sign`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28631) — Получить знак 32-битного целого: +1, -1 или 0.
- [`math\linear\glm_signf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28643) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\glm_step`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28817)
- [`math\linear\glm_swapf`](../../docs/core_catalog/bindings/extras_cglm.lm3#L28830) — Поменять местами два значения `float`.
- [`math\linear\print_fix16_t`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L725)
- [`math\linear\print_mf16`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L740)
- [`math\linear\print_qf16`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L753)
- [`math\linear\print_v2d`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L766)
- [`math\linear\print_v3d`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L779)

[Все группы операторов](../operators.ru.md)
