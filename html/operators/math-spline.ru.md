# Сплайны

[Все группы операторов](../operators.ru.md)

Группа: `math\spline`.

<a id="library-base-tinyspline"></a>
## tinyspline

Построение и вычисление B-сплайнов, операции с узлами и контрольными точками. Сплайны и результаты вычислений имеют явные операции init/free.

[Справка библиотеки](../../docs/core_catalog/bindings/base_tinyspline.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_tinyspline.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_tinyspline.lmx)

### Пример

Чтение степени подготовленного кубического сплайна.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_tinyspline\capi_b9568333041150bd(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `spline` | A successfully constructed tsBSpline with 4 control points, dimension 2, degree 3 and clamped knots. |

Условия примера:

- Construct the valid spline with ts\_bspline\_new and retain it through the query; free it with ts\_bspline\_free afterward.

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_tinyspline.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\spline\ts_arr_fill`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3086) | Fills the given array arr with val. `void TINYSPLINE_API ts_arr_fill ( tsReal * arr , size_t num , tsReal val )` |
| [`math\spline\ts_bspline_align`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2454) | Modifies the splines s1 and s2 such that they have same degree and number of control points/knots (without modifying the shape of s1 and s2). `tsError TINYSPLINE_API ts_bspline_align ( const tsBSpline * s1 , const tsBSpline * s2 , tsReal epsilon , tsBSpline * s1_out , tsBSpline * s2_out , tsStatus * status )` |
| [`math\spline\ts_bspline_bisect`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1873) | Tries to find a point P on spline such that: `tsError TINYSPLINE_API ts_bspline_bisect ( const tsBSpline * spline , tsReal value , tsReal epsilon , int persnickety , size_t index , int ascending , size_t max_iter , tsDeBoorNet * net , tsStatus * status )` |
| [`math\spline\ts_bspline_chord_lengths`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2037) | `tsError TINYSPLINE_API ts_bspline_chord_lengths ( const tsBSpline * spline , const tsReal * knots , size_t num , tsReal * lengths , tsStatus * status )` |
| [`math\spline\ts_bspline_compute_rmf`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1998) | Computes a sequence of three-dimensional frames (see ::tsFrame) for the spline spline. `tsError TINYSPLINE_API ts_bspline_compute_rmf ( const tsBSpline * spline , const tsReal * knots , size_t num , int has_first_normal , tsFrame * frames , tsStatus * status )` |
| [`math\spline\ts_bspline_control_point_at_ptr`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L850) | `tsError TINYSPLINE_API ts_bspline_control_point_at_ptr ( const tsBSpline * spline , size_t index , const tsReal * * ctrlp , tsStatus * status )` |
| [`math\spline\ts_bspline_control_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L823) | `tsError TINYSPLINE_API ts_bspline_control_points ( const tsBSpline * spline , tsReal * * ctrlp , tsStatus * status )` |
| [`math\spline\ts_bspline_control_points_ptr`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L805) | `const tsReal TINYSPLINE_API * ts_bspline_control_points_ptr ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_copy`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1198) | Creates a deep copy of src and stores the copied data in dest. src and dest can be the same instance. `tsError TINYSPLINE_API ts_bspline_copy ( const tsBSpline * src , tsBSpline * dest , tsStatus * status )` |
| [`math\spline\ts_bspline_degree`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L729) | `size_t TINYSPLINE_API ts_bspline_degree ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_derive`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2228) | `tsError TINYSPLINE_API ts_bspline_derive ( const tsBSpline * spline , size_t n , tsReal epsilon , tsBSpline * deriv , tsStatus * status )` |
| [`math\spline\ts_bspline_dimension`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L753) | `size_t TINYSPLINE_API ts_bspline_dimension ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_domain`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1894) | `void TINYSPLINE_API ts_bspline_domain ( const tsBSpline * spline , tsReal * min , tsReal * max )` |
| [`math\spline\ts_bspline_elevate_degree`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2418) | Elevates the degree of spline by amount and stores the result in elevated. `tsError TINYSPLINE_API ts_bspline_elevate_degree ( const tsBSpline * spline , size_t amount , tsReal epsilon , tsBSpline * elevated , tsStatus * status )` |
| [`math\spline\ts_bspline_equidistant_knot_seq`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2119) | Short-cut function for ::ts\_chord\_lengths\_equidistant\_knot\_seq. `tsError TINYSPLINE_API ts_bspline_equidistant_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots , size_t num_samples , tsStatus * status )` |
| [`math\spline\ts_bspline_eval`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1741) | Evaluates spline at knot and stores the result (see ::tsDeBoorNet) in net. `tsError TINYSPLINE_API ts_bspline_eval ( const tsBSpline * spline , tsReal knot , tsDeBoorNet * net , tsStatus * status )` |
| [`math\spline\ts_bspline_eval_all`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1777) | `tsError TINYSPLINE_API ts_bspline_eval_all ( const tsBSpline * spline , const tsReal * knots , size_t num , tsReal * * points , tsStatus * status )` |
| [`math\spline\ts_bspline_free`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1225) | Releases the data of spline. `void TINYSPLINE_API ts_bspline_free ( tsBSpline * spline )` |
| [`math\spline\ts_bspline_init`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1096) | Creates a new spline whose data points to NULL. `tsBSpline TINYSPLINE_API ts_bspline_init ( void )` |
| [`math\spline\ts_bspline_insert_knot`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2264) | Inserts knot num times into the knot vector of spline. `tsError TINYSPLINE_API ts_bspline_insert_knot ( const tsBSpline * spline , tsReal knot , size_t num , tsBSpline * result , size_t * k , tsStatus * status )` |
| [`math\spline\ts_bspline_interpolate_catmull_rom`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1702) | Interpolates a piecewise cubic spline by translating the given catmull-rom control points into a sequence of bezier curves. `tsError TINYSPLINE_API ts_bspline_interpolate_catmull_rom ( const tsReal * points , size_t num_points , size_t dimension , tsReal alpha , const tsReal * first , const tsReal * last , tsReal epsilon , tsBSpline * spline , tsStatus * status )` |
| [`math\spline\ts_bspline_interpolate_cubic_natural`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1645) | Interpolates a cubic spline with natural end conditions. `tsError TINYSPLINE_API ts_bspline_interpolate_cubic_natural ( const tsReal * points , size_t num_points , size_t dimension , tsBSpline * spline , tsStatus * status )` |
| [`math\spline\ts_bspline_is_closed`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1917) | Checks whether the distance of the endpoints of spline is less than or equal to epsilon for the first 'ts\_bspline\_degree - 1' derivatives (starting with the zeroth derivative). `tsError TINYSPLINE_API ts_bspline_is_closed ( const tsBSpline * spline , tsReal epsilon , int * closed , tsStatus * status )` |
| [`math\spline\ts_bspline_knot_at`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L977) | `tsError TINYSPLINE_API ts_bspline_knot_at ( const tsBSpline * spline , size_t index , tsReal * knot , tsStatus * status )` |
| [`math\spline\ts_bspline_knots`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L956) | `tsError TINYSPLINE_API ts_bspline_knots ( const tsBSpline * spline , tsReal * * knots , tsStatus * status )` |
| [`math\spline\ts_bspline_knots_ptr`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L938) | `const tsReal TINYSPLINE_API * ts_bspline_knots_ptr ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_len_control_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L764) | `size_t TINYSPLINE_API ts_bspline_len_control_points ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_load`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2629) | Loads spline from a JSON ASCII file. `tsError TINYSPLINE_API ts_bspline_load ( const char * path , tsBSpline * spline , tsStatus * status )` |
| [`math\spline\ts_bspline_morph`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2504) | `tsError TINYSPLINE_API ts_bspline_morph ( const tsBSpline * origin , const tsBSpline * target , tsReal t , tsReal epsilon , tsBSpline * out , tsStatus * status )` |
| [`math\spline\ts_bspline_move`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1214) | Moves the ownership of the data of src to dest. `void TINYSPLINE_API ts_bspline_move ( tsBSpline * src , tsBSpline * dest )` |
| [`math\spline\ts_bspline_new`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1126) | Creates a new spline and stores the result in spline. `tsError TINYSPLINE_API ts_bspline_new ( size_t num_control_points , size_t dimension , size_t degree , tsBSplineType type , tsBSpline * spline , tsStatus * status )` |
| [`math\spline\ts_bspline_new_with_control_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1170) | Creates a new spline with given control points (varargs) and stores the result in spline. `tsError TINYSPLINE_API ts_bspline_new_with_control_points ( size_t num_control_points , size_t dimension , size_t degree , tsBSplineType type , tsBSpline * spline , tsStatus * status , double first , ... )` |
| [`math\spline\ts_bspline_num_control_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L775) | `size_t TINYSPLINE_API ts_bspline_num_control_points ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_num_knots`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L908) | `size_t TINYSPLINE_API ts_bspline_num_knots ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_order`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L740) | `size_t TINYSPLINE_API ts_bspline_order ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_parse_json`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2572) | Parses json and stores the result in spline. `tsError TINYSPLINE_API ts_bspline_parse_json ( const char * json , tsBSpline * spline , tsStatus * status )` |
| [`math\spline\ts_bspline_sample`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1811) | Generates a sequence of num different knots, passes this sequence to ::ts\_bspline\_eval\_all, and stores the resultant points in points. `tsError TINYSPLINE_API ts_bspline_sample ( const tsBSpline * spline , size_t num , tsReal * * points , size_t * actual_num , tsStatus * status )` |
| [`math\spline\ts_bspline_save`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2593) | Saves spline as JSON ASCII file. `tsError TINYSPLINE_API ts_bspline_save ( const tsBSpline * spline , const char * path , tsStatus * status )` |
| [`math\spline\ts_bspline_set_control_point_at`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L894) | Sets the control point of spline at index. `tsError TINYSPLINE_API ts_bspline_set_control_point_at ( tsBSpline * spline , size_t index , const tsReal * ctrlp , tsStatus * status )` |
| [`math\spline\ts_bspline_set_control_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L870) | Sets the control points of spline. `tsError TINYSPLINE_API ts_bspline_set_control_points ( tsBSpline * spline , const tsReal * ctrlp , tsStatus * status )` |
| [`math\spline\ts_bspline_set_knot_at`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1061) | Sets the knot of spline at index. `tsError TINYSPLINE_API ts_bspline_set_knot_at ( tsBSpline * spline , size_t index , tsReal knot , tsStatus * status )` |
| [`math\spline\ts_bspline_set_knots`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1001) | Sets the knots of spline. `tsError TINYSPLINE_API ts_bspline_set_knots ( tsBSpline * spline , const tsReal * knots , tsStatus * status )` |
| [`math\spline\ts_bspline_set_knots_varargs`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1033) | Sets the knots of spline supplied as varargs. `tsError TINYSPLINE_API ts_bspline_set_knots_varargs ( tsBSpline * spline , tsStatus * status , tsReal knot0 , double knot1 , ... )` |
| [`math\spline\ts_bspline_sof_control_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L787) | `size_t TINYSPLINE_API ts_bspline_sof_control_points ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_sof_knots`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L920) | `size_t TINYSPLINE_API ts_bspline_sof_knots ( const tsBSpline * spline )` |
| [`math\spline\ts_bspline_split`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2294) | Splits spline at knot. `tsError TINYSPLINE_API ts_bspline_split ( const tsBSpline * spline , tsReal knot , tsBSpline * split , size_t * k , tsStatus * status )` |
| [`math\spline\ts_bspline_sub_spline`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2072) | Extracts a sub-spline from spline with respect to the given domain \[knot0, knot1\]. `tsError TINYSPLINE_API ts_bspline_sub_spline ( const tsBSpline * spline , tsReal knot0 , tsReal knot1 , tsBSpline * sub , tsStatus * status )` |
| [`math\spline\ts_bspline_tension`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2363) | Straightens the control points of spline according to beta (0 yields a line connecting the first and the last control point; 1 keeps the original shape). `tsError TINYSPLINE_API ts_bspline_tension ( const tsBSpline * spline , tsReal beta , tsBSpline * out , tsStatus * status )` |
| [`math\spline\ts_bspline_to_beziers`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2386) | Decomposes spline into a sequence of Bezier curves by splitting it at each internal knot. `tsError TINYSPLINE_API ts_bspline_to_beziers ( const tsBSpline * spline , tsBSpline * beziers , tsStatus * status )` |
| [`math\spline\ts_bspline_to_json`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2538) | Serializes spline to a null-terminated JSON string and stores the result in json. `tsError TINYSPLINE_API ts_bspline_to_json ( const tsBSpline * spline , char * * json , tsStatus * status )` |
| [`math\spline\ts_bspline_uniform_knot_seq`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2090) | Generates a sequence of num knots with uniform distribution. `void TINYSPLINE_API ts_bspline_uniform_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots )` |
| [`math\spline\ts_chord_lengths_equidistant_knot_seq`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3043) | Generates a sequence of num\_knot\_seq knots with equidistant distribution. `tsError TINYSPLINE_API ts_chord_lengths_equidistant_knot_seq ( const tsReal * knots , const tsReal * lengths , size_t num , size_t num_knot_seq , tsReal * knot_seq , tsStatus * status )` |
| [`math\spline\ts_chord_lengths_length_to_knot`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2972) | Maps len to a knot, k, such that ts\_bspline\_eval(..., k ...) yields a point whose length, with respect to knots\[0\], is close to len. `tsError ts_chord_lengths_length_to_knot ( const tsReal * knots , const tsReal * lengths , size_t num , tsReal len , tsReal * knot , tsStatus * status )` |
| [`math\spline\ts_chord_lengths_t_to_knot`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3009) | Same as ::ts\_chord\_lengths\_length\_to\_knot, except that this function takes a chord length parameter, t, with domain \[0, 1\] (clamped), which indicates the to be evaluated relative proportion of the total length (lengths\[num-1\]). `tsError TINYSPLINE_API ts_chord_lengths_t_to_knot ( const tsReal * knots , const tsReal * lengths , size_t num , tsReal t , tsReal * knot , tsStatus * status )` |
| [`math\spline\ts_deboornet_copy`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1562) | Creates a deep copy of src and stores the copied data in dest. src and dest can be the same instance. `tsError TINYSPLINE_API ts_deboornet_copy ( const tsDeBoorNet * src , tsDeBoorNet * dest , tsStatus * status )` |
| [`math\spline\ts_deboornet_dimension`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1368) | `size_t TINYSPLINE_API ts_deboornet_dimension ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_free`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1589) | Releases the data of net. `void TINYSPLINE_API ts_deboornet_free ( tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_index`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1330) | `size_t TINYSPLINE_API ts_deboornet_index ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_init`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1541) | Creates a new net whose data points to NULL. `tsDeBoorNet TINYSPLINE_API ts_deboornet_init ( void )` |
| [`math\spline\ts_deboornet_knot`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1319) | `tsReal TINYSPLINE_API ts_deboornet_knot ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_len_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1379) | `size_t TINYSPLINE_API ts_deboornet_len_points ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_len_result`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1449) | `size_t TINYSPLINE_API ts_deboornet_len_result ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_move`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1578) | Moves the ownership of the data of src to dest. `void TINYSPLINE_API ts_deboornet_move ( tsDeBoorNet * src , tsDeBoorNet * dest )` |
| [`math\spline\ts_deboornet_multiplicity`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1341) | `size_t TINYSPLINE_API ts_deboornet_multiplicity ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_num_insertions`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1354) | `size_t TINYSPLINE_API ts_deboornet_num_insertions ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_num_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1390) | `size_t TINYSPLINE_API ts_deboornet_num_points ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_num_result`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1461) | `size_t TINYSPLINE_API ts_deboornet_num_result ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1436) | `tsError TINYSPLINE_API ts_deboornet_points ( const tsDeBoorNet * net , tsReal * * points , tsStatus * status )` |
| [`math\spline\ts_deboornet_points_ptr`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1418) | `const tsReal TINYSPLINE_API * ts_deboornet_points_ptr ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_result`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1507) | `tsError TINYSPLINE_API ts_deboornet_result ( const tsDeBoorNet * net , tsReal * * result , tsStatus * status )` |
| [`math\spline\ts_deboornet_result_ptr`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1489) | `const tsReal TINYSPLINE_API * ts_deboornet_result_ptr ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_sof_points`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1402) | `size_t TINYSPLINE_API ts_deboornet_sof_points ( const tsDeBoorNet * net )` |
| [`math\spline\ts_deboornet_sof_result`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1473) | `size_t TINYSPLINE_API ts_deboornet_sof_result ( const tsDeBoorNet * net )` |
| [`math\spline\ts_distance`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3103) | `tsReal TINYSPLINE_API ts_distance ( const tsReal * x , const tsReal * y , size_t dim )` |
| [`math\spline\ts_knots_equal`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3072) | `int TINYSPLINE_API ts_knots_equal ( tsReal x , tsReal y )` |
| [`math\spline\ts_vec2_init`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2659) | Initializes vector out with x and y. `void TINYSPLINE_API ts_vec2_init ( tsReal * out , tsReal x , tsReal y )` |
| [`math\spline\ts_vec2_set`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2722) | Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 2). `void TINYSPLINE_API ts_vec2_set ( tsReal * out , const tsReal * x , size_t dim )` |
| [`math\spline\ts_vec3_cross`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2868) | Computes the cross product (also known as vector product or directed area product) of the vectors x and y. `void TINYSPLINE_API ts_vec3_cross ( const tsReal * x , const tsReal * y , tsReal * out )` |
| [`math\spline\ts_vec3_init`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2678) | Initializes vector out with x, y, and z. `void TINYSPLINE_API ts_vec3_init ( tsReal * out , tsReal x , tsReal y , tsReal z )` |
| [`math\spline\ts_vec3_set`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2742) | Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 3). `void TINYSPLINE_API ts_vec3_set ( tsReal * out , const tsReal * x , size_t dim )` |
| [`math\spline\ts_vec4_init`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2700) | Initializes vector out with x, y, z, and w. `void TINYSPLINE_API ts_vec4_init ( tsReal * out , tsReal x , tsReal y , tsReal z , tsReal w )` |
| [`math\spline\ts_vec4_set`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2762) | Copies the values of vector x (a vector with dimensionality dim) to vector out (a vector with dimensionality 4). `void TINYSPLINE_API ts_vec4_set ( tsReal * out , const tsReal * x , size_t dim )` |
| [`math\spline\ts_vec_add`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2780) | Adds vector y to vector x and stores the result in vector out. `void TINYSPLINE_API ts_vec_add ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )` |
| [`math\spline\ts_vec_angle`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2849) | Computes the angle in degrees between the vectors x and y. `tsReal TINYSPLINE_API ts_vec_angle ( const tsReal * x , const tsReal * y , tsReal * buf , size_t dim )` |
| [`math\spline\ts_vec_dot`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2821) | Computes the dot product (also known as scalar product) of the vectors x and y. `tsReal TINYSPLINE_API ts_vec_dot ( const tsReal * x , const tsReal * y , size_t dim )` |
| [`math\spline\ts_vec_mag`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2902) | Determines the length of vector x. `tsReal TINYSPLINE_API ts_vec_mag ( const tsReal * x , size_t dim )` |
| [`math\spline\ts_vec_mul`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2920) | Multiplies vector x with scalar val and stores the result in vector out. `void TINYSPLINE_API ts_vec_mul ( const tsReal * x , size_t dim , tsReal val , tsReal * out )` |
| [`math\spline\ts_vec_norm`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2887) | `void TINYSPLINE_API ts_vec_norm ( const tsReal * x , size_t dim , tsReal * out )` |
| [`math\spline\ts_vec_sub`](../../third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2800) | Subtracts vector y from vector x and stores the result in vector out. `void TINYSPLINE_API ts_vec_sub ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )` |

[Все группы операторов](../operators.ru.md)
