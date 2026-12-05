# Передача данных через звук

[Все группы операторов](../operators.ru.md)

Группа: `audio\modem`.

<a id="library-acoustic-quiet"></a>
## Quiet

Кодирование и декодирование кадров данных в звуковые отсчёты по настраиваемым профилям модема. Кодер и декодер владеют состоянием DSP и уничтожаются после использования.

[Справка библиотеки](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/acoustic_quiet.lm3) · [Каталог операций](../../docs/core_catalog/catalog/acoustic_quiet.lmx)

### Пример

Чтение настроенной длины полезных данных подготовленного кодера.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_acoustic_quiet\capi_c3ffab0581b752ae(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `e` | A live quiet\_encoder created from a valid profile with frame\_len set to 64; no clamp operation has run. |

Условия примера:

- Prepare and own a valid encoder with frame\_len = 64; use no audio device or PortAudio stream. Keep it alive until the query returns.

В проверке примера ожидается: `64`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/acoustic_quiet.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `quiet.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\modem\quiet_decoder_checksum_fails`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1083) | `unsigned int quiet_decoder_checksum_fails ( const quiet_decoder * d )` |
| [`audio\modem\quiet_decoder_close`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1072) | `void quiet_decoder_close ( quiet_decoder * d )` |
| [`audio\modem\quiet_decoder_consume`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1025) | Feed received sound samples to decoder `ssize_t quiet_decoder_consume ( quiet_decoder * d , const quiet_sample_t * samplebuf , size_t sample_len )` |
| [`audio\modem\quiet_decoder_consume_stats`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1106) | Fetch stats from last call to quiet\_decoder\_consume `const quiet_decoder_frame_stats * quiet_decoder_consume_stats ( quiet_decoder * d , size_t * num_frames )` |
| [`audio\modem\quiet_decoder_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L937) | `quiet_decoder * quiet_decoder_create ( const quiet_decoder_options * opt , float sample_rate )` |
| [`audio\modem\quiet_decoder_destroy`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1145) | `void quiet_decoder_destroy ( quiet_decoder * d )` |
| [`audio\modem\quiet_decoder_disable_stats`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1131) | `void quiet_decoder_disable_stats ( quiet_decoder * d )` |
| [`audio\modem\quiet_decoder_enable_stats`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1122) | `void quiet_decoder_enable_stats ( quiet_decoder * d )` |
| [`audio\modem\quiet_decoder_flush`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1058) | Flush existing state through decoder `void quiet_decoder_flush ( quiet_decoder * d )` |
| [`audio\modem\quiet_decoder_frame_in_progress`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1045) | Check if a frame is likely being received `bool quiet_decoder_frame_in_progress ( quiet_decoder * d )` |
| [`audio\modem\quiet_decoder_profile_file`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L578) | Get decoder profile from file `quiet_decoder_options * quiet_decoder_profile_file ( FILE * f , const char * profilename )` |
| [`audio\modem\quiet_decoder_profile_filename`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L594) | Get decoder profile from filename `quiet_decoder_options * quiet_decoder_profile_filename ( const char * fname , const char * profilename )` |
| [`audio\modem\quiet_decoder_profile_str`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L608) | Get decoder profile from string `quiet_decoder_options * quiet_decoder_profile_str ( const char * input , const char * profilename )` |
| [`audio\modem\quiet_decoder_recv`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L974) | Try to receive a single frame `ssize_t quiet_decoder_recv ( quiet_decoder * d , uint8_t * data , size_t len )` |
| [`audio\modem\quiet_decoder_recv_stats`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1108) | `const quiet_decoder_frame_stats * quiet_decoder_recv_stats ( quiet_decoder * d )` |
| [`audio\modem\quiet_decoder_set_blocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L994) | Set blocking mode of quiet\_decoder\_recv `void quiet_decoder_set_blocking ( quiet_decoder * d , time_t sec , long nano )` |
| [`audio\modem\quiet_decoder_set_nonblocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1006) | Set nonblocking mode of quiet\_decoder\_recv `void quiet_decoder_set_nonblocking ( quiet_decoder * d )` |
| [`audio\modem\quiet_decoder_set_stats_blocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1133) | `void quiet_decoder_set_stats_blocking ( quiet_decoder * d , time_t sec , long nano )` |
| [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L1135) | `void quiet_decoder_set_stats_nonblocking ( quiet_decoder * d )` |
| [`audio\modem\quiet_encoder_clamp_frame_len`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L842) | Clamp frame length to largest possible for sample length `size_t quiet_encoder_clamp_frame_len ( quiet_encoder * e , size_t sample_len )` |
| [`audio\modem\quiet_encoder_close`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L905) | `void quiet_encoder_close ( quiet_encoder * e )` |
| [`audio\modem\quiet_encoder_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L720) | `quiet_encoder * quiet_encoder_create ( const quiet_encoder_options * opt , float sample_rate )` |
| [`audio\modem\quiet_encoder_destroy`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L915) | `void quiet_encoder_destroy ( quiet_encoder * e )` |
| [`audio\modem\quiet_encoder_emit`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L893) | `ssize_t quiet_encoder_emit ( quiet_encoder * e , quiet_sample_t * samplebuf , size_t samplebuf_len )` |
| [`audio\modem\quiet_encoder_get_frame_len`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L851) | Retrieve encoder frame length `size_t quiet_encoder_get_frame_len ( const quiet_encoder * e )` |
| [`audio\modem\quiet_encoder_profile_file`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L622) | Get encoder profile from file `quiet_encoder_options * quiet_encoder_profile_file ( FILE * f , const char * profilename )` |
| [`audio\modem\quiet_encoder_profile_filename`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L638) | Get encoder profile from filename `quiet_encoder_options * quiet_encoder_profile_filename ( const char * fname , const char * profilename )` |
| [`audio\modem\quiet_encoder_profile_str`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L652) | Get encoder profile from string `quiet_encoder_options * quiet_encoder_profile_str ( const char * input , const char * profilename )` |
| [`audio\modem\quiet_encoder_send`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L754) | Send a single frame `ssize_t quiet_encoder_send ( quiet_encoder * e , const void * buf , size_t len )` |
| [`audio\modem\quiet_encoder_set_blocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L774) | Set blocking mode of quiet\_encoder\_send `void quiet_encoder_set_blocking ( quiet_encoder * e , time_t sec , long nano )` |
| [`audio\modem\quiet_encoder_set_emit_blocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L809) | Set blocking mode of quiet\_encoder\_emit `void quiet_encoder_set_emit_blocking ( quiet_encoder * e , time_t sec , long nano )` |
| [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L820) | Set nonblocking mode of quiet\_encoder\_emit `void quiet_encoder_set_emit_nonblocking ( quiet_encoder * e )` |
| [`audio\modem\quiet_encoder_set_nonblocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L786) | Set nonblocking mode of quiet\_encoder\_send `void quiet_encoder_set_nonblocking ( quiet_encoder * e )` |
| [`audio\modem\quiet_get_last_error`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L39) | Get last error set by libquiet `quiet_error quiet_get_last_error ( )` |
| [`audio\modem\quiet_profile_keys_file`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L668) | Get list of profile keys from file `char * * quiet_profile_keys_file ( FILE * f , size_t * numkeys )` |
| [`audio\modem\quiet_profile_keys_filename`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L684) | Get list of profile keys from filename `char * * quiet_profile_keys_filename ( const char * fname , size_t * numkeys )` |
| [`audio\modem\quiet_profile_keys_str`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet.h#L699) | Get list of profile keys from string `char * * quiet_profile_keys_str ( const char * input , size_t * numkeys )` |

#### `quiet/common.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\modem\constrained_write`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/common.h#L39) | `size_t constrained_write ( sample_t * src , size_t src_len , sample_t * dst , size_t dest_len )` |
| [`audio\modem\ofdm_subcarriers_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/common.h#L38) | `unsigned char * ofdm_subcarriers_create ( const ofdm_options * opt )` |

#### `quiet/decoder.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\modem\decoder_max_len`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/decoder.h#L62) | `static size_t decoder_max_len ( decoder * d )` |
| [`audio\modem\decoder_modem_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/decoder.h#L61) | `static void decoder_modem_create ( const decoder_options * opt , decoder * d )` |
| [`audio\modem\decoder_ofdm_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/decoder.h#L60) | `static void decoder_ofdm_create ( const decoder_options * opt , decoder * d )` |
| [`audio\modem\decoder_on_decode`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/decoder.h#L57) | `static int decoder_on_decode ( unsigned char * header , int header_valid , unsigned char * payload , unsigned int payload_len , int payload_valid , framesyncstats_s stats , void * dvoid )` |

#### `quiet/demodulator.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\modem\demodulator_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/demodulator.h#L5) | `demodulator * demodulator_create ( const demodulator_options * opt )` |
| [`audio\modem\demodulator_destroy`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/demodulator.h#L9) | `void demodulator_destroy ( demodulator * d )` |
| [`audio\modem\demodulator_flush`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/demodulator.h#L8) | `size_t demodulator_flush ( demodulator * d , float complex * symbols )` |
| [`audio\modem\demodulator_flush_symbol_len`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/demodulator.h#L10) | `size_t demodulator_flush_symbol_len ( const demodulator * d )` |
| [`audio\modem\demodulator_recv`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/demodulator.h#L6) | `size_t demodulator_recv ( demodulator * d , const sample_t * samples , size_t sample_len , float complex * symbols )` |

#### `quiet/encoder.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\modem\encoder_fillsymbols`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/encoder.h#L56) | `static size_t encoder_fillsymbols ( encoder * e , size_t requested_length )` |
| [`audio\modem\encoder_is_assembled`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/encoder.h#L55) | `static int encoder_is_assembled ( encoder * e )` |
| [`audio\modem\encoder_modem_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/encoder.h#L54) | `static void encoder_modem_create ( const encoder_options * opt , encoder * e )` |
| [`audio\modem\encoder_ofdm_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/encoder.h#L53) | `static void encoder_ofdm_create ( const encoder_options * opt , encoder * e )` |
| [`audio\modem\quiet_encoder_sample_len`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/encoder.h#L57) | `static size_t quiet_encoder_sample_len ( quiet_encoder * e , size_t data_len )` |

#### `quiet/error.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\modem\quiet_set_last_error`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/error.h#L7) | `void quiet_set_last_error ( quiet_error err )` |

#### `quiet/modulator.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\modem\modulator_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/modulator.h#L3) | `modulator * modulator_create ( const modulator_options * opt )` |
| [`audio\modem\modulator_destroy`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/modulator.h#L14) | `void modulator_destroy ( modulator * m )` |
| [`audio\modem\modulator_emit`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/modulator.h#L9) | modulator\_emit assumes that samples is large enough to store symbol\_len \* samples\_per\_symbol samples returns number of samples written to \*samples `size_t modulator_emit ( modulator * m , const float complex * symbols , size_t symbol_len , sample_t * samples )` |
| [`audio\modem\modulator_flush`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/modulator.h#L12) | `size_t modulator_flush ( modulator * m , sample_t * samples )` |
| [`audio\modem\modulator_flush_sample_len`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/modulator.h#L11) | `size_t modulator_flush_sample_len ( modulator * m )` |
| [`audio\modem\modulator_reset`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/modulator.h#L13) | `void modulator_reset ( modulator * m )` |
| [`audio\modem\modulator_sample_len`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/modulator.h#L4) | `size_t modulator_sample_len ( const modulator * m , size_t symbol_len )` |
| [`audio\modem\modulator_symbol_len`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/modulator.h#L5) | `size_t modulator_symbol_len ( const modulator * m , size_t sample_len )` |

#### `quiet/ring.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\modem\ring_advance_reader`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L22) | `void ring_advance_reader ( ring * r , size_t len )` |
| [`audio\modem\ring_calculate_advance`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L17) | `uint8_t * ring_calculate_advance ( const ring * r , uint8_t * p , size_t adv )` |
| [`audio\modem\ring_calculate_distance`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L16) | `size_t ring_calculate_distance ( const ring * r , const uint8_t * src , const uint8_t * dst )` |
| [`audio\modem\ring_close`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L20) | `void ring_close ( ring * r )` |
| [`audio\modem\ring_create`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L14) | `ring * ring_create ( size_t length )` |
| [`audio\modem\ring_destroy`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L15) | `void ring_destroy ( ring * r )` |
| [`audio\modem\ring_is_closed`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L21) | `bool ring_is_closed ( ring * r )` |
| [`audio\modem\ring_read`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L19) | `ssize_t ring_read ( ring * r , void * dst , size_t len )` |
| [`audio\modem\ring_reader_lock`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L37) | `void ring_reader_lock ( ring * r )` |
| [`audio\modem\ring_reader_unlock`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L38) | `void ring_reader_unlock ( ring * r )` |
| [`audio\modem\ring_set_reader_blocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L29) | `void ring_set_reader_blocking ( ring * r , time_t sec , long nano )` |
| [`audio\modem\ring_set_reader_nonblocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L30) | `void ring_set_reader_nonblocking ( ring * r )` |
| [`audio\modem\ring_set_writer_blocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L31) | `void ring_set_writer_blocking ( ring * r , time_t sec , long nano )` |
| [`audio\modem\ring_set_writer_nonblocking`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L32) | `void ring_set_writer_nonblocking ( ring * r )` |
| [`audio\modem\ring_write`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L18) | `ssize_t ring_write ( ring * r , const void * buf , size_t len )` |
| [`audio\modem\ring_write_partial`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L25) | `ssize_t ring_write_partial ( ring * r , const void * buf , size_t len )` |
| [`audio\modem\ring_write_partial_commit`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L26) | `ssize_t ring_write_partial_commit ( ring * r )` |
| [`audio\modem\ring_write_partial_init`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L24) | `ssize_t ring_write_partial_init ( ring * r , size_t len )` |
| [`audio\modem\ring_writer_lock`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L35) | `void ring_writer_lock ( ring * r )` |
| [`audio\modem\ring_writer_unlock`](../../third_party/lmx_c99_compact/vendor/quiet/include/quiet/ring.h#L36) | `void ring_writer_unlock ( ring * r )` |

[Все группы операторов](../operators.ru.md)
