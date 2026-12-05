# Линейная алгебра

Линейная алгебра — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md)

Группа: `math\linear`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_cglm.lmx) |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx) |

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

- [`math\linear\glm_luminance`](../../docs/core_catalog/catalog/extras_cglm.lmx#L570) — Свести цветовые каналы к одному значению.
- [`math\linear\glms_luminance`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2250) — Свести цветовые каналы к одному значению.

<a id="purpose-utilities"></a>
## Числовые преобразования и сравнения

- [`math\linear\glm_arch_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L338) — Вывести текущий вариант SIMD.
- [`math\linear\glm_arch_print_name`](../../docs/core_catalog/catalog/extras_cglm.lmx#L340) — Вывести текущий вариант SIMD.
- [`math\linear\glm_clamp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L342) — Ограничить число диапазоном от минимума до максимума.
- [`math\linear\glm_clamp_zo`](../../docs/core_catalog/catalog/extras_cglm.lmx#L343) — Ограничить число диапазоном `[0, 1]`.
- [`math\linear\glm_deg`](../../docs/core_catalog/catalog/extras_cglm.lmx#L349) — Преобразовать радианы в градусы.
- [`math\linear\glm_eq`](../../docs/core_catalog/catalog/extras_cglm.lmx#L382) — Проверить равенство двух `float` с допуском `EPSILON`.
- [`math\linear\glm_imax`](../../docs/core_catalog/catalog/extras_cglm.lmx#L422) — Найти максимум двух значений.
- [`math\linear\glm_imin`](../../docs/core_catalog/catalog/extras_cglm.lmx#L423) — Найти минимум двух значений.
- [`math\linear\glm_make_deg`](../../docs/core_catalog/catalog/extras_cglm.lmx#L571) — Преобразовать радианы в градусы, заменив исходное значение.
- [`math\linear\glm_make_rad`](../../docs/core_catalog/catalog/extras_cglm.lmx#L572) — Преобразовать градусы в радианы, заменив исходное значение.
- [`math\linear\glm_max`](../../docs/core_catalog/catalog/extras_cglm.lmx#L720) — Найти максимум двух значений.
- [`math\linear\glm_min`](../../docs/core_catalog/catalog/extras_cglm.lmx#L721) — Найти минимум двух значений.
- [`math\linear\glm_percent`](../../docs/core_catalog/catalog/extras_cglm.lmx#L763) — Определить процентное положение текущего значения между начальным и конечным.
- [`math\linear\glm_percentc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L764) — Получить ограниченную диапазоном долю текущего значения между начальным и конечным.
- [`math\linear\glm_pow2`](../../docs/core_catalog/catalog/extras_cglm.lmx#L850) — Умножить параметр на себя: `x * x` или `powf(x, 2)`.
- [`math\linear\glm_rad`](../../docs/core_catalog/catalog/extras_cglm.lmx#L899) — Преобразовать градусы в радианы.
- [`math\linear\glm_sign`](../../docs/core_catalog/catalog/extras_cglm.lmx#L929) — Получить знак 32-битного целого: +1, -1 или 0.
- [`math\linear\glm_signf`](../../docs/core_catalog/catalog/extras_cglm.lmx#L930) — Получить знак 32-битного `float`: +1, -1 или 0.
- [`math\linear\glm_step`](../../docs/core_catalog/catalog/extras_cglm.lmx#L943)
- [`math\linear\glm_swapf`](../../docs/core_catalog/catalog/extras_cglm.lmx#L944) — Поменять местами два значения `float`.
- [`math\linear\print_fix16_t`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L60)
- [`math\linear\print_mf16`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L61)
- [`math\linear\print_qf16`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L62)
- [`math\linear\print_v2d`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L63)
- [`math\linear\print_v3d`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L64)

[Все группы операторов](../operators.ru.md)
