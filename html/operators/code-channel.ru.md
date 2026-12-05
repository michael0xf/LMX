# Коды коррекции ошибок

[Все группы операторов](../operators.ru.md)

Группа: `code\channel`.

<a id="library-channel-codes-libcorrect"></a>
## libcorrect

Свёрточные коды, коды Рида — Соломона и вспомогательные операции совместимости. Кодер и декодер сохраняют параметры кода и освобождаются соответствующей операцией.

[Справка библиотеки](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3) · [Каталог операций](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx)

### Пример

Проверка нечётности числа единичных битов беззнакового значения 7.

```lmx
Examples:
    usage:
        unsigned: x 7
        return: int
        run:
            return: C99Direct_capi_3a3fdd65c233230c\invoke(x := x)
```

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `correct-sse.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\channel\correct_convolutional_sse_create`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct-sse.h#L13) | `correct_convolutional_sse * correct_convolutional_sse_create ( size_t rate , size_t order , const correct_convolutional_polynomial_t * poly )` |
| [`code\channel\correct_convolutional_sse_decode`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct-sse.h#L23) | `ssize_t correct_convolutional_sse_decode ( correct_convolutional_sse * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )` |
| [`code\channel\correct_convolutional_sse_decode_soft`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct-sse.h#L26) | `ssize_t correct_convolutional_sse_decode_soft ( correct_convolutional_sse * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )` |
| [`code\channel\correct_convolutional_sse_destroy`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct-sse.h#L16) | `void correct_convolutional_sse_destroy ( correct_convolutional_sse * conv )` |
| [`code\channel\correct_convolutional_sse_encode`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct-sse.h#L20) | `size_t correct_convolutional_sse_encode ( correct_convolutional_sse * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )` |
| [`code\channel\correct_convolutional_sse_encode_len`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct-sse.h#L18) | `size_t correct_convolutional_sse_encode_len ( correct_convolutional_sse * conv , size_t msg_len )` |

#### `correct.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\channel\correct_convolutional_create`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L44) | correct\_convolutional\_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters. `correct_convolutional * correct_convolutional_create ( size_t inv_rate , size_t order , const correct_convolutional_polynomial_t * poly )` |
| [`code\channel\correct_convolutional_decode`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L99) | correct\_convolutional\_decode uses the given conv instance to decode a block encoded by correct\_convolutional\_encode. `ssize_t correct_convolutional_decode ( correct_convolutional * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )` |
| [`code\channel\correct_convolutional_decode_soft`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L123) | correct\_convolutional\_decode\_soft uses the given conv instance to decode a block encoded by correct\_convolutional\_encode and then modulated/demodulated to 8-bit symbols. `ssize_t correct_convolutional_decode_soft ( correct_convolutional * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )` |
| [`code\channel\correct_convolutional_destroy`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L51) | correct\_convolutional\_destroy releases all resources associated with conv. `void correct_convolutional_destroy ( correct_convolutional * conv )` |
| [`code\channel\correct_convolutional_encode`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L73) | correct\_convolutional\_encode uses the given conv instance to encode a block of data and write it to encoded. `size_t correct_convolutional_encode ( correct_convolutional * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )` |
| [`code\channel\correct_convolutional_encode_len`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L60) | correct\_convolutional\_encode\_len returns the number of \*bits\* in a msg\_len of given size, in \*bytes\*. `size_t correct_convolutional_encode_len ( correct_convolutional * conv , size_t msg_len )` |
| [`code\channel\correct_reed_solomon_create`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L198) | correct\_reed\_solomon\_create allocates and initializes an encoder/decoder for a given reed solomon error correction code. `correct_reed_solomon * correct_reed_solomon_create ( uint16_t primitive_polynomial , uint8_t first_consecutive_root , uint8_t generator_root_gap , size_t num_roots )` |
| [`code\channel\correct_reed_solomon_decode`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L235) | correct\_reed\_solomon\_decode uses the rs instance to decode a payload from a block containing payload and parity bytes. `ssize_t correct_reed_solomon_decode ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , uint8_t * msg )` |
| [`code\channel\correct_reed_solomon_decode_with_erasures`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L265) | correct\_reed\_solomon\_decode\_with\_erasures uses the rs instance to decode a payload from a block containing payload and parity bytes. `ssize_t correct_reed_solomon_decode_with_erasures ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , const uint8_t * erasure_locations , size_t erasure_length , uint8_t * msg )` |
| [`code\channel\correct_reed_solomon_destroy`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L274) | correct\_reed\_solomon\_destroy releases the resources associated with rs. `void correct_reed_solomon_destroy ( correct_reed_solomon * rs )` |
| [`code\channel\correct_reed_solomon_encode`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/correct.h#L217) | correct\_reed\_solomon\_encode uses the rs instance to encode parity information onto a block of data. msg\_length should be no more than the payload size for one block e.g. no more than 223 for a (255, 223) code. `ssize_t correct_reed_solomon_encode ( correct_reed_solomon * rs , const uint8_t * msg , size_t msg_length , uint8_t * encoded )` |

#### `fec_shim.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`code\channel\chainback_viterbi27`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L43) | `int chainback_viterbi27 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )` |
| [`code\channel\chainback_viterbi29`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L49) | `int chainback_viterbi29 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )` |
| [`code\channel\chainback_viterbi39`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L55) | `int chainback_viterbi39 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )` |
| [`code\channel\chainback_viterbi615`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L61) | `int chainback_viterbi615 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )` |
| [`code\channel\create_viterbi27`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L40) | `void * create_viterbi27 ( int num_decoded_bits )` |
| [`code\channel\create_viterbi29`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L46) | `void * create_viterbi29 ( int num_decoded_bits )` |
| [`code\channel\create_viterbi39`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L52) | `void * create_viterbi39 ( int num_decoded_bits )` |
| [`code\channel\create_viterbi615`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L58) | `void * create_viterbi615 ( int num_decoded_bits )` |
| [`code\channel\decode_rs_char`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L13) | `void decode_rs_char ( void * rs , unsigned char * block , int * erasure_locations , int num_erasures )` |
| [`code\channel\delete_viterbi27`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L44) | `void delete_viterbi27 ( void * vit )` |
| [`code\channel\delete_viterbi29`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L50) | `void delete_viterbi29 ( void * vit )` |
| [`code\channel\delete_viterbi39`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L56) | `void delete_viterbi39 ( void * vit )` |
| [`code\channel\delete_viterbi615`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L62) | `void delete_viterbi615 ( void * vit )` |
| [`code\channel\encode_rs_char`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L12) | `void encode_rs_char ( void * rs , const unsigned char * msg , unsigned char * parity )` |
| [`code\channel\free_rs_char`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L11) | `void free_rs_char ( void * rs )` |
| [`code\channel\init_rs_char`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L9) | `void * init_rs_char ( int symbol_size , int primitive_polynomial , int first_consecutive_root , int root_gap , int number_roots , unsigned int pad )` |
| [`code\channel\init_viterbi27`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L41) | `int init_viterbi27 ( void * vit , int _mystery )` |
| [`code\channel\init_viterbi29`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L47) | `int init_viterbi29 ( void * vit , int _mystery )` |
| [`code\channel\init_viterbi39`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L53) | `int init_viterbi39 ( void * vit , int _mystery )` |
| [`code\channel\init_viterbi615`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L59) | `int init_viterbi615 ( void * vit , int _mystery )` |
| [`code\channel\parity`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L65) | `static inline int parity ( unsigned int x )` |
| [`code\channel\update_viterbi27_blk`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L42) | `int update_viterbi27_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )` |
| [`code\channel\update_viterbi29_blk`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L48) | `int update_viterbi29_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )` |
| [`code\channel\update_viterbi39_blk`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L54) | `int update_viterbi39_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )` |
| [`code\channel\update_viterbi615_blk`](../../third_party/lmx_c99_compact/vendor/libcorrect/include/fec_shim.h#L60) | `int update_viterbi615_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )` |

[Все группы операторов](../operators.ru.md)
