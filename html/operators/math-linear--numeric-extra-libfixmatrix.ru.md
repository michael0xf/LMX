# libfixmatrix

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

<a id="library-numeric-extra-libfixmatrix"></a>
## libfixmatrix

Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16.

[Справка библиотеки](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) · [Каталог операций](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx)

### Пример

Скалярное произведение векторов (1,2) и (3,4) даёт 11 в формате Q16.16.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libfixmatrix\capi_0200870c1a405c7c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | A live v2d with x=65536 and y=131072 in raw fix16\_t units. |
| `arg_b` | A live v2d with x=196608 and y=262144 in raw fix16\_t units. |

Условия примера:

- Both vectors are borrowed and are unchanged by v2d\_dot.

В проверке примера ожидается: `720896`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libfixmatrix/fixarray.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\fa16_dot`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixarray.h#L10) | `fix16_t fa16_dot ( const fix16_t * a , uint_fast8_t a_stride , const fix16_t * b , uint_fast8_t b_stride , uint_fast8_t n )` |
| [`math\linear\fa16_norm`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixarray.h#L15) | `fix16_t fa16_norm ( const fix16_t * a , uint_fast8_t a_stride , uint_fast8_t n )` |
| [`math\linear\fa16_unalias`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixarray.h#L19) | `void fa16_unalias ( void * dest , void * * a , void * * b , void * tmp , unsigned size )` |

#### `libfixmatrix/fixmatrix.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\mf16_add`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L81) | `void mf16_add ( mf16 * dest , const mf16 * a , const mf16 * b )` |
| [`math\linear\mf16_cholesky`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L139) | `void mf16_cholesky ( mf16 * dest , const mf16 * matrix )` |
| [`math\linear\mf16_div_s`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L91) | `void mf16_div_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )` |
| [`math\linear\mf16_fill`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L66) | `void mf16_fill ( mf16 * dest , fix16_t value )` |
| [`math\linear\mf16_fill_diagonal`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L69) | `void mf16_fill_diagonal ( mf16 * dest , fix16_t value )` |
| [`math\linear\mf16_invert_lt`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L152) | `void mf16_invert_lt ( mf16 * dest , const mf16 * matrix )` |
| [`math\linear\mf16_mul`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L72) | `void mf16_mul ( mf16 * dest , const mf16 * a , const mf16 * b )` |
| [`math\linear\mf16_mul_at`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L75) | `void mf16_mul_at ( mf16 * dest , const mf16 * at , const mf16 * b )` |
| [`math\linear\mf16_mul_bt`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L78) | `void mf16_mul_bt ( mf16 * dest , const mf16 * a , const mf16 * bt )` |
| [`math\linear\mf16_mul_s`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L90) | `void mf16_mul_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )` |
| [`math\linear\mf16_qr_decomposition`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L112) | `void mf16_qr_decomposition ( mf16 * q , mf16 * r , const mf16 * matrix , int reorthogonalize )` |
| [`math\linear\mf16_solve`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L123) | `void mf16_solve ( mf16 * dest , const mf16 * q , const mf16 * r , const mf16 * matrix )` |
| [`math\linear\mf16_sub`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L82) | `void mf16_sub ( mf16 * dest , const mf16 * a , const mf16 * b )` |
| [`math\linear\mf16_transpose`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixmatrix.h#L86) | `void mf16_transpose ( mf16 * dest , const mf16 * matrix )` |

#### `libfixmatrix/fixquat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\qf16_add`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L24) | `void qf16_add ( qf16 * dest , const qf16 * q , const qf16 * r )` |
| [`math\linear\qf16_avg`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L46) | `void qf16_avg ( qf16 * dest , const qf16 * q1 , const qf16 * q2 , fix16_t weight )` |
| [`math\linear\qf16_conj`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L18) | `void qf16_conj ( qf16 * dest , const qf16 * q )` |
| [`math\linear\qf16_div_s`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L30) | `void qf16_div_s ( qf16 * dest , const qf16 * q , fix16_t s )` |
| [`math\linear\qf16_dot`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L33) | `fix16_t qf16_dot ( const qf16 * q , const qf16 * r )` |
| [`math\linear\qf16_from_axis_angle`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L50) | `void qf16_from_axis_angle ( qf16 * dest , const v3d * axis , fix16_t angle )` |
| [`math\linear\qf16_from_v3d`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L58) | `static inline void qf16_from_v3d ( qf16 * q , const v3d * v , fix16_t a )` |
| [`math\linear\qf16_mul`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L21) | `void qf16_mul ( qf16 * dest , const qf16 * q , const qf16 * r )` |
| [`math\linear\qf16_mul_s`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L27) | `void qf16_mul_s ( qf16 * dest , const qf16 * q , fix16_t s )` |
| [`math\linear\qf16_norm`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L36) | `fix16_t qf16_norm ( const qf16 * q )` |
| [`math\linear\qf16_normalize`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L39) | `void qf16_normalize ( qf16 * dest , const qf16 * q )` |
| [`math\linear\qf16_pow`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L42) | `void qf16_pow ( qf16 * dest , const qf16 * q , fix16_t power )` |
| [`math\linear\qf16_rotate`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L56) | `void qf16_rotate ( v3d * dest , const qf16 * q , const v3d * v )` |
| [`math\linear\qf16_to_matrix`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L53) | `void qf16_to_matrix ( mf16 * dest , const qf16 * q )` |
| [`math\linear\qf16_to_v3d`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixquat.h#L66) | `static inline void qf16_to_v3d ( v3d * v , const qf16 * q )` |

#### `libfixmatrix/fixstring.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\print_fix16_t`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixstring.h#L15) | `void print_fix16_t ( FILE * stream , fix16_t value , uint_fast8_t width , uint_fast8_t decimals )` |
| [`math\linear\print_mf16`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixstring.h#L16) | `void print_mf16 ( FILE * stream , const mf16 * matrix )` |
| [`math\linear\print_qf16`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixstring.h#L17) | `void print_qf16 ( FILE * stream , const qf16 * quat )` |
| [`math\linear\print_v2d`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixstring.h#L19) | `void print_v2d ( FILE * stream , const v2d * vector )` |
| [`math\linear\print_v3d`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixstring.h#L18) | `void print_v3d ( FILE * stream , const v3d * vector )` |

#### `libfixmatrix/fixvector2d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\v2d_add`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector2d.h#L14) | `void v2d_add ( v2d * dest , const v2d * a , const v2d * b )` |
| [`math\linear\v2d_div_s`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector2d.h#L17) | `void v2d_div_s ( v2d * dest , const v2d * a , fix16_t b )` |
| [`math\linear\v2d_dot`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector2d.h#L24) | `fix16_t v2d_dot ( const v2d * a , const v2d * b )` |
| [`math\linear\v2d_mul_s`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector2d.h#L16) | `void v2d_mul_s ( v2d * dest , const v2d * a , fix16_t b )` |
| [`math\linear\v2d_norm`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector2d.h#L20) | `fix16_t v2d_norm ( const v2d * a )` |
| [`math\linear\v2d_normalize`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector2d.h#L21) | `void v2d_normalize ( v2d * dest , const v2d * a )` |
| [`math\linear\v2d_rotate`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector2d.h#L27) | `void v2d_rotate ( v2d * dest , const v2d * a , fix16_t angle )` |
| [`math\linear\v2d_sub`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector2d.h#L15) | `void v2d_sub ( v2d * dest , const v2d * a , const v2d * b )` |

#### `libfixmatrix/fixvector3d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\linear\v3d_add`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector3d.h#L15) | `void v3d_add ( v3d * dest , const v3d * a , const v3d * b )` |
| [`math\linear\v3d_cross`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector3d.h#L28) | `void v3d_cross ( v3d * dest , const v3d * a , const v3d * b )` |
| [`math\linear\v3d_div_s`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector3d.h#L18) | `void v3d_div_s ( v3d * dest , const v3d * a , fix16_t b )` |
| [`math\linear\v3d_dot`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector3d.h#L25) | `fix16_t v3d_dot ( const v3d * a , const v3d * b )` |
| [`math\linear\v3d_mul_s`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector3d.h#L17) | `void v3d_mul_s ( v3d * dest , const v3d * a , fix16_t b )` |
| [`math\linear\v3d_norm`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector3d.h#L21) | `fix16_t v3d_norm ( const v3d * a )` |
| [`math\linear\v3d_normalize`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector3d.h#L22) | `void v3d_normalize ( v3d * dest , const v3d * a )` |
| [`math\linear\v3d_sub`](../../third_party/lmx_c99_compact/vendor/libfixmatrix/fixvector3d.h#L16) | `void v3d_sub ( v3d * dest , const v3d * a , const v3d * b )` |

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
