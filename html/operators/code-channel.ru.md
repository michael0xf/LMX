# Коды коррекции ошибок

Коды коррекции ошибок — библиотека libcorrect.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\channel`.

Кодирование добавляет к данным избыточность, по которой декодер обнаруживает и исправляет ошибки передачи. Сначала выбирают параметры кода и создают рабочее состояние, затем кодируют или декодируют блоки; функции размера помогают заранее выделить выходной массив.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcorrect | [Справка](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3) | Свёрточные коды, коды Рида — Соломона и вспомогательные операции совместимости. |

## Содержание

- [Кодирование](#purpose-encoding)
- [Декодирование и исправление ошибок](#purpose-decoding)
- [Параметры кода и рабочая память](#purpose-configuration)

<a id="purpose-encoding"></a>
## Кодирование

Кодировщик дополняет входные данные проверочными битами или байтами. Размер выхода получают до записи результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `conv`, `rs` | Подготовленный объект свёрточного кодера или Reed–Solomon. |
| `msg`, `msg_len`, `msg_length` | Входные байты и длина сообщения в байтах. |
| `encoded`, `parity` | `encoded` получает кодовый блок, `parity` — проверочные байты Reed–Solomon. `encode_len` свёрточного кодера возвращает биты; ёмкость `encoded` в байтах округляют вверх. |
| `x` | Слово для `parity`: результат 1 при нечётном числе единичных битов, иначе 0. |

- [`code\channel\correct_convolutional_encode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L505) — Закодировать блок данных свёрточным кодом и записать результат в `encoded`.
- [`code\channel\correct_convolutional_encode_len`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L520) — Получить число выходных битов для сообщения длины `msg_len` байтов.
- [`code\channel\correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L589)
- [`code\channel\correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L604)
- [`code\channel\correct_reed_solomon_encode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L676) — Дополнить блок проверочными данными Reed–Solomon; `msg_length` не должен превышать ёмкость блока, например `223` для кода `(255,223)`.
- [`code\channel\encode_rs_char`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L802)
- [`code\channel\parity`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L379)

<a id="example-capi_3a3fdd65c233230c"></a>
### Пример: `code\channel\parity`

Проверка нечётности числа единичных битов беззнакового значения 7.

**Проверяемые значения**

| Входы | Результат |
| --- | --- |
| `x = 7` | `1` |
| `x = 3` | `0` |

```lmx
Examples:
    usage:
        unsigned: x 7
        return: int
        run:
            return: C99Direct_capi_3a3fdd65c233230c\invoke(x := x)
```

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx#L53)


<a id="purpose-decoding"></a>
## Декодирование и исправление ошибок

Декодер использует избыточность выбранного кода для восстановления полезных данных. Soft-вариант принимает информацию о достоверности символов, а erasures — известные места потерь.

| Аргументы | Назначение и применение |
| --- | --- |
| `conv`, `rs` | Состояние декодера с теми же параметрами, что использовались при кодировании. |
| `encoded`, `num_encoded_bits`, `encoded_length` | Входной кодовый блок. Свёрточная длина измеряется в битах и кратна inv_rate; Reed–Solomon `encoded_length` — байты. |
| `msg`, `block` | `msg` принимает декодированные байты. FEC `decode_rs_char` исправляет переданный `block` на месте. |
| `erasure_locations`, `erasure_length`, `num_erasures` | Позиции известных стираний и их число помогают Reed–Solomon восстановить блок. |

В soft-варианте `encoded` содержит оценки 0…255: 0 обозначает бит 0, 255 — бит 1, 128 — стирание. Декодеры `correct_*` возвращают число записанных байтов либо −1 при ошибке. Обёртка `decode_rs_char` в libcorrect возвращает `void` и записывает восстановленные данные в начало `block`. Целостность восстановленного сообщения проверяют отдельно.

- [`code\channel\correct_convolutional_decode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L463) — Декодировать блок свёрточного кода с помощью контекста `conv`.
- [`code\channel\correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L478) — Декодировать свёрточный код после модуляции и демодуляции в 8-битные символы с мягким решением.
- [`code\channel\correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L547)
- [`code\channel\correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L562)
- [`code\channel\correct_reed_solomon_decode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L632) — Декодировать полезные данные блока Reed–Solomon, содержащего данные и проверочные байты.
- [`code\channel\correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L647) — Декодировать полезные данные блока Reed–Solomon с учётом стираний.
- [`code\channel\decode_rs_char`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L739)

<a id="purpose-configuration"></a>
## Параметры кода и рабочая память

Контекст сохраняет параметры кодирования и рабочие массивы между блоками; создание и освобождение относятся к одному семейству.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `vit` | Состояние Viterbi для обновления, получения результата или освобождения. |
| `encoded_soft`, `n_encoded_groups` | Оценки кодовых битов 0…255; `n_encoded_groups` — число групп по 2, 2, 3 или 6 оценок для вариантов 27, 29, 39, 615. |
| `decoded`, `n_decoded_bits` | Выходные восстановленные байты и требуемое число декодированных битов. |
| `_mystery` | Параметр совместимости интерфейса `chainback`; эта обёртка его игнорирует, передавайте 0. |

- [`code\channel\chainback_viterbi27`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L389)
- [`code\channel\chainback_viterbi29`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L404)
- [`code\channel\chainback_viterbi39`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L419)
- [`code\channel\chainback_viterbi615`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L434)
- [`code\channel\delete_viterbi27`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L754)
- [`code\channel\delete_viterbi29`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L766)
- [`code\channel\delete_viterbi39`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L778)
- [`code\channel\delete_viterbi615`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L790)
- [`code\channel\update_viterbi27_blk`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L897)
- [`code\channel\update_viterbi29_blk`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L911)
- [`code\channel\update_viterbi39_blk`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L925)
- [`code\channel\update_viterbi615_blk`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L939)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `inv_rate`, `rate`, `order`, `poly` | Параметры свёрточного кода: обратная скорость, `order` и массив полиномов. `poly` содержит `inv_rate` элементов; например, скорость 1/2 задаётся `inv_rate` = 2. |
| `primitive_polynomial`, `first_consecutive_root`, `generator_root_gap`, `root_gap`, `num_roots`, `number_roots` | Параметры Reed–Solomon согласуют между кодером и декодером. Число корней задаёт число проверочных байтов; типичный `first_consecutive_root`/`root_gap` равен 1. |
| `symbol_size`, `pad` | `init_rs_char` получает `symbol_size` = 8; `pad` сокращает блок с 255 до 255 − `pad` байтов. |
| `num_decoded_bits`, `vit`, `_mystery` | `create_viterbi` получает ёмкость декодируемого сообщения в битах. `init_viterbi` сбрасывает состояние `vit`; `_mystery` — совместимый параметр интерфейса, его передают как 0. |

- [`code\channel\create_viterbi27`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L691)
- [`code\channel\create_viterbi29`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L703)
- [`code\channel\create_viterbi39`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L715)
- [`code\channel\create_viterbi615`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L727)
- [`code\channel\init_rs_char`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L828)
- [`code\channel\init_viterbi27`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L845)
- [`code\channel\init_viterbi29`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L858)
- [`code\channel\init_viterbi39`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L871)
- [`code\channel\init_viterbi615`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L884)
- [`code\channel\correct_convolutional_create`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L449) — Выделить и инициализировать кодировщик-декодировщик свёрточного кода с заданными параметрами.
- [`code\channel\correct_convolutional_sse_create`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L533)
- [`code\channel\correct_reed_solomon_create`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L617) — Выделить и инициализировать кодировщик-декодировщик выбранного кода Reed–Solomon.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`conv` или `rs` — объект, созданный соответствующей create/init-функцией. Destroy/free освобождает его; дальнейшие обращения используют новый объект.

- [`code\channel\free_rs_char`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L816)
- [`code\channel\correct_convolutional_destroy`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L493) — Освободить все ресурсы контекста свёрточного кода `conv`.
- [`code\channel\correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L577)
- [`code\channel\correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L664) — Освободить ресурсы контекста Reed–Solomon `rs`.

[Все группы операторов](../operators.ru.md)
