# Линейная алгебра

[Все группы операторов](../operators.ru.md)

Группа: `math\linear`.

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

## Библиотеки и разделы

Перечни операций вынесены на следующие страницы; у всех имён сохраняется префикс этой группы.

| Раздел | Операций |
| --- | ---: |
| [linmath](math-linear--base-linmath.ru.md) | 64 |
| [cglm — cglm/aabb2d.h … cglm/call/clipspace/persp_lh_no.h](math-linear--extras-cglm--01.ru.md) | 240 |
| [cglm — cglm/call/clipspace/persp_lh_zo.h … cglm/call/mat2.h](math-linear--extras-cglm--02.ru.md) | 246 |
| [cglm — cglm/call/mat2x3.h … cglm/call/vec2.h](math-linear--extras-cglm--03.ru.md) | 203 |
| [cglm — cglm/call/vec3.h … cglm/clipspace/persp_lh_zo.h](math-linear--extras-cglm--04.ru.md) | 247 |
| [cglm — cglm/clipspace/persp_rh_no.h … cglm/ivec4.h](math-linear--extras-cglm--05.ru.md) | 250 |
| [cglm — cglm/mat2.h … cglm/struct/clipspace/ortho_lh_no.h](math-linear--extras-cglm--06.ru.md) | 248 |
| [cglm — cglm/struct/clipspace/ortho_lh_zo.h … cglm/struct/ivec3.h](math-linear--extras-cglm--07.ru.md) | 224 |
| [cglm — cglm/struct/ivec4.h … cglm/struct/vec2-ext.h](math-linear--extras-cglm--08.ru.md) | 211 |
| [cglm — cglm/struct/vec2.h … cglm/util.h](math-linear--extras-cglm--09.ru.md) | 230 |
| [cglm — cglm/vec2-ext.h … cglm/vec4.h](math-linear--extras-cglm--10.ru.md) | 234 |
| [libfixmatrix](math-linear--numeric-extra-libfixmatrix.ru.md) | 53 |

[Все группы операторов](../operators.ru.md)
