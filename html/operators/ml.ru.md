# Машинное обучение

[Все группы операторов](../operators.ru.md)

Группа: `ml`.

## Связанные группы

- [Векторные представления](ml-embedding.ru.md) — `ml\embedding`.
- [Операции NNabla](ml-nnabla.ru.md) — `ml\nnabla`.

## Библиотеки

- [genann](#library-genann-genann)
- [kann](#library-kann-kann)
- [afan_neural_network](#library-micro-mlp-afan-neural-network)
- [tinn](#library-micro-mlp-tinn)
- [nnom](#library-nnom-nnom)

<a id="library-genann-genann"></a>
## genann

genann реализует небольшие полносвязные нейронные сети с выбираемыми callbacks активации.

[Справка библиотеки](../../docs/core_catalog/bindings/genann_genann.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/genann_genann.lm3) · [Каталог операций](../../docs/core_catalog/catalog/genann_genann.lmx)

### Пример

Линейная активация точно сохраняет значение 3.25.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_genann_genann\capi_44616543c9845426(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ann` | Borrowed pointer to a live genann fixture. The linear activation ignores this argument; no ownership is transferred. |
| `a` | `3.25` — Activation input. |

В проверке примера ожидается: `3.25`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/genann_genann.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\genann_act_linear`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L101) | `double genann_act_linear ( const genann * ann , double a )` |
| [`ml\genann_act_relu`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L103) | `double genann_act_relu ( const genann * ann , double a )` |
| [`ml\genann_act_sigmoid`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L98) | `double genann_act_sigmoid ( const genann * ann , double a )` |
| [`ml\genann_act_sigmoid_cached`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L99) | `double genann_act_sigmoid_cached ( const genann * ann , double a )` |
| [`ml\genann_act_tanh`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L102) | `double genann_act_tanh ( const genann * ann , double a )` |
| [`ml\genann_act_threshold`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L100) | `double genann_act_threshold ( const genann * ann , double a )` |
| [`ml\genann_copy`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L83) | `genann * genann_copy ( genann const * ann )` |
| [`ml\genann_free`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L86) | `void genann_free ( genann * ann )` |
| [`ml\genann_init`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L74) | `genann * genann_init ( int inputs , int hidden_layers , int hidden , int outputs )` |
| [`ml\genann_init_sigmoid_lookup`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L97) | `void genann_init_sigmoid_lookup ( const genann * ann )` |
| [`ml\genann_randomize`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L80) | `void genann_randomize ( genann * ann )` |
| [`ml\genann_read`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L77) | `genann * genann_read ( FILE * in )` |
| [`ml\genann_run`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L89) | `double const * genann_run ( genann const * ann , double const * inputs )` |
| [`ml\genann_train`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L92) | `void genann_train ( genann const * ann , double const * inputs , double const * desired_outputs , double learning_rate )` |
| [`ml\genann_write`](../../third_party/lmx_c99_compact/vendor/genann/genann.h#L95) | `void genann_write ( genann const * ann , FILE * out )` |

<a id="library-kann-kann"></a>
## kann

Построение вычислительных графов нейронных сетей и автоматического дифференцирования с явными размерностями узлов.

[Справка библиотеки](../../docs/core_catalog/bindings/kann_kann.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/kann_kann.lm3) · [Каталог операций](../../docs/core_catalog/catalog/kann_kann.lmx)

### Пример

Подсчёт шести элементов узла формы [2,3].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_kann_kann\capi_7ad113e4ebee4519(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `p` | Live kad\_node\_t with n\_d=2 and d\[0\]=2,d\[1\]=3, created through the admitted node API or a validated native fixture. |

В проверке примера ожидается: `6`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/kann_kann.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `kann/kann.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\kann_RMSprop`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L201) | `void kann_RMSprop ( int n , float h0 , const float * h , float decay , const float * g , float * t , float * r )` |
| [`ml\kann_apply1`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L237) | `const float * kann_apply1 ( kann_t * a , float * x )` |
| [`ml\kann_apply1_to`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L236) | `const float * kann_apply1_to ( kann_t * a , float * x , int ext_flag , int ext_label )` |
| [`ml\kann_class_error`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L137) | `int kann_class_error ( const kann_t * ann , int * base )` |
| [`ml\kann_clone`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L95) | `kann_t * kann_clone ( kann_t * a , int batch_size )` |
| [`ml\kann_copy_mt`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L149) | Copy internal values back to a node `void kann_copy_mt ( kann_t * a , int mbs , int i )` |
| [`ml\kann_cost`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L133) | Compute the cost and optionally gradients `float kann_cost ( kann_t * a , int cost_label , int cal_grad )` |
| [`ml\kann_cost_fnn1`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L235) | `float kann_cost_fnn1 ( kann_t * a , int n , float * * x , float * * y )` |
| [`ml\kann_delete`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L96) | `void kann_delete ( kann_t * a )` |
| [`ml\kann_delete_unrolled`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L97) | `void kann_delete_unrolled ( kann_t * a )` |
| [`ml\kann_eval`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L135) | `int kann_eval ( kann_t * a , uint32_t ext_flag , int ext_label )` |
| [`ml\kann_eval_out`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L136) | `int kann_eval_out ( kann_t * a )` |
| [`ml\kann_feed_bind`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L122) | Bind float arrays to feed nodes `int kann_feed_bind ( kann_t * a , uint32_t ext_flag , int32_t ext_label , float * * x )` |
| [`ml\kann_feed_dim`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L171) | Get the size of a feed node, assuming mini-batch size 1 `int kann_feed_dim ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )` |
| [`ml\kann_find`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L160) | `int kann_find ( const kann_t * a , uint32_t ext_flag , int32_t ext_label )` |
| [`ml\kann_grad_clip`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L204) | `float kann_grad_clip ( float thres , int n , float * g )` |
| [`ml\kann_layer_conv1d`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L215) | `kad_node_t * kann_layer_conv1d ( kad_node_t * in , int n_flt , int k_size , int stride , int pad )` |
| [`ml\kann_layer_conv2d`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L214) | `kad_node_t * kann_layer_conv2d ( kad_node_t * in , int n_flt , int k_rows , int k_cols , int stride_r , int stride_c , int pad_r , int pad_c )` |
| [`ml\kann_layer_cost`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L216) | `kad_node_t * kann_layer_cost ( kad_node_t * t , int n_out , int cost_type )` |
| [`ml\kann_layer_dense`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L208) | `kad_node_t * kann_layer_dense ( kad_node_t * in , int n1 )` |
| [`ml\kann_layer_dense2`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L226) | `kad_node_t * kann_layer_dense2 ( int * offset , kad_node_p * par , kad_node_t * in , int n1 )` |
| [`ml\kann_layer_dropout`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L209) | `kad_node_t * kann_layer_dropout ( kad_node_t * t , float r )` |
| [`ml\kann_layer_dropout2`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L227) | `kad_node_t * kann_layer_dropout2 ( int * offset , kad_node_p * par , kad_node_t * t , float r )` |
| [`ml\kann_layer_gru`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L213) | `kad_node_t * kann_layer_gru ( kad_node_t * in , int n1 , int rnn_flag )` |
| [`ml\kann_layer_gru2`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L230) | `kad_node_t * kann_layer_gru2 ( int * offset , kad_node_t * * par , kad_node_t * in , kad_node_t * h0 , int rnn_flag )` |
| [`ml\kann_layer_input`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L207) | `kad_node_t * kann_layer_input ( int n1 )` |
| [`ml\kann_layer_layernorm`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L210) | `kad_node_t * kann_layer_layernorm ( kad_node_t * in )` |
| [`ml\kann_layer_layernorm2`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L228) | `kad_node_t * kann_layer_layernorm2 ( int * offset , kad_node_t * * par , kad_node_t * in )` |
| [`ml\kann_layer_lstm`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L212) | `kad_node_t * kann_layer_lstm ( kad_node_t * in , int n1 , int rnn_flag )` |
| [`ml\kann_layer_rnn`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L211) | `kad_node_t * kann_layer_rnn ( kad_node_t * in , int n1 , int rnn_flag )` |
| [`ml\kann_layer_rnn2`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L229) | `kad_node_t * kann_layer_rnn2 ( int * offset , kad_node_t * * par , kad_node_t * in , kad_node_t * h0 , int rnn_flag )` |
| [`ml\kann_load`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L243) | `kann_t * kann_load ( const char * fn )` |
| [`ml\kann_load_fp`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L242) | `kann_t * kann_load_fp ( FILE * fp )` |
| [`ml\kann_mt`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L110) | Enable/disable multi-threading (requiring pthread) `void kann_mt ( kann_t * ann , int n_threads , int max_batch_size )` |
| [`ml\kann_new`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L82) | Generate a network from a computational graph `kann_t * kann_new ( kad_node_t * cost , int n_rest , ... )` |
| [`ml\kann_new_bias`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L221) | `kad_node_t * kann_new_bias ( int n )` |
| [`ml\kann_new_leaf`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L218) | `kad_node_t * kann_new_leaf ( uint8_t flag , float x0_01 , int n_d , ... )` |
| [`ml\kann_new_leaf2`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L225) | `kad_node_t * kann_new_leaf2 ( int * offset , kad_node_p * par , uint8_t flag , float x0_01 , int n_d , ... )` |
| [`ml\kann_new_scalar`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L219) | `kad_node_t * kann_new_scalar ( uint8_t flag , float x )` |
| [`ml\kann_new_weight`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L220) | `kad_node_t * kann_new_weight ( int n_row , int n_col )` |
| [`ml\kann_new_weight_conv1d`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L223) | `kad_node_t * kann_new_weight_conv1d ( int n_out , int n_in , int kernel_len )` |
| [`ml\kann_new_weight_conv2d`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L222) | `kad_node_t * kann_new_weight_conv2d ( int n_out , int n_in , int k_row , int k_col )` |
| [`ml\kann_rnn_end`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L180) | `void kann_rnn_end ( kann_t * a )` |
| [`ml\kann_rnn_start`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L178) | Get an RNN ready for continuous feeding `void kann_rnn_start ( kann_t * a )` |
| [`ml\kann_save`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L241) | `void kann_save ( const char * fn , kann_t * ann )` |
| [`ml\kann_save_fp`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L240) | `void kann_save_fp ( FILE * fp , kann_t * ann )` |
| [`ml\kann_shuffle`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L203) | `void kann_shuffle ( int n , int * s )` |
| [`ml\kann_switch`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L188) | Switch between training and prediction networks (effective only when there are switch nodes) `void kann_switch ( kann_t * a , int is_train )` |
| [`ml\kann_train_fnn1`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L234) | `int kann_train_fnn1 ( kann_t * ann , float lr , int mini_size , int max_epoch , int max_drop_streak , float frac_val , int n , float * * _x , float * * _y )` |
| [`ml\kann_train_fnn1b`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L233) | `int kann_train_fnn1b ( kann_t * ann , float lr , int mini_size , int max_epoch , int min_epoch , int max_drop_streak , float frac_val , int n , float * * _x , float * * _y )` |
| [`ml\kann_unroll`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L92) | `kann_t * kann_unroll ( kann_t * a , ... )` |
| [`ml\kann_unroll_array`](../../third_party/lmx_c99_compact/vendor/kann/kann.h#L94) | `kann_t * kann_unroll_array ( kann_t * a , int * len )` |

#### `kann/kann_extra/kann_data.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\kann_data_free`](../../third_party/lmx_c99_compact/vendor/kann/kann_extra/kann_data.h#L16) | `void kann_data_free ( kann_data_t * d )` |
| [`ml\kann_data_read`](../../third_party/lmx_c99_compact/vendor/kann/kann_extra/kann_data.h#L15) | `kann_data_t * kann_data_read ( const char * fn )` |

#### `kann/kautodiff.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\kad_1minus`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L180) | `kad_node_t * kad_1minus ( kad_node_t * x )` |
| [`ml\kad_add`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L148) | `kad_node_t * kad_add ( kad_node_t * x , kad_node_t * y )` |
| [`ml\kad_avg`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L188) | `kad_node_t * kad_avg ( int n , kad_node_t * * x )` |
| [`ml\kad_avg1d`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L169) | `kad_node_t * kad_avg1d ( kad_node_t * x , int kernel_size , int stride , int pad )` |
| [`ml\kad_ce_bin`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L158) | `kad_node_t * kad_ce_bin ( kad_node_t * x , kad_node_t * y )` |
| [`ml\kad_ce_bin_neg`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L159) | `kad_node_t * kad_ce_bin_neg ( kad_node_t * x , kad_node_t * y )` |
| [`ml\kad_ce_multi`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L157) | `kad_node_t * kad_ce_multi ( kad_node_t * x , kad_node_t * y )` |
| [`ml\kad_ce_multi_weighted`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L160) | `kad_node_t * kad_ce_multi_weighted ( kad_node_t * pred , kad_node_t * truth , kad_node_t * weight )` |
| [`ml\kad_check_grad`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L224) | `void kad_check_grad ( int n , kad_node_t * * a , int from )` |
| [`ml\kad_clone`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L140) | `kad_node_t * * kad_clone ( int n , kad_node_t * * v , int batch_size )` |
| [`ml\kad_cmul`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L153) | `kad_node_t * kad_cmul ( kad_node_t * x , kad_node_t * y )` |
| [`ml\kad_compile`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L100) | `kad_node_t * * kad_compile ( int * n_node , int n_roots , ... )` |
| [`ml\kad_compile_array`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L98) | Compile/linearize a computational graph `kad_node_t * * kad_compile_array ( int * n_node , int n_roots , kad_node_t * * roots )` |
| [`ml\kad_concat`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L199) | `kad_node_t * kad_concat ( int axis , int n , ... )` |
| [`ml\kad_concat_array`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L200) | `kad_node_t * kad_concat_array ( int axis , int n , kad_node_t * * p )` |
| [`ml\kad_const`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L144) | `kad_node_t * kad_const ( float * x , int n_d , ... )` |
| [`ml\kad_conv1d`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L167) | `kad_node_t * kad_conv1d ( kad_node_t * x , kad_node_t * w , int stride , int pad )` |
| [`ml\kad_conv2d`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L165) | `kad_node_t * kad_conv2d ( kad_node_t * x , kad_node_t * w , int r_stride , int c_stride , int r_pad , int c_pad )` |
| [`ml\kad_delete`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L101) | `void kad_delete ( int n , kad_node_t * * a )` |
| [`ml\kad_drand`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L217) | `double kad_drand ( void * d )` |
| [`ml\kad_drand_normal`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L218) | `double kad_drand_normal ( void * d )` |
| [`ml\kad_dropout`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L171) | `kad_node_t * kad_dropout ( kad_node_t * x , kad_node_t * r )` |
| [`ml\kad_eval_at`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L113) | Compute the value at a node `const float * kad_eval_at ( int n , kad_node_t * * a , int from )` |
| [`ml\kad_eval_marked`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L115) | `void kad_eval_marked ( int n , kad_node_t * * a )` |
| [`ml\kad_exp`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L181) | `kad_node_t * kad_exp ( kad_node_t * x )` |
| [`ml\kad_feed`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L145) | `kad_node_t * kad_feed ( int n_d , ... )` |
| [`ml\kad_grad`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L125) | `void kad_grad ( int n , kad_node_t * * a , int from )` |
| [`ml\kad_len`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L239) | `static int kad_len ( const kad_node_t * p )` |
| [`ml\kad_load`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L211) | `kad_node_t * * kad_load ( FILE * fp , int * _n_node )` |
| [`ml\kad_log`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L182) | `kad_node_t * kad_log ( kad_node_t * x )` |
| [`ml\kad_matmul`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L152) | `kad_node_t * kad_matmul ( kad_node_t * x , kad_node_t * y )` |
| [`ml\kad_max`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L189) | `kad_node_t * kad_max ( int n , kad_node_t * * x )` |
| [`ml\kad_max1d`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L168) | `kad_node_t * kad_max1d ( kad_node_t * x , int kernel_size , int stride , int pad )` |
| [`ml\kad_max2d`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L166) | `kad_node_t * kad_max2d ( kad_node_t * x , int kernel_h , int kernel_w , int r_stride , int c_stride , int r_pad , int c_pad )` |
| [`ml\kad_mse`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L156) | `kad_node_t * kad_mse ( kad_node_t * x , kad_node_t * y )` |
| [`ml\kad_mul`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L150) | `kad_node_t * kad_mul ( kad_node_t * x , kad_node_t * y )` |
| [`ml\kad_n_pivots`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L138) | `int kad_n_pivots ( int n_v , kad_node_t * * v )` |
| [`ml\kad_print_graph`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L223) | `void kad_print_graph ( FILE * fp , int n , kad_node_t * * v )` |
| [`ml\kad_rand`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L216) | `uint64_t kad_rand ( void * d )` |
| [`ml\kad_reduce_mean`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L195) | `kad_node_t * kad_reduce_mean ( kad_node_t * x , int axis )` |
| [`ml\kad_reduce_sum`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L194) | `kad_node_t * kad_reduce_sum ( kad_node_t * x , int axis )` |
| [`ml\kad_relu`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L178) | `kad_node_t * kad_relu ( kad_node_t * x )` |
| [`ml\kad_reshape`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L201) | `kad_node_t * kad_reshape ( kad_node_t * x , int n_d , int * d )` |
| [`ml\kad_reverse`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L202) | `kad_node_t * kad_reverse ( kad_node_t * x , int axis )` |
| [`ml\kad_rng`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L214) | `void * kad_rng ( void )` |
| [`ml\kad_sample_normal`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L172) | `kad_node_t * kad_sample_normal ( kad_node_t * x )` |
| [`ml\kad_save`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L210) | `int kad_save ( FILE * fp , int n_node , kad_node_t * * node )` |
| [`ml\kad_saxpy`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L219) | `void kad_saxpy ( int n , float a , const float * x , float * y )` |
| [`ml\kad_select`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L191) | `kad_node_t * kad_select ( int n , kad_node_t * * x , int which )` |
| [`ml\kad_sigm`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L176) | `kad_node_t * kad_sigm ( kad_node_t * x )` |
| [`ml\kad_sin`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L183) | `kad_node_t * kad_sin ( kad_node_t * x )` |
| [`ml\kad_size_const`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L207) | `int kad_size_const ( int n , kad_node_t * const * v )` |
| [`ml\kad_size_var`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L206) | `int kad_size_var ( int n , kad_node_t * const * v )` |
| [`ml\kad_slice`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L198) | `kad_node_t * kad_slice ( kad_node_t * x , int axis , int start , int end )` |
| [`ml\kad_softmax`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L179) | `kad_node_t * kad_softmax ( kad_node_t * x )` |
| [`ml\kad_square`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L175) | `kad_node_t * kad_square ( kad_node_t * x )` |
| [`ml\kad_srand`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L215) | `void kad_srand ( void * d , uint64_t seed )` |
| [`ml\kad_stack`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L190) | `kad_node_t * kad_stack ( int n , kad_node_t * * x )` |
| [`ml\kad_stdnorm`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L185) | `kad_node_t * kad_stdnorm ( kad_node_t * x )` |
| [`ml\kad_sub`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L149) | `kad_node_t * kad_sub ( kad_node_t * x , kad_node_t * y )` |
| [`ml\kad_switch`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L203) | `kad_node_t * kad_switch ( int n , kad_node_t * * p )` |
| [`ml\kad_sync_dim`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L116) | `int kad_sync_dim ( int n , kad_node_t * * v , int batch_size )` |
| [`ml\kad_tanh`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L177) | `kad_node_t * kad_tanh ( kad_node_t * x )` |
| [`ml\kad_trap_fe`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L222) | `void kad_trap_fe ( void )` |
| [`ml\kad_unroll`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L137) | Unroll a recurrent computation graph `kad_node_t * * kad_unroll ( int n_v , kad_node_t * * v , int * new_n , int * len )` |
| [`ml\kad_var`](../../third_party/lmx_c99_compact/vendor/kann/kautodiff.h#L143) | `kad_node_t * kad_var ( float * x , float * g , int n_d , ... )` |

<a id="library-micro-mlp-afan-neural-network"></a>
## afan_neural_network

Построение и обучение полносвязных нейронных сетей. Скалярная функция ошибки вычисляет половину квадрата разности выходов.

[Справка библиотеки](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.lm3) · [Каталог операций](../../docs/core_catalog/catalog/micro_mlp_afan_neural_network.lmx)

### Пример

Для выходов 3 и 1 ошибка равна 2; для одинаковых выходов — нулю.

```lmx
Examples:
    usage:
        double: output 3.0
        double: expected_output 1.0
        return: double
        run:
            return: C99Direct_capi_c55981e6d1e00d43\invoke(output := output; expected_output := expected_output)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `output` | `3.0` — Actual output. |
| `expected_output` | `1.0` — Desired output. |

В проверке примера ожидается: `2.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\activation_function`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L52) | `double activation_function ( double x , ActivationFunction func )` |
| [`ml\activation_function_derivative`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L53) | `double activation_function_derivative ( double x , ActivationFunction func )` |
| [`ml\backward_propagation`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L51) | `void backward_propagation ( NeuralNetwork * network , double * expected_output , double learning_rate )` |
| [`ml\compute_error`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L56) | `double compute_error ( double output , double expected_output )` |
| [`ml\compute_loss`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L54) | `double compute_loss ( double * output , double * expected_output , int length , LossFunction loss_function )` |
| [`ml\compute_loss_derivative`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L55) | `double compute_loss_derivative ( double output , double expected_output , LossFunction loss_function )` |
| [`ml\create_network`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L47) | `NeuralNetwork * create_network ( int num_layers , const int * neurons_per_layer , ActivationFunction activation , LossFunction lossFunction )` |
| [`ml\forward_propagation`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L50) | `void forward_propagation ( NeuralNetwork * network , const double * input )` |
| [`ml\free_network`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L48) | `void free_network ( NeuralNetwork * network )` |
| [`ml\initialize_weights`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L49) | `void initialize_weights ( NeuralNetwork * network , double min , double max )` |
| [`ml\load_network`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L58) | `NeuralNetwork * load_network ( const char * filename )` |
| [`ml\save_network`](../../third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.h#L57) | `void save_network ( NeuralNetwork * network , const char * filename )` |

<a id="library-micro-mlp-tinn"></a>
## tinn

Обучение сети с одним скрытым слоем. Структура Tinn содержит указатели на изменяемые веса и буферы активаций.

[Справка библиотеки](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/micro_mlp_tinn.lm3) · [Каталог операций](../../docs/core_catalog/catalog/micro_mlp_tinn.lmx)

### Пример

Сеть 1-1-1 с нулевыми весами и смещениями предсказывает 0.5; для цели 0.5 ошибка нулевая.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_micro_mlp_tinn\capi_4fb2d4d5251fa733(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | By-value Tinn for nips=1,nhid=1,nops=1,nb=2,nw=2; live float buffers w=\[0,0\], x=w+1, b=\[0,0\], h=\[0\],o=\[0\]. The fixture admits the real pointer-containing struct layout. |
| `in` | Readable one-element float array \[0\]. |
| `tg` | Readable one-element float array \[0.5\]. |
| `rate` | `0.0` — Use zero learning rate so this check does not update weights. |

Условия примера:

- Initialize the fixture deterministically; xtbuild randomizes weights and biases, so an unmodified random network does not satisfy this test.
- By-value Tinn copies do not clone its backing arrays; retain and release their ownership once.

В проверке примера ожидается: `0.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\xtbuild`](../../third_party/lmx_c99_compact/vendor/tinn/Tinn.h#L32) | `Tinn xtbuild ( int nips , int nhid , int nops )` |
| [`ml\xtfree`](../../third_party/lmx_c99_compact/vendor/tinn/Tinn.h#L38) | `void xtfree ( Tinn )` |
| [`ml\xtload`](../../third_party/lmx_c99_compact/vendor/tinn/Tinn.h#L36) | `Tinn xtload ( const char * path )` |
| [`ml\xtpredict`](../../third_party/lmx_c99_compact/vendor/tinn/Tinn.h#L28) | `float * xtpredict ( Tinn , const float * in )` |
| [`ml\xtprint`](../../third_party/lmx_c99_compact/vendor/tinn/Tinn.h#L40) | `void xtprint ( const float * arr , const int size )` |
| [`ml\xtsave`](../../third_party/lmx_c99_compact/vendor/tinn/Tinn.h#L34) | `void xtsave ( Tinn , const char * path )` |
| [`ml\xttrain`](../../third_party/lmx_c99_compact/vendor/tinn/Tinn.h#L30) | `float xttrain ( Tinn , const float * in , const float * tg , float rate )` |

<a id="library-nnom-nnom"></a>
## nnom

Компактное исполнение нейронных сетей для встраиваемых систем. Трёхмерная форма хранит высоту, ширину и число каналов.

[Справка библиотеки](../../docs/core_catalog/bindings/nnom_nnom.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/nnom_nnom.lm3) · [Каталог операций](../../docs/core_catalog/catalog/nnom_nnom.lmx)

### Пример

Вычисление числа скалярных элементов при высоте 2, ширине 3 и четырёх каналах.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_nnom_nnom\capi_dc6db9b05e593795(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_s` | A live native nnom\_3d\_shape\_t with h=2, w=3, c=4, created with shape(2,3,4) or the equivalent admitted native initializer. |

Условия примера:

- All dimensions are small enough that their product fits size\_t.
- shape\_size borrows the shape and does not allocate a tensor.

В проверке примера ожидается: `24`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/nnom_nnom.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `nnom/inc/layers/nnom_activation.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Activation`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L73) | `nnom_layer_t * Activation ( nnom_activation_t * act )` |
| [`ml\AdvReLU`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L76) | `nnom_layer_t * AdvReLU ( float alpha , float max , float threshold )` |
| [`ml\LeakyReLU`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L75) | `nnom_layer_t * LeakyReLU ( float alpha )` |
| [`ml\ReLU`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L74) | `nnom_layer_t * ReLU ( void )` |
| [`ml\Sigmoid`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L77) | `nnom_layer_t * Sigmoid ( int32_t dec_bit )` |
| [`ml\TanH`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L78) | `nnom_layer_t * TanH ( int32_t dec_bit )` |
| [`ml\act_adv_relu`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L83) | `nnom_activation_t * act_adv_relu ( float negative_slope , float max , float threshold )` |
| [`ml\act_delete`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L66) | `void act_delete ( nnom_activation_t * act )` |
| [`ml\act_get_dec_bit`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L90) | `int32_t act_get_dec_bit ( nnom_activation_type_t type , int32_t dec_bit )` |
| [`ml\act_hard_sigmoid`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L87) | `nnom_activation_t * act_hard_sigmoid ( int32_t dec_bit )` |
| [`ml\act_hard_tanh`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L86) | `nnom_activation_t * act_hard_tanh ( int32_t dec_bit )` |
| [`ml\act_leaky_relu`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L82) | `nnom_activation_t * act_leaky_relu ( float alpha )` |
| [`ml\act_relu`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L81) | `nnom_activation_t * act_relu ( void )` |
| [`ml\act_sigmoid`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L85) | `nnom_activation_t * act_sigmoid ( int32_t dec_bit )` |
| [`ml\act_tanh`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L84) | `nnom_activation_t * act_tanh ( int32_t dec_bit )` |
| [`ml\act_tensor_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L69) | `nnom_status_t act_tensor_run ( nnom_activation_t * act , nnom_tensor_t * tensor )` |
| [`ml\activation_free`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L63) | `nnom_status_t activation_free ( nnom_layer_t * layer )` |
| [`ml\activation_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_activation.h#L62) | `nnom_status_t activation_run ( nnom_layer_t * layer )` |

#### `nnom/inc/layers/nnom_avgpool.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\AvgPool`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_avgpool.h#L40) | `nnom_layer_t * AvgPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )` |
| [`ml\avgpool_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_avgpool.h#L36) | `nnom_status_t avgpool_run ( nnom_layer_t * layer )` |
| [`ml\avgpool_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_avgpool.h#L39) | `nnom_layer_t * avgpool_s ( const nnom_pool_config_t * config )` |
| [`ml\avgpooling_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_avgpool.h#L35) | `nnom_status_t avgpooling_build ( nnom_layer_t * layer )` |

#### `nnom/inc/layers/nnom_baselayer.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\BaseLayer`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_baselayer.h#L37) | `nnom_layer_t * BaseLayer ( void )` |
| [`ml\baselayer_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_baselayer.h#L36) | `nnom_layer_t * baselayer_s ( const nnom_layer_config_t * config )` |
| [`ml\default_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_baselayer.h#L32) | `nnom_status_t default_build ( nnom_layer_t * layer )` |
| [`ml\default_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_baselayer.h#L33) | `nnom_status_t default_run ( nnom_layer_t * layer )` |

#### `nnom/inc/layers/nnom_concat.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Concat`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_concat.h#L48) | `nnom_layer_t * Concat ( int8_t axis )` |
| [`ml\concat_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_concat.h#L43) | `nnom_status_t concat_build ( nnom_layer_t * layer )` |
| [`ml\concat_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_concat.h#L44) | `nnom_status_t concat_run ( nnom_layer_t * layer )` |
| [`ml\concat_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_concat.h#L47) | `nnom_layer_t * concat_s ( const nnom_concat_config_t * config )` |

#### `nnom/inc/layers/nnom_conv2d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Conv2D`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d.h#L76) | `nnom_layer_t * Conv2D ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )` |
| [`ml\conv2d_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d.h#L68) | `nnom_status_t conv2d_build ( nnom_layer_t * layer )` |
| [`ml\conv2d_free`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d.h#L69) | `nnom_status_t conv2d_free ( nnom_layer_t * layer )` |
| [`ml\conv2d_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d.h#L67) | `nnom_status_t conv2d_run ( nnom_layer_t * layer )` |
| [`ml\conv2d_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d.h#L75) | `nnom_layer_t * conv2d_s ( const nnom_conv2d_config_t * config )` |
| [`ml\conv_output_length`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d.h#L72) | `uint32_t conv_output_length ( uint32_t input_length , uint32_t filter_size , nnom_padding_t padding , uint32_t stride , uint32_t dilation )` |

#### `nnom/inc/layers/nnom_conv2d_trans.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Conv2DTrans`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d_trans.h#L45) | `nnom_layer_t * Conv2DTrans ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )` |
| [`ml\conv2d_trans_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d_trans.h#L38) | `nnom_status_t conv2d_trans_build ( nnom_layer_t * layer )` |
| [`ml\conv2d_trans_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d_trans.h#L37) | `nnom_status_t conv2d_trans_run ( nnom_layer_t * layer )` |
| [`ml\conv2d_trans_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d_trans.h#L44) | `nnom_layer_t * conv2d_trans_s ( const nnom_conv2d_config_t * config )` |
| [`ml\conv_trans_output_length`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_conv2d_trans.h#L41) | `uint32_t conv_trans_output_length ( uint32_t input_length , uint32_t filter_size , nnom_padding_t padding , uint32_t stride , uint32_t dilation )` |

#### `nnom/inc/layers/nnom_cropping.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Cropping`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_cropping.h#L42) | `nnom_layer_t * Cropping ( nnom_border_t pad )` |
| [`ml\cropping_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_cropping.h#L37) | `nnom_status_t cropping_build ( nnom_layer_t * layer )` |
| [`ml\cropping_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_cropping.h#L38) | `nnom_status_t cropping_run ( nnom_layer_t * layer )` |
| [`ml\cropping_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_cropping.h#L41) | `nnom_layer_t * cropping_s ( const nnom_cropping_config_t * config )` |

#### `nnom/inc/layers/nnom_dense.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Dense`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_dense.h#L57) | `nnom_layer_t * Dense ( size_t output_unit , const nnom_weight_t * w , const nnom_bias_t * b )` |
| [`ml\dense_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_dense.h#L52) | `nnom_status_t dense_build ( nnom_layer_t * layer )` |
| [`ml\dense_free`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_dense.h#L51) | `nnom_status_t dense_free ( nnom_layer_t * layer )` |
| [`ml\dense_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_dense.h#L53) | `nnom_status_t dense_run ( nnom_layer_t * layer )` |
| [`ml\dense_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_dense.h#L56) | `nnom_layer_t * dense_s ( const nnom_dense_config_t * config )` |

#### `nnom/inc/layers/nnom_dw_conv2d.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\DW_Conv2D`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_dw_conv2d.h#L37) | `nnom_layer_t * DW_Conv2D ( uint32_t multiplier , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )` |
| [`ml\dw_conv2d_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_dw_conv2d.h#L32) | `nnom_status_t dw_conv2d_build ( nnom_layer_t * layer )` |
| [`ml\dw_conv2d_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_dw_conv2d.h#L33) | `nnom_status_t dw_conv2d_run ( nnom_layer_t * layer )` |
| [`ml\dw_conv2d_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_dw_conv2d.h#L36) | `nnom_layer_t * dw_conv2d_s ( const nnom_conv2d_config_t * config )` |

#### `nnom/inc/layers/nnom_flatten.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Flatten`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_flatten.h#L40) | `nnom_layer_t * Flatten ( void )` |
| [`ml\flatten_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_flatten.h#L35) | `nnom_status_t flatten_build ( nnom_layer_t * layer )` |
| [`ml\flatten_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_flatten.h#L36) | `nnom_status_t flatten_run ( nnom_layer_t * layer )` |
| [`ml\flatten_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_flatten.h#L39) | `nnom_layer_t * flatten_s ( const nnom_flatten_config_t * config )` |

#### `nnom/inc/layers/nnom_global_pool.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\GlobalAvgPool`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_global_pool.h#L46) | `nnom_layer_t * GlobalAvgPool ( void )` |
| [`ml\GlobalMaxPool`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_global_pool.h#L45) | `nnom_layer_t * GlobalMaxPool ( void )` |
| [`ml\GlobalSumPool`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_global_pool.h#L47) | `nnom_layer_t * GlobalSumPool ( void )` |
| [`ml\global_avgpool_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_global_pool.h#L42) | `nnom_layer_t * global_avgpool_s ( const nnom_global_pool_config_t * config )` |
| [`ml\global_maxpool_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_global_pool.h#L41) | `nnom_layer_t * global_maxpool_s ( const nnom_global_pool_config_t * config )` |
| [`ml\global_pool_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_global_pool.h#L38) | `nnom_status_t global_pool_build ( nnom_layer_t * layer )` |
| [`ml\global_sumpool_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_global_pool.h#L43) | `nnom_layer_t * global_sumpool_s ( const nnom_global_pool_config_t * config )` |

#### `nnom/inc/layers/nnom_gru_cell.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\gru_cell_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_gru_cell.h#L53) | `nnom_status_t gru_cell_build ( nnom_rnn_cell_t * cell )` |
| [`ml\gru_cell_free`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_gru_cell.h#L52) | `nnom_status_t gru_cell_free ( nnom_rnn_cell_t * cell )` |
| [`ml\gru_cell_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_gru_cell.h#L54) | `nnom_status_t gru_cell_run ( nnom_rnn_cell_t * cell )` |
| [`ml\gru_cell_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_gru_cell.h#L50) | `nnom_rnn_cell_t * gru_cell_s ( const nnom_gru_cell_config_t * config )` |

#### `nnom/inc/layers/nnom_input.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Input`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_input.h#L50) | `nnom_layer_t * Input ( nnom_3d_shape_t input_shape , void * p_buf )` |
| [`ml\input_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_input.h#L45) | `nnom_status_t input_build ( nnom_layer_t * layer )` |
| [`ml\input_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_input.h#L46) | `nnom_status_t input_run ( nnom_layer_t * layer )` |
| [`ml\input_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_input.h#L49) | `nnom_layer_t * input_s ( const nnom_io_config_t * config )` |

#### `nnom/inc/layers/nnom_lstm_cell.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\lstm_cell_free`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_lstm_cell.h#L56) | `nnom_status_t lstm_cell_free ( nnom_rnn_cell_t * cell )` |
| [`ml\lstm_cell_q7_q15_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_lstm_cell.h#L57) | `nnom_status_t lstm_cell_q7_q15_build ( nnom_rnn_cell_t * cell )` |
| [`ml\lstm_cell_q7_q15_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_lstm_cell.h#L58) | `nnom_status_t lstm_cell_q7_q15_run ( nnom_rnn_cell_t * cell )` |
| [`ml\lstm_cell_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_lstm_cell.h#L54) | `nnom_rnn_cell_t * lstm_cell_s ( const nnom_lstm_cell_config_t * config )` |

#### `nnom/inc/layers/nnom_matrix.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Add`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_matrix.h#L55) | `nnom_layer_t * Add ( int16_t oshift )` |
| [`ml\Mult`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_matrix.h#L57) | `nnom_layer_t * Mult ( int16_t oshift )` |
| [`ml\Sub`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_matrix.h#L56) | `nnom_layer_t * Sub ( int16_t oshift )` |
| [`ml\add_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_matrix.h#L47) | `nnom_status_t add_run ( nnom_layer_t * layer )` |
| [`ml\add_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_matrix.h#L52) | `nnom_layer_t * add_s ( const nnom_matrix_config_t * config )` |
| [`ml\mult_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_matrix.h#L49) | `nnom_status_t mult_run ( nnom_layer_t * layer )` |
| [`ml\mult_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_matrix.h#L54) | `nnom_layer_t * mult_s ( const nnom_matrix_config_t * config )` |
| [`ml\sub_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_matrix.h#L48) | `nnom_status_t sub_run ( nnom_layer_t * layer )` |
| [`ml\sub_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_matrix.h#L53) | `nnom_layer_t * sub_s ( const nnom_matrix_config_t * config )` |

#### `nnom/inc/layers/nnom_maxpool.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\MaxPool`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_maxpool.h#L57) | `nnom_layer_t * MaxPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )` |
| [`ml\maxpool_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_maxpool.h#L52) | `nnom_status_t maxpool_build ( nnom_layer_t * layer )` |
| [`ml\maxpool_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_maxpool.h#L53) | `nnom_status_t maxpool_run ( nnom_layer_t * layer )` |
| [`ml\maxpool_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_maxpool.h#L56) | `nnom_layer_t * maxpool_s ( const nnom_pool_config_t * config )` |

#### `nnom/inc/layers/nnom_output.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Output`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_output.h#L37) | `nnom_layer_t * Output ( nnom_3d_shape_t output_shape , void * p_buf )` |
| [`ml\output_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_output.h#L32) | `nnom_status_t output_build ( nnom_layer_t * layer )` |
| [`ml\output_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_output.h#L33) | `nnom_status_t output_run ( nnom_layer_t * layer )` |
| [`ml\output_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_output.h#L36) | `nnom_layer_t * output_s ( const nnom_io_config_t * config )` |

#### `nnom/inc/layers/nnom_reshape.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\reshape_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_reshape.h#L46) | `nnom_status_t reshape_build ( nnom_layer_t * layer )` |
| [`ml\reshape_free`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_reshape.h#L47) | `nnom_status_t reshape_free ( nnom_layer_t * layer )` |
| [`ml\reshape_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_reshape.h#L45) | `nnom_status_t reshape_run ( nnom_layer_t * layer )` |
| [`ml\reshape_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_reshape.h#L50) | `nnom_layer_t * reshape_s ( const nnom_reshape_config_t * config )` |

#### `nnom/inc/layers/nnom_rnn.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\rnn_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_rnn.h#L78) | `nnom_status_t rnn_build ( nnom_layer_t * layer )` |
| [`ml\rnn_free`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_rnn.h#L79) | `nnom_status_t rnn_free ( nnom_layer_t * layer )` |
| [`ml\rnn_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_rnn.h#L77) | `nnom_status_t rnn_run ( nnom_layer_t * layer )` |
| [`ml\rnn_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_rnn.h#L75) | `nnom_layer_t * rnn_s ( nnom_rnn_cell_t * cell , const nnom_rnn_config_t * config )` |

#### `nnom/inc/layers/nnom_simple_cell.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\simple_cell_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_simple_cell.h#L78) | `nnom_status_t simple_cell_build ( nnom_rnn_cell_t * cell )` |
| [`ml\simple_cell_free`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_simple_cell.h#L77) | `nnom_status_t simple_cell_free ( nnom_rnn_cell_t * cell )` |
| [`ml\simple_cell_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_simple_cell.h#L79) | `nnom_status_t simple_cell_run ( nnom_rnn_cell_t * cell )` |
| [`ml\simple_cell_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_simple_cell.h#L75) | `nnom_rnn_cell_t * simple_cell_s ( const nnom_simple_cell_config_t * config )` |

#### `nnom/inc/layers/nnom_softmax.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Softmax`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_softmax.h#L41) | `nnom_layer_t * Softmax ( void )` |
| [`ml\softmax_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_softmax.h#L37) | `nnom_status_t softmax_build ( nnom_layer_t * layer )` |
| [`ml\softmax_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_softmax.h#L36) | `nnom_status_t softmax_run ( nnom_layer_t * layer )` |
| [`ml\softmax_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_softmax.h#L40) | `nnom_layer_t * softmax_s ( const nnom_softmax_config_t * config )` |

#### `nnom/inc/layers/nnom_sumpool.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\SumPool`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_sumpool.h#L40) | `nnom_layer_t * SumPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )` |
| [`ml\sumpool_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_sumpool.h#L35) | `nnom_status_t sumpool_build ( nnom_layer_t * layer )` |
| [`ml\sumpool_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_sumpool.h#L36) | `nnom_status_t sumpool_run ( nnom_layer_t * layer )` |
| [`ml\sumpool_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_sumpool.h#L39) | `nnom_layer_t * sumpool_s ( const nnom_pool_config_t * config )` |

#### `nnom/inc/layers/nnom_upsample.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\UpSample`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_upsample.h#L44) | `nnom_layer_t * UpSample ( nnom_3d_shape_t kernel )` |
| [`ml\upsample_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_upsample.h#L47) | `nnom_status_t upsample_build ( nnom_layer_t * layer )` |
| [`ml\upsample_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_upsample.h#L48) | `nnom_status_t upsample_run ( nnom_layer_t * layer )` |
| [`ml\upsample_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_upsample.h#L43) | `nnom_layer_t * upsample_s ( const nnom_upsample_config_t * config )` |

#### `nnom/inc/layers/nnom_zero_padding.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\ZeroPadding`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_zero_padding.h#L44) | `nnom_layer_t * ZeroPadding ( nnom_border_t pad )` |
| [`ml\zero_padding_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_zero_padding.h#L47) | `nnom_status_t zero_padding_build ( nnom_layer_t * layer )` |
| [`ml\zero_padding_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_zero_padding.h#L48) | `nnom_status_t zero_padding_run ( nnom_layer_t * layer )` |
| [`ml\zeropadding_s`](../../third_party/lmx_c99_compact/vendor/nnom/inc/layers/nnom_zero_padding.h#L43) | `nnom_layer_t * zeropadding_s ( const nnom_zero_padding_config_t * config )` |

#### `nnom/inc/nnom.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\check_model_version`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L402) | `nnom_status_t check_model_version ( unsigned long model_version )` |
| [`ml\model_compile`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L396) | `nnom_status_t model_compile ( nnom_model_t * m , nnom_layer_t * input , nnom_layer_t * output )` |
| [`ml\model_delete`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L400) | `void model_delete ( nnom_model_t * m )` |
| [`ml\model_delete_callback`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L409) | `void model_delete_callback ( nnom_model_t * m )` |
| [`ml\model_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L398) | `nnom_status_t model_run ( nnom_model_t * m )` |
| [`ml\model_set_callback`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L407) | `nnom_status_t model_set_callback ( nnom_model_t * m , nnom_status_t ( * layer_callback ) ( nnom_model_t * m , nnom_layer_t * layer ) )` |
| [`ml\new_model`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L392) | `nnom_model_t * new_model ( nnom_model_t * m )` |
| [`ml\nnom_alignto`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L380) | `size_t nnom_alignto ( size_t value , uint32_t alignment )` |
| [`ml\nnom_free`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L337) | `void nnom_free ( void * p )` |
| [`ml\nnom_hook_length`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L382) | `size_t nnom_hook_length ( nnom_layer_hook_t * hook )` |
| [`ml\nnom_io_length`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L381) | `size_t nnom_io_length ( nnom_layer_io_t * io )` |
| [`ml\nnom_malloc`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L336) | `void * nnom_malloc ( size_t size )` |
| [`ml\nnom_mem`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L385) | `void * nnom_mem ( size_t size )` |
| [`ml\nnom_mem_stat`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L388) | `size_t nnom_mem_stat ( void )` |
| [`ml\nnom_set_static_buf`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L335) | `void nnom_set_static_buf ( void * buf , size_t size )` |
| [`ml\sequencial_compile`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom.h#L394) | `nnom_status_t sequencial_compile ( nnom_model_t * m )` |

#### `nnom/inc/nnom_layers.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\Lambda`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L123) | `nnom_layer_t * Lambda ( nnom_status_t ( * run ) ( nnom_layer_t * ) , nnom_status_t ( * build ) ( nnom_layer_t * ) , nnom_status_t ( * free ) ( nnom_layer_t * ) , void * parameters )` |
| [`ml\avgpool_build`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L143) | `nnom_status_t avgpool_build ( nnom_layer_t * layer )` |
| [`ml\border`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L32) | `nnom_border_t border ( size_t top , size_t bottom , size_t left , size_t right )` |
| [`ml\dilation`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L31) | `nnom_3d_shape_t dilation ( size_t h , size_t w )` |
| [`ml\io_add_aux`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L39) | `nnom_layer_io_t * io_add_aux ( nnom_layer_io_t * targeted_io )` |
| [`ml\io_init`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L40) | `nnom_layer_io_t * io_init ( void * owner_layer , nnom_layer_io_t * io )` |
| [`ml\kernel`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L29) | `nnom_3d_shape_t kernel ( size_t h , size_t w )` |
| [`ml\shape`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L28) | `nnom_3d_shape_t shape ( size_t h , size_t w , size_t c )` |
| [`ml\shape_size`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L34) | `size_t shape_size ( nnom_3d_shape_t * s )` |
| [`ml\stride`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L30) | `nnom_3d_shape_t stride ( size_t h , size_t w )` |

#### `nnom/inc/nnom_local.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\local_1_minor_z_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L887) | `void local_1_minor_z_q15 ( q15_t * src , q15_t * des , uint16_t dec_bit , uint32_t size )` |
| [`ml\local_add_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L874) | `void local_add_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )` |
| [`ml\local_add_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L425) | `void local_add_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )` |
| [`ml\local_adv_relu_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L894) | `void local_adv_relu_q15 ( q15_t * data , q7_t negative_slope , q15_t max , q15_t threshold , uint32_t size )` |
| [`ml\local_adv_relu_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L407) | `void local_adv_relu_q7 ( q7_t * data , q7_t alpha , q7_t max , q7_t threshold , uint32_t size )` |
| [`ml\local_avepool_q15_CHW`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L543) | `void local_avepool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )` |
| [`ml\local_avepool_q15_HWC`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L527) | `void local_avepool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )` |
| [`ml\local_avepool_q7_CHW`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L83) | `void local_avepool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )` |
| [`ml\local_avepool_q7_HWC`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L67) | `void local_avepool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )` |
| [`ml\local_conv_trans_HWC_q15_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L692) | `void local_conv_trans_HWC_q15_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_conv_trans_HWC_q7_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L233) | `void local_conv_trans_HWC_q7_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_convolve_CHW_q15_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L667) | `void local_convolve_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_convolve_CHW_q7_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L208) | `void local_convolve_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_convolve_HWC_q15_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L643) | `void local_convolve_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_convolve_HWC_q7_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L183) | `void local_convolve_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_cropping_CHW_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L800) | `void local_cropping_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )` |
| [`ml\local_cropping_CHW_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L341) | `void local_cropping_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )` |
| [`ml\local_cropping_HWC_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L788) | `void local_cropping_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )` |
| [`ml\local_cropping_HWC_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L329) | `void local_cropping_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )` |
| [`ml\local_depthwise_separable_conv_CHW_q15_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L739) | `void local_depthwise_separable_conv_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_depthwise_separable_conv_CHW_q7_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L280) | `void local_depthwise_separable_conv_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_depthwise_separable_conv_HWC_q15_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L714) | `void local_depthwise_separable_conv_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_depthwise_separable_conv_HWC_q7_nonsquare`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L255) | `void local_depthwise_separable_conv_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )` |
| [`ml\local_dot_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L813) | `void local_dot_q15 ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )` |
| [`ml\local_dot_q15_opt`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L820) | `void local_dot_q15_opt ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )` |
| [`ml\local_dot_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L381) | `void local_dot_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )` |
| [`ml\local_dot_q7_opt`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L374) | `void local_dot_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )` |
| [`ml\local_fully_connected_mat_q7_vec_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L830) | `void local_fully_connected_mat_q7_vec_q15 ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )` |
| [`ml\local_fully_connected_mat_q7_vec_q15_opt`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L842) | `void local_fully_connected_mat_q7_vec_q15_opt ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )` |
| [`ml\local_fully_connected_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L363) | `void local_fully_connected_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )` |
| [`ml\local_fully_connected_q7_opt`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L353) | `void local_fully_connected_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )` |
| [`ml\local_hard_sigmoid_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L890) | `void local_hard_sigmoid_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )` |
| [`ml\local_hard_sigmoid_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L413) | `void local_hard_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )` |
| [`ml\local_hard_tanh_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L891) | `void local_hard_tanh_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )` |
| [`ml\local_hard_tanh_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L419) | `void local_hard_tanh_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )` |
| [`ml\local_leaky_relu_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L893) | `void local_leaky_relu_q15 ( q15_t * data , q7_t alpha , uint32_t size )` |
| [`ml\local_leaky_relu_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L403) | `void local_leaky_relu_q7 ( q7_t * data , q7_t alpha , uint32_t size )` |
| [`ml\local_maxpool_q15_CHW`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L574) | `void local_maxpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )` |
| [`ml\local_maxpool_q15_HWC`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L559) | `void local_maxpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )` |
| [`ml\local_maxpool_q7_CHW`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L115) | `void local_maxpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )` |
| [`ml\local_maxpool_q7_HWC`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L100) | `void local_maxpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )` |
| [`ml\local_mult_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L871) | `void local_mult_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )` |
| [`ml\local_mult_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L422) | `void local_mult_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )` |
| [`ml\local_multiple_add_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L853) | `void local_multiple_add_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )` |
| [`ml\local_multiple_add_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L431) | `void local_multiple_add_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )` |
| [`ml\local_multiple_mult_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L859) | `void local_multiple_mult_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )` |
| [`ml\local_multiple_mult_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L437) | `void local_multiple_mult_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )` |
| [`ml\local_multiple_sub_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L865) | `void local_multiple_sub_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )` |
| [`ml\local_multiple_sub_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L443) | `void local_multiple_sub_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )` |
| [`ml\local_q15_to_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L884) | `void local_q15_to_q7 ( const q15_t * src , q7_t * des , uint32_t shift , uint32_t size )` |
| [`ml\local_q7_to_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L881) | `void local_q7_to_q15 ( const q7_t * src , q15_t * des , uint32_t size )` |
| [`ml\local_q7_to_q15_no_shift`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L880) | `void local_q7_to_q15_no_shift ( const q7_t * src , q15_t * des , uint32_t size )` |
| [`ml\local_relu_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L892) | `void local_relu_q15 ( q15_t * data , uint32_t size )` |
| [`ml\local_relu_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L400) | `void local_relu_q7 ( q7_t * data , uint32_t size )` |
| [`ml\local_sigmoid_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L895) | `void local_sigmoid_q15 ( q15_t * data , uint32_t size , uint16_t int_width )` |
| [`ml\local_sigmoid_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L394) | `void local_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t int_width )` |
| [`ml\local_softmax_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L889) | `void local_softmax_q15 ( const q15_t * vec_in , const uint16_t dim_vec , q15_t * p_out )` |
| [`ml\local_softmax_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L391) | `void local_softmax_q7 ( const q7_t * vec_in , const uint32_t dim_vec , q7_t * p_out )` |
| [`ml\local_sub_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L877) | `void local_sub_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )` |
| [`ml\local_sub_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L428) | `void local_sub_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )` |
| [`ml\local_sumpool_q15_CHW`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L605) | `void local_sumpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )` |
| [`ml\local_sumpool_q15_HWC`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L589) | `void local_sumpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )` |
| [`ml\local_sumpool_q7_CHW`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L145) | `void local_sumpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )` |
| [`ml\local_sumpool_q7_HWC`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L130) | `void local_sumpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )` |
| [`ml\local_tanh_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L896) | `void local_tanh_q15 ( q15_t * data , uint32_t size , uint16_t int_width )` |
| [`ml\local_tanh_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L397) | `void local_tanh_q7 ( q7_t * data , uint32_t size , int16_t int_width )` |
| [`ml\local_up_sampling_q15_CHW`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L632) | `void local_up_sampling_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )` |
| [`ml\local_up_sampling_q15_HWC`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L621) | `void local_up_sampling_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )` |
| [`ml\local_up_sampling_q7_CHW`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L172) | `void local_up_sampling_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )` |
| [`ml\local_up_sampling_q7_HWC`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L161) | `void local_up_sampling_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )` |
| [`ml\local_zero_padding_CHW_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L776) | `void local_zero_padding_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )` |
| [`ml\local_zero_padding_CHW_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L317) | `void local_zero_padding_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )` |
| [`ml\local_zero_padding_HWC_q15`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L764) | `void local_zero_padding_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )` |
| [`ml\local_zero_padding_HWC_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L305) | `void local_zero_padding_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )` |

#### `nnom/inc/nnom_tensor.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\chw2hwc_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L48) | `void chw2hwc_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )` |
| [`ml\delete_tensor`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L24) | `void delete_tensor ( nnom_tensor_t * t )` |
| [`ml\hwc2chw_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L47) | `void hwc2chw_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )` |
| [`ml\new_tensor`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L25) | `nnom_tensor_t * new_tensor ( nnom_qtype_t type , uint32_t num_dim , uint32_t num_channel )` |
| [`ml\tensor_chw2hwc_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L44) | `void tensor_chw2hwc_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )` |
| [`ml\tensor_cpy_attr`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L32) | `nnom_tensor_t * tensor_cpy_attr ( nnom_tensor_t * des , nnom_tensor_t * src )` |
| [`ml\tensor_get_num_channel`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L33) | `size_t tensor_get_num_channel ( nnom_tensor_t * t )` |
| [`ml\tensor_hwc2chw_q7`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L40) | `void tensor_hwc2chw_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )` |
| [`ml\tensor_set_attr`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L30) | `nnom_tensor_t * tensor_set_attr ( nnom_tensor_t * t , nnom_qformat_param_t * dec_bit , nnom_qformat_param_t * offset , nnom_shape_data_t * dim , uint32_t num_dim , uint8_t bitwidth )` |
| [`ml\tensor_set_attr_v`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L28) | `nnom_tensor_t * tensor_set_attr_v ( nnom_tensor_t * t , nnom_qformat_param_t dec_bit , nnom_qformat_param_t offset , nnom_shape_data_t * dim , uint32_t num_dim , uint8_t bitwidth )` |
| [`ml\tensor_size`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L34) | `size_t tensor_size ( nnom_tensor_t * t )` |
| [`ml\tensor_size_byte`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_tensor.h#L35) | `size_t tensor_size_byte ( nnom_tensor_t * t )` |

#### `nnom/inc/nnom_utils.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\model_io_format`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L85) | `void model_io_format ( nnom_model_t * m )` |
| [`ml\model_stat`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L83) | `void model_stat ( nnom_model_t * m )` |
| [`ml\nnom_predict`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L81) | `nnom_status_t nnom_predict ( nnom_model_t * m , uint32_t * label , float * prob )` |
| [`ml\prediction_create`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L51) | `nnom_predict_t * prediction_create ( nnom_model_t * m , int8_t * buf_prediction , size_t label_num , size_t top_k_size )` |
| [`ml\prediction_delete`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L64) | `void prediction_delete ( nnom_predict_t * pre )` |
| [`ml\prediction_end`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L61) | `void prediction_end ( nnom_predict_t * pre )` |
| [`ml\prediction_matrix`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L67) | `void prediction_matrix ( nnom_predict_t * pre )` |
| [`ml\prediction_run`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L58) | `nnom_status_t prediction_run ( nnom_predict_t * pre , uint32_t true_label , uint32_t * predict_label , float * prob )` |
| [`ml\prediction_summary`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L73) | `void prediction_summary ( nnom_predict_t * pre )` |
| [`ml\prediction_top_k`](../../third_party/lmx_c99_compact/vendor/nnom/inc/nnom_utils.h#L70) | `void prediction_top_k ( nnom_predict_t * pre )` |

[Все группы операторов](../operators.ru.md)
