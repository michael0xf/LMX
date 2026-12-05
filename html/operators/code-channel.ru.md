# Коды коррекции ошибок

Коды коррекции ошибок — библиотека libcorrect.

[Все группы операторов](../operators.ru.md)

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

- `code\channel\correct_convolutional_encode` — Закодировать блок данных свёрточным кодом и записать результат в `encoded`.
- `code\channel\correct_convolutional_encode_len` — Получить число выходных битов для сообщения длины `msg_len` байтов.
- `code\channel\correct_convolutional_sse_encode`
- `code\channel\correct_convolutional_sse_encode_len`
- `code\channel\correct_reed_solomon_encode` — Дополнить блок проверочными данными Reed–Solomon; `msg_length` не должен превышать ёмкость блока, например `223` для кода `(255,223)`.
- `code\channel\encode_rs_char`
- `code\channel\parity`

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

- `code\channel\correct_convolutional_decode` — Декодировать блок свёрточного кода с помощью контекста `conv`.
- `code\channel\correct_convolutional_decode_soft` — Декодировать свёрточный код после модуляции и демодуляции в 8-битные символы с мягким решением.
- `code\channel\correct_convolutional_sse_decode`
- `code\channel\correct_convolutional_sse_decode_soft`
- `code\channel\correct_reed_solomon_decode` — Декодировать полезные данные блока Reed–Solomon, содержащего данные и проверочные байты.
- `code\channel\correct_reed_solomon_decode_with_erasures` — Декодировать полезные данные блока Reed–Solomon с учётом стираний.
- `code\channel\decode_rs_char`

<a id="purpose-configuration"></a>
## Параметры кода и рабочая память

Контекст сохраняет параметры кодирования и рабочие массивы между блоками; создание и освобождение относятся к одному семейству.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `code\channel\chainback_viterbi27`
- `code\channel\chainback_viterbi29`
- `code\channel\chainback_viterbi39`
- `code\channel\chainback_viterbi615`
- `code\channel\delete_viterbi27`
- `code\channel\delete_viterbi29`
- `code\channel\delete_viterbi39`
- `code\channel\delete_viterbi615`
- `code\channel\update_viterbi27_blk`
- `code\channel\update_viterbi29_blk`
- `code\channel\update_viterbi39_blk`
- `code\channel\update_viterbi615_blk`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `code\channel\create_viterbi27`
- `code\channel\create_viterbi29`
- `code\channel\create_viterbi39`
- `code\channel\create_viterbi615`
- `code\channel\init_rs_char`
- `code\channel\init_viterbi27`
- `code\channel\init_viterbi29`
- `code\channel\init_viterbi39`
- `code\channel\init_viterbi615`
- `code\channel\correct_convolutional_create` — Выделить и инициализировать кодировщик-декодировщик свёрточного кода с заданными параметрами.
- `code\channel\correct_convolutional_sse_create`
- `code\channel\correct_reed_solomon_create` — Выделить и инициализировать кодировщик-декодировщик выбранного кода Reed–Solomon.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `code\channel\free_rs_char`
- `code\channel\correct_convolutional_destroy` — Освободить все ресурсы контекста свёрточного кода `conv`.
- `code\channel\correct_convolutional_sse_destroy`
- `code\channel\correct_reed_solomon_destroy` — Освободить ресурсы контекста Reed–Solomon `rs`.

[Все группы операторов](../operators.ru.md)
