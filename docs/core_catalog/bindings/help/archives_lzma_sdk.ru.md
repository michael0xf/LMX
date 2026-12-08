# archives:lzma_sdk — справка по методам

Закреплённая версия исходников: `26.06`. Лицензия: Общественное достояние с явным разрешением на неограниченное использование SDK.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_2ad73c6d2b3f9ad9"></a>
## `AesCbc_Decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ivAes` | `@UInt32` | Выровненная по 16 байтам рабочая память AES с IV или счётчиком, режимом ключа и развёрнутыми ключами раундов. † |
| `data` | `@Byte` | Выровненные по 16 байтам блоки данных, преобразуемые на месте выбранным режимом AES. † |
| `numBlocks` | `size_t` | Число 16-байтных блоков AES в буфере данных. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Decode ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`AesCbc_Decode`](../archive.lm2#L6337):**

```lm2
archive\lzma_sdk\AesCbc_Decode(input_ivAes input_data input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L48)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_942b95dff400e6b2"></a>
## `AesCbc_Decode_HW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ivAes` | `@UInt32` | Выровненная по 16 байтам рабочая память AES с IV или счётчиком, режимом ключа и развёрнутыми ключами раундов. † |
| `data` | `@Byte` | Выровненные по 16 байтам блоки данных, преобразуемые на месте выбранным режимом AES. † |
| `numBlocks` | `size_t` | Число 16-байтных блоков AES в буфере данных. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Decode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`AesCbc_Decode_HW`](../archive.lm2#L6344):**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW(input_ivAes input_data input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L52)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7a269f099b0dce42"></a>
## `AesCbc_Decode_HW_256`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ivAes` | `@UInt32` | Выровненная по 16 байтам рабочая память AES с IV или счётчиком, режимом ключа и развёрнутыми ключами раундов. † |
| `data` | `@Byte` | Выровненные по 16 байтам блоки данных, преобразуемые на месте выбранным режимом AES. † |
| `numBlocks` | `size_t` | Число 16-байтных блоков AES в буфере данных. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Decode_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`AesCbc_Decode_HW_256`](../archive.lm2#L6351):**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW_256(input_ivAes input_data input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L55)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6c112a4d19b29c3e"></a>
## `AesCbc_Encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ivAes` | `@UInt32` | Выровненная по 16 байтам рабочая память AES с IV или счётчиком, режимом ключа и развёрнутыми ключами раундов. † |
| `data` | `@Byte` | Выровненные по 16 байтам блоки данных, преобразуемые на месте выбранным режимом AES. † |
| `numBlocks` | `size_t` | Число 16-байтных блоков AES в буфере данных. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Encode ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`AesCbc_Encode`](../archive.lm2#L6358):**

```lm2
archive\lzma_sdk\AesCbc_Encode(input_ivAes input_data input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L47)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_27a1ccc3c5d43a84"></a>
## `AesCbc_Encode_HW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ivAes` | `@UInt32` | Выровненная по 16 байтам рабочая память AES с IV или счётчиком, режимом ключа и развёрнутыми ключами раундов. † |
| `data` | `@Byte` | Выровненные по 16 байтам блоки данных, преобразуемые на месте выбранным режимом AES. † |
| `numBlocks` | `size_t` | Число 16-байтных блоков AES в буфере данных. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCbc_Encode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`AesCbc_Encode_HW`](../archive.lm2#L6365):**

```lm2
archive\lzma_sdk\AesCbc_Encode_HW(input_ivAes input_data input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L51)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2676b74105034e19"></a>
## `AesCbc_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ivAes` | `@UInt32` | Pointer с выравниванием 16-byte на sequence iv+keyMode+roundKeys: UInt32[AES_NUM_IVMRK_WORDS] |
| `iv` | `@const_Byte` | Входной 16-байтный вектор инициализации, копируемый в рабочее состояние AES. † |

```c
void AesCbc_Init ( UInt32 * ivAes , const Byte * iv )
```

ivAes - 16-байтовый pointer на iv+keyMode+roundKeys последовательность: UInt32[AES_NUM_IVMRK_WORDS]

**Нативный результат:** `void`.

**Форма вызова [`AesCbc_Init`](../archive.lm2#L6398):**

```lm2
archive\lzma_sdk\AesCbc_Init(input_ivAes input_iv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L27) · [Aes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L28)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_20946b57b8db9665"></a>
## `AesCtr_Code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ivAes` | `@UInt32` | Выровненная по 16 байтам рабочая память AES с IV или счётчиком, режимом ключа и развёрнутыми ключами раундов. † |
| `data` | `@Byte` | Выровненные по 16 байтам блоки данных, преобразуемые на месте выбранным режимом AES. † |
| `numBlocks` | `size_t` | Число 16-байтных блоков AES в буфере данных. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCtr_Code ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`AesCtr_Code`](../archive.lm2#L6372):**

```lm2
archive\lzma_sdk\AesCtr_Code(input_ivAes input_data input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L49)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_05da4b3a9aca36f0"></a>
## `AesCtr_Code_HW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ivAes` | `@UInt32` | Выровненная по 16 байтам рабочая память AES с IV или счётчиком, режимом ключа и развёрнутыми ключами раундов. † |
| `data` | `@Byte` | Выровненные по 16 байтам блоки данных, преобразуемые на месте выбранным режимом AES. † |
| `numBlocks` | `size_t` | Число 16-байтных блоков AES в буфере данных. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCtr_Code_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`AesCtr_Code_HW`](../archive.lm2#L6379):**

```lm2
archive\lzma_sdk\AesCtr_Code_HW(input_ivAes input_data input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L53)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a0c674a8a37988a6"></a>
## `AesCtr_Code_HW_256`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ivAes` | `@UInt32` | Выровненная по 16 байтам рабочая память AES с IV или счётчиком, режимом ключа и развёрнутыми ключами раундов. † |
| `data` | `@Byte` | Выровненные по 16 байтам блоки данных, преобразуемые на месте выбранным режимом AES. † |
| `numBlocks` | `size_t` | Число 16-байтных блоков AES в буфере данных. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL AesCtr_Code_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`AesCtr_Code_HW_256`](../archive.lm2#L6386):**

```lm2
archive\lzma_sdk\AesCtr_Code_HW_256(input_ivAes input_data input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L56)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fc7b57454c26dcce"></a>
## `AesGenTables`

### Аргументы

Без аргументов.

**Тип результата LMX:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void AesGenTables ( void )
```

Вызовите AesGenTables один раз перед другими function AES.

**Нативный результат:** `EXTERN_C_BEGIN void`.

**Форма вызова [`AesGenTables`](../archive.lm2#L6744):**

```lm2
archive\lzma_sdk\AesGenTables()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [Aes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L13) · [Aes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L14)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7892b6e326a9b602"></a>
## `Aes_SetKey_Dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aes` | `@UInt32` | Выходная память с выравниванием 16 байтов для режима ключа и развёрнутых ключей раундов AES. † |
| `key` | `@const_Byte` | Входные байты ключа AES; keySize задаёт длину 16, 24 или 32 байта. † |
| `keySize` | `uint` | Длина или размер данных, на которые ссылается `key`. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL Aes_SetKey_Dec ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`Aes_SetKey_Dec`](../archive.lm2#L6412):**

```lm2
archive\lzma_sdk\Aes_SetKey_Dec(input_aes input_key input_keySize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L25)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d846925604349a1c"></a>
## `Aes_SetKey_Enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aes` | `@UInt32` | Выходная память с выравниванием 16 байтов для режима ключа и развёрнутых ключей раундов AES. † |
| `key` | `@const_Byte` | Входные байты ключа AES; keySize задаёт длину 16, 24 или 32 байта. † |
| `keySize` | `uint` | Длина или размер данных, на которые ссылается `key`. † |

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL Aes_SetKey_Enc ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`Aes_SetKey_Enc`](../archive.lm2#L6419):**

```lm2
archive\lzma_sdk\Aes_SetKey_Enc(input_aes input_key input_keySize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L24)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a840e354f802908e"></a>
## `AlignOffsetAlloc_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CAlignOffsetAlloc` | Обёртка распределителя с базовым распределителем, показателем выравнивания и смещением; для неё устанавливается интерфейс выделения. † |

```c
void AlignOffsetAlloc_CreateVTable ( CAlignOffsetAlloc * p )
```

**Нативный результат:** `void`.

**Форма вызова [`AlignOffsetAlloc_CreateVTable`](../archive.lm2#L6853):**

```lm2
archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L71) · [Alloc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L69)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_90914f9d3a13ff56"></a>
## `AutoResetEvent_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CAutoResetEvent` | Объект события синхронизации потоков. † |
| `signaled` | `int` | Должно ли событие изначально находиться в сигнальном состоянии. † |

**Тип результата LMX:** `WRes`.

```c
WRes AutoResetEvent_Create ( CAutoResetEvent * p , int signaled )
```

**Нативный результат:** `WRes`.

**Форма вызова [`AutoResetEvent_Create`](../archive.lm2#L5290):**

```lm2
archive\lzma_sdk\AutoResetEvent_Create(input_p input_signaled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L173)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_45ec1972e46fec82"></a>
## `AutoResetEvent_CreateNotSignaled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CAutoResetEvent` | Объект события синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes AutoResetEvent_CreateNotSignaled ( CAutoResetEvent * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`AutoResetEvent_CreateNotSignaled`](../archive.lm2#L6863):**

```lm2
archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L174)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_28d847c3263ec752"></a>
## `AutoResetEvent_OptCreate_And_Reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CAutoResetEvent` | Объект события синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes AutoResetEvent_OptCreate_And_Reset ( CAutoResetEvent * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`AutoResetEvent_OptCreate_And_Reset`](../archive.lm2#L6868):**

```lm2
archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L256)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a7fbb0305abbd0f6"></a>
## `Bcj2Dec_Decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CBcj2Dec` | Состояние декодера BCJ2 x86 с четырьмя входными потоками, выходными границами, адресом инструкции и вероятностями диапазонного декодирования. † |

**Тип результата LMX:** `SRes`.

```c
SRes Bcj2Dec_Decode ( CBcj2Dec * p )
```

**Результат:** SZ_OK
SZ_ERROR_DATA : if данные в стартовых byte 5 stream BCJ2_STREAM_RC неверны.

**Форма вызова [`Bcj2Dec_Decode`](../archive.lm2#L6879):**

```lm2
archive\lzma_sdk\Bcj2Dec_Decode(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Bcj2.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=ru#line-28)

Источник: [Bcj2.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L117) · [Bcj2.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L122) · [Bcj2.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3e211903061412d0"></a>
## `Bcj2Dec_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CBcj2Dec` | Состояние декодера BCJ2 x86 с четырьмя входными потоками, выходными границами, адресом инструкции и вероятностями диапазонного декодирования. † |

```c
void Bcj2Dec_Init ( CBcj2Dec * p )
```

Примечание. Bcj2Dec_Init() устанавливает (CBcj2Dec::ip = 0), если требуется свойство (ip != 0), вызывающая сторона должна установить CBcj2Dec::ip после Bcj2Dec_Init().

UInt32 bcj2_stats[256 + 2][2];

**Нативный результат:** `void`.

**Форма вызова [`Bcj2Dec_Init`](../archive.lm2#L6889):**

```lm2
archive\lzma_sdk\Bcj2Dec_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Bcj2.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=ru#line-16)

Источник: [Bcj2.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.c#L14) · [Bcj2.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L110) · [Bcj2.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L114) · [Bcj2.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8059e7128a56d11b"></a>
## `Bcj2Enc_Encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CBcj2Enc` | Состояние кодера BCJ2 x86 с позициями исходного и выходных потоков, состоянием преобразования ветвлений и вероятностями диапазонного кодера. † |

```c
void Bcj2Enc_Encode ( CBcj2Enc * p )
```

при выходе: p->State < BCJ2_NUM_STREAMS : нам нужно больше буферного пространства для output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : нам нужно больше данных во входном stream src (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : после полностью закодированного stream.

**Нативный результат:** `void`.

**Форма вызова [`Bcj2Enc_Encode`](../archive.lm2#L6901):**

```lm2
archive\lzma_sdk\Bcj2Enc_Encode(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bcj2.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L294) · [Bcj2.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L302) · [Bcj2.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L289)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_df1b693f0808e2ca"></a>
## `Bcj2Enc_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CBcj2Enc` | Состояние кодера BCJ2 x86 с позициями исходного и выходных потоков, состоянием преобразования ветвлений и вероятностями диапазонного кодера. † |

```c
void Bcj2Enc_Init ( CBcj2Enc * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Bcj2Enc_Init`](../archive.lm2#L6906):**

```lm2
archive\lzma_sdk\Bcj2Enc_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bcj2.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L291) · [Bcj2.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L289)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_eae20e335b424a73"></a>
## `BigAlloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Запрашиваемый размер выделения памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
void * BigAlloc ( size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`BigAlloc`](../archive.lm2#L7603):**

```lm2
archive\lzma_sdk\BigAlloc(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L53)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_81c2d4af3b85613f"></a>
## `BigFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@` | Блок памяти, освобождаемый соответствующим распределителем SDK. † |

```c
void BigFree ( void * address )
```

**Нативный результат:** `void`.

**Форма вызова [`BigFree`](../archive.lm2#L6809):**

```lm2
archive\lzma_sdk\BigFree(input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L54)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f66efaa964e1378f"></a>
## `Bt3Zip_MatchFinder_GetMatches`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `distances` | `@UInt32` | Выходная последовательность пар длины совпадения и обратного расстояния для текущей позиции. † |

**Тип результата LMX:** `@UInt32`.

```c
UInt32 * Bt3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )
```

**Нативный результат:** `UInt32 *`.

**Форма вызова [`Bt3Zip_MatchFinder_GetMatches`](../archive.lm2#L5677):**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_GetMatches(input_p input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L150)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f5de13fc57269c4c"></a>
## `Bt3Zip_MatchFinder_Skip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `num` | `UInt32` | Число пропускаемых входных позиций с обновлением истории поиска совпадений. † |

```c
void Bt3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )
```

**Нативный результат:** `void`.

**Форма вызова [`Bt3Zip_MatchFinder_Skip`](../archive.lm2#L5628):**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_Skip(input_p input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L153)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0c38f24d9a2682f0"></a>
## `Buf_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CBuf` | Описание буфера с указателем на байты и размером выделенной памяти. † |
| `size` | `size_t` | Число байтов, выделяемых для данных буфера. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `int`.

```c
int Buf_Create ( CBuf * p , size_t size , ISzAllocPtr alloc )
```

**Нативный результат:** `int`.

**Форма вызова [`Buf_Create`](../archive.lm2#L5315):**

```lm2
archive\lzma_sdk\Buf_Create(input_p input_size input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zBuf.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-14)

Источник: [7zBuf.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L18) · [7zBuf.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L15)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1b70b6dc7a2d51c0"></a>
## `Buf_Free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CBuf` | Описание буфера с указателем на байты и размером выделенной памяти. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void Buf_Free ( CBuf * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`Buf_Free`](../archive.lm2#L5301):**

```lm2
archive\lzma_sdk\Buf_Free(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zBuf.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-31)

Источник: [7zBuf.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L19) · [7zBuf.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L15)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_63c5cf29c35b6006"></a>
## `Buf_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CBuf` | Описание буфера с указателем на байты и размером выделенной памяти. † |

```c
void Buf_Init ( CBuf * p )
```

7zBuf.c — Байтовый buffer 2017-04-03 : Игорь Павлов: Общественное достояние

**Нативный результат:** `void`.

**Форма вызова [`Buf_Init`](../archive.lm2#L6916):**

```lm2
archive\lzma_sdk\Buf_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zBuf.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf.c&lang=ru#line-8)

Источник: [7zBuf.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.c#L1) · [7zBuf.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L17) · [7zBuf.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L15)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c582f59ae58c28ad"></a>
## `CPU_IsSupported_AES`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_AES ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_AES`](../archive.lm2#L6646):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AES()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [CpuArch.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-459) · [CpuArch.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-855)

Источник: [CpuArch.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L679)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_52cfaa9f009e8a94"></a>
## `CPU_IsSupported_AVX`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_AVX ( void )
```

#define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_AVX`](../archive.lm2#L6654):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-646)

Источник: [CpuArch.c:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L638) · [CpuArch.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L680)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a47506ef3bc93ebb"></a>
## `CPU_IsSupported_AVX2`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_AVX2 ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_AVX2`](../archive.lm2#L6659):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-706)

Источник: [CpuArch.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L681)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d7824457f35ea9ff"></a>
## `CPU_IsSupported_AVX512F_AVX512VL`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_AVX512F_AVX512VL ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_AVX512F_AVX512VL`](../archive.lm2#L6664):**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-722)

Источник: [CpuArch.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L682)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f04d01dd518d977e"></a>
## `CPU_IsSupported_CMOV`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_CMOV ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_CMOV`](../archive.lm2#L6669):**

```lm2
archive\lzma_sdk\CPU_IsSupported_CMOV()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-421)

Источник: [CpuArch.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L684)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_95ae6796c331c2a8"></a>
## `CPU_IsSupported_CRC32`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_CRC32 ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_CRC32`](../archive.lm2#L6674):**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRC32()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [CpuArch.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-787) · [CpuArch.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-825)

Источник: [CpuArch.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_565a367ae57cb878"></a>
## `CPU_IsSupported_CRYPTO`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_CRYPTO ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_CRYPTO`](../archive.lm2#L6679):**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRYPTO()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-788)

Источник: [CpuArch.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L699)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c8150c777608f132"></a>
## `CPU_IsSupported_NEON`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_NEON ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_NEON`](../archive.lm2#L6684):**

```lm2
archive\lzma_sdk\CPU_IsSupported_NEON()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [CpuArch.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-789) · [CpuArch.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-830) · [CpuArch.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-904) · [CpuArch.c:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-920)

Источник: [CpuArch.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L696)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7c7518aadd760ace"></a>
## `CPU_IsSupported_PageGB`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_PageGB ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_PageGB`](../archive.lm2#L6689):**

```lm2
archive\lzma_sdk\CPU_IsSupported_PageGB()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-767)

Источник: [CpuArch.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L691)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c05ee90bf75eca6f"></a>
## `CPU_IsSupported_SHA`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SHA ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_SHA`](../archive.lm2#L6694):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-474)

Источник: [CpuArch.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4a61c69e3932e676"></a>
## `CPU_IsSupported_SHA1`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SHA1 ( void )
```

BoolInt CPU_IsSupported_SHA3(void) {возврат z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_SHA1`](../archive.lm2#L6700):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA1()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-853)

Источник: [CpuArch.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L840) · [CpuArch.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_604b8db1da78dfef"></a>
## `CPU_IsSupported_SHA2`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SHA2 ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_SHA2`](../archive.lm2#L6705):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-854)

Источник: [CpuArch.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d09769f6217928f5"></a>
## `CPU_IsSupported_SHA512`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SHA512 ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_SHA512`](../archive.lm2#L6710):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA512()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [CpuArch.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-488) · [CpuArch.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-835)

Источник: [CpuArch.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9da3ab7cee06be3a"></a>
## `CPU_IsSupported_SSE`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SSE ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_SSE`](../archive.lm2#L6715):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-429)

Источник: [CpuArch.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L685)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4af4cf51e493b35e"></a>
## `CPU_IsSupported_SSE2`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SSE2 ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_SSE2`](../archive.lm2#L6720):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-438)

Источник: [CpuArch.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L686)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ffccfa8f4b710e81"></a>
## `CPU_IsSupported_SSE41`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SSE41 ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_SSE41`](../archive.lm2#L6725):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE41()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-469)

Источник: [CpuArch.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L688)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bb2ed2a38975b3de"></a>
## `CPU_IsSupported_SSSE3`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_SSSE3 ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_SSSE3`](../archive.lm2#L6730):**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSSE3()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-464)

Источник: [CpuArch.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L687)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8010c6263cdb9338"></a>
## `CPU_IsSupported_VAES_AVX2`

### Аргументы

Без аргументов.

**Тип результата LMX:** `BoolInt`.

```c
BoolInt CPU_IsSupported_VAES_AVX2 ( void )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`CPU_IsSupported_VAES_AVX2`](../archive.lm2#L6735):**

```lm2
archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [CpuArch.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-750)

Источник: [CpuArch.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L683)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bdf8aa0eb25c6746"></a>
## `Crc64GenerateTable`

### Аргументы

Без аргументов.

**Тип результата LMX:** `EXTERN_C_BEGIN_void_Z7_FASTCALL`.

```c
EXTERN_C_BEGIN void Z7_FASTCALL Crc64GenerateTable ( void )
```

внешний UInt64 g_Crc64Table[];

**Нативный результат:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Форма вызова [`Crc64GenerateTable`](../archive.lm2#L6759):**

```lm2
archive\lzma_sdk\Crc64GenerateTable()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [XzCrc64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L13) · [XzCrc64.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d653177390a6a770"></a>
## `Crc64Update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `UInt64` | Текущее накопленное значение CRC, обновляемое указанными байтами. † |
| `data` | `const_void_ptr` | Входные байты для расчёта CRC. † |
| `size` | `size_t` | Число входных байтов для CRC. † |

**Тип результата LMX:** `UInt64_Z7_FASTCALL`.

```c
UInt64 Z7_FASTCALL Crc64Update ( UInt64 crc , const void * data , size_t size )
```

#define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

**Нативный результат:** `UInt64 Z7_FASTCALL`.

**Форма вызова [`Crc64Update`](../archive.lm2#L4941):**

```lm2
archive\lzma_sdk\Crc64Update(input_crc input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzCrc64.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L19) · [XzCrc64.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bbee104113a18a45"></a>
## `CrcCalc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Входные байты для расчёта CRC. † |
| `size` | `size_t` | Число входных байтов для CRC. † |

**Тип результата LMX:** `UInt32_Z7_FASTCALL`.

```c
UInt32 Z7_FASTCALL CrcCalc ( const void * data , size_t size )
```

**Нативный результат:** `UInt32 Z7_FASTCALL`.

**Форма вызова [`CrcCalc`](../archive.lm2#L4980):**

```lm2
archive\lzma_sdk\CrcCalc(input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zCrc.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=ru#line-298)

Источник: [7zCrc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_191acfa161c0b61d"></a>
## `CrcGenerateTable`

### Аргументы

Без аргументов.

**Тип результата LMX:** `void_Z7_FASTCALL`.

```c
void Z7_FASTCALL CrcGenerateTable ( void )
```

Вызовите CrcGenerateTable один раз перед другими function CRC.

**Нативный результат:** `void Z7_FASTCALL`.

**Форма вызова [`CrcGenerateTable`](../archive.lm2#L6800):**

```lm2
archive\lzma_sdk\CrcGenerateTable()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [7zCrc.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=ru#line-308)

Источник: [7zCrc.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L13) · [7zCrc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ab260654a8551074"></a>
## `CrcUpdate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `UInt32` | Текущее накопленное значение CRC, обновляемое указанными байтами. † |
| `data` | `const_void_ptr` | Входные байты для расчёта CRC. † |
| `size` | `size_t` | Число входных байтов для CRC. † |

**Тип результата LMX:** `UInt32_Z7_FASTCALL`.

```c
UInt32 Z7_FASTCALL CrcUpdate ( UInt32 crc , const void * data , size_t size )
```

**Нативный результат:** `UInt32 Z7_FASTCALL`.

**Форма вызова [`CrcUpdate`](../archive.lm2#L4900):**

```lm2
archive\lzma_sdk\CrcUpdate(input_crc input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zCrc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f75c164ad7ec90b1"></a>
## `CriticalSection_Delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cs` | `@CCriticalSection` | Объект синхронизации критической секции. † |

```c
void CriticalSection_Delete ( CCriticalSection * cs )
```

**Нативный результат:** `void`.

**Форма вызова [`CriticalSection_Delete`](../archive.lm2#L6925):**

```lm2
archive\lzma_sdk\CriticalSection_Delete(input_cs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L247)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2c069425a15a5aea"></a>
## `CriticalSection_Enter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cs` | `@CCriticalSection` | Объект синхронизации критической секции. † |

```c
void CriticalSection_Enter ( CCriticalSection * cs )
```

**Нативный результат:** `void`.

**Форма вызова [`CriticalSection_Enter`](../archive.lm2#L6930):**

```lm2
archive\lzma_sdk\CriticalSection_Enter(input_cs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L248)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0e29c4cc0e1cc50d"></a>
## `CriticalSection_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CCriticalSection` | Объект синхронизации критической секции. † |

**Тип результата LMX:** `WRes`.

```c
WRes CriticalSection_Init ( CCriticalSection * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`CriticalSection_Init`](../archive.lm2#L6944):**

```lm2
archive\lzma_sdk\CriticalSection_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L187)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_154423e34bfa02f4"></a>
## `CriticalSection_Leave`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cs` | `@CCriticalSection` | Объект синхронизации критической секции. † |

```c
void CriticalSection_Leave ( CCriticalSection * cs )
```

**Нативный результат:** `void`.

**Форма вызова [`CriticalSection_Leave`](../archive.lm2#L6935):**

```lm2
archive\lzma_sdk\CriticalSection_Leave(input_cs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L249)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_144eadfc0744a1b0"></a>
## `Delta_Decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@Byte` | Сохраняемая 256-байтная история дельта-фильтра, инициализируемая перед обработкой и обновляемая между блоками. † |
| `delta` | `uint` | Расстояние в байтах до предыдущего значения дельта-предиктора: от 1 до 256. † |
| `data` | `@Byte` | Байты данных, преобразуемые на месте между исходными значениями и дельта-разностями. † |
| `size` | `SizeT` | Число байтов, преобразуемых этим вызовом дельта-фильтра. † |

```c
void Delta_Decode ( Byte * state , unsigned delta , Byte * data , SizeT size )
```

**Нативный результат:** `void`.

**Форма вызова [`Delta_Decode`](../archive.lm2#L5270):**

```lm2
archive\lzma_sdk\Delta_Decode(input_state input_delta input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Delta.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=ru#line-89)

Источник: [Delta.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L15)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bc446e375607c66a"></a>
## `Delta_Encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@Byte` | Сохраняемая 256-байтная история дельта-фильтра, инициализируемая перед обработкой и обновляемая между блоками. † |
| `delta` | `uint` | Расстояние в байтах до предыдущего значения дельта-предиктора: от 1 до 256. † |
| `data` | `@Byte` | Байты данных, преобразуемые на месте между исходными значениями и дельта-разностями. † |
| `size` | `SizeT` | Число байтов, преобразуемых этим вызовом дельта-фильтра. † |

```c
void Delta_Encode ( Byte * state , unsigned delta , Byte * data , SizeT size )
```

**Нативный результат:** `void`.

**Форма вызова [`Delta_Encode`](../archive.lm2#L5278):**

```lm2
archive\lzma_sdk\Delta_Encode(input_state input_delta input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Delta.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=ru#line-16)

Источник: [Delta.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L14)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a5ff9fe9acfe68f4"></a>
## `Delta_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@Byte` | Сохраняемая 256-байтная история дельта-фильтра, инициализируемая перед обработкой и обновляемая между блоками. † |

**Тип результата LMX:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void Delta_Init ( Byte * state )
```

Delta.h — Дельта-конвертер 2023-03-03 : Игорь Павлов: Общественное достояние

Delta.c -- Дельта-конвертер 2021-02-09 : Игорь Павлов : Public Domain

**Нативный результат:** `EXTERN_C_BEGIN void`.

**Форма вызова [`Delta_Init`](../archive.lm2#L6844):**

```lm2
archive\lzma_sdk\Delta_Init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Delta.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=ru#line-8)

Источник: [Delta.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.c#L1) · [Delta.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L1) · [Delta.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L13)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c48af674e304c716"></a>
## `DynBuf_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CDynBuf` | Растущий байтовый буфер с памятью данных, вместимостью и текущей позицией записи. † |

```c
void DynBuf_Construct ( CDynBuf * p )
```

7zBuf2.c -- Байтовый buffer 2017-04-03 : Игорь Павлов : Общественное достояние

**Нативный результат:** `void`.

**Форма вызова [`DynBuf_Construct`](../archive.lm2#L6954):**

```lm2
archive\lzma_sdk\DynBuf_Construct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zBuf2.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-10)

Источник: [7zBuf2.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf2.c#L1) · [7zBuf.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L28) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_80f32b08facb9c83"></a>
## `DynBuf_Free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CDynBuf` | Растущий байтовый буфер с памятью данных, вместимостью и текущей позицией записи. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void DynBuf_Free ( CDynBuf * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`DynBuf_Free`](../archive.lm2#L5326):**

```lm2
archive\lzma_sdk\DynBuf_Free(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zBuf2.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-46)

Источник: [7zBuf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L31) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_14104f65dd6358ab"></a>
## `DynBuf_SeekToBeg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CDynBuf` | Растущий байтовый буфер с памятью данных, вместимостью и текущей позицией записи. † |

```c
void DynBuf_SeekToBeg ( CDynBuf * p )
```

**Нативный результат:** `void`.

**Форма вызова [`DynBuf_SeekToBeg`](../archive.lm2#L6959):**

```lm2
archive\lzma_sdk\DynBuf_SeekToBeg(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zBuf2.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-17)

Источник: [7zBuf.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L29) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_98a720ba8fdfaefb"></a>
## `DynBuf_Write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CDynBuf` | Растущий байтовый буфер с памятью данных, вместимостью и текущей позицией записи. † |
| `buf` | `@const_Byte` | Исходные байты, записываемые с текущей позиции динамического буфера. † |
| `size` | `size_t` | Число исходных байтов, копируемых в динамический буфер. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `int`.

```c
int DynBuf_Write ( CDynBuf * p , const Byte * buf , size_t size , ISzAllocPtr alloc )
```

**Нативный результат:** `int`.

**Форма вызова [`DynBuf_Write`](../archive.lm2#L5342):**

```lm2
archive\lzma_sdk\DynBuf_Write(input_p input_buf input_size input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zBuf2.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zBuf2.c&lang=ru#line-22)

Источник: [7zBuf.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L30) · [7zBuf.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L26)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_019441e4d53cf820"></a>
## `Event_Close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CEvent` | Объект события синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes Event_Close ( CEvent * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Event_Close`](../archive.lm2#L6969):**

```lm2
archive\lzma_sdk\Event_Close(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L218)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a6c750fdea97b767"></a>
## `Event_Reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CEvent` | Объект события синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes Event_Reset ( CEvent * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Event_Reset`](../archive.lm2#L6974):**

```lm2
archive\lzma_sdk\Event_Reset(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L170)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_42860ba0a64c2595"></a>
## `Event_Set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CEvent` | Объект события синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes Event_Set ( CEvent * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Event_Set`](../archive.lm2#L6979):**

```lm2
archive\lzma_sdk\Event_Set(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1ccd7fff138dfe5b"></a>
## `Event_Wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CEvent` | Объект события синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes Event_Wait ( CEvent * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Event_Wait`](../archive.lm2#L6984):**

```lm2
archive\lzma_sdk\Event_Wait(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1ae921a255d716a5"></a>
## `FileInStream_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CFileInStream` | Адаптер позиционируемого ввода с файловым дескриптором, функциями ISeekInStream и последним системным результатом ввода-вывода. † |

```c
void FileInStream_CreateVTable ( CFileInStream * p )
```

**Нативный результат:** `void`.

**Форма вызова [`FileInStream_CreateVTable`](../archive.lm2#L6993):**

```lm2
archive\lzma_sdk\FileInStream_CreateVTable(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-423)

Источник: [7zFile.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L77) · [7zFile.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L75)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e5c38d8c75813511"></a>
## `FileOutStream_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CFileOutStream` | Адаптер вывода с файловым дескриптором, функциями ISeqOutStream и последним системным результатом ввода-вывода. † |

```c
void FileOutStream_CreateVTable ( CFileOutStream * p )
```

**Нативный результат:** `void`.

**Форма вызова [`FileOutStream_CreateVTable`](../archive.lm2#L7002):**

```lm2
archive\lzma_sdk\FileOutStream_CreateVTable(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-440)

Источник: [7zFile.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L87) · [7zFile.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L85)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ba03e4c3ec966d20"></a>
## `FileSeqInStream_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CFileSeqInStream` | Адаптер последовательного ввода с файловым дескриптором, функциями ISeqInStream и последним системным результатом ввода-вывода. † |

```c
void FileSeqInStream_CreateVTable ( CFileSeqInStream * p )
```

**Нативный результат:** `void`.

**Форма вызова [`FileSeqInStream_CreateVTable`](../archive.lm2#L7011):**

```lm2
archive\lzma_sdk\FileSeqInStream_CreateVTable(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-399)

Источник: [7zFile.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L67) · [7zFile.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L65)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bfcf00c1bb1e0d60"></a>
## `File_Close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |

**Тип результата LMX:** `WRes`.

```c
WRes File_Close ( CSzFile * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`File_Close`](../archive.lm2#L7386):**

```lm2
archive\lzma_sdk\File_Close(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-115)

Источник: [7zFile.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L46)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cef4c69fcb86a3ed"></a>
## `File_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |

```c
void File_Construct ( CSzFile * p )
```

function ReadFile и WriteFile в Windows имеют BUG: если вы читаете или записываете 64 МБ или более (вероятно, min_failure_size = 64 МБ - 32 КБ + 1) из/в сетевой файл, он возвращает ERROR_NO_SYSTEM_RESOURCES (недостаточно системных ресурсов для завершения запрошенной службы). Вероятно в какой-то версии Windows проблемы с другими размерами: для 32 MB (, возможно, и для 16 MB). , а сообщение может быть "Network connection was lost".

**Нативный результат:** `void`.

**Форма вызова [`File_Construct`](../archive.lm2#L7398):**

```lm2
archive\lzma_sdk\File_Construct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-40)

Источник: [7zFile.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.c#L26) · [7zFile.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L37)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1c281f14de85fefe"></a>
## `File_GetLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |
| `length` | `@UInt64` | Получает длину файла в байтах. † |

**Тип результата LMX:** `WRes`.

```c
WRes File_GetLength ( CSzFile * p , UInt64 * length )
```

**Нативный результат:** `WRes`.

**Форма вызова [`File_GetLength`](../archive.lm2#L5955):**

```lm2
archive\lzma_sdk\File_GetLength(input_p input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-344)

Источник: [7zFile.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L55)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_88b7ec68c55a7bc7"></a>
## `File_Read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |
| `data` | `@` | Буфер назначения для читаемых байтов файла. † |
| `size` | `@size_t` | Запрашиваемое число байтов на входе; получает фактически прочитанное число. † |

**Тип результата LMX:** `WRes`.

```c
WRes File_Read ( CSzFile * p , void * data , size_t * size )
```

читает max(*size, оставшийся размер файла) byte

**Нативный результат:** `WRes`.

**Форма вызова [`File_Read`](../archive.lm2#L5970):**

```lm2
archive\lzma_sdk\File_Read(input_p input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-155)

Источник: [7zFile.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L48) · [7zFile.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L49)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8adcec46ac4d9fed"></a>
## `File_Seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |
| `pos` | `@Int64` | Запрошенное смещение в байтах относительно origin; получает итоговую абсолютную позицию файла. † |
| `origin` | `ESzSeek` | Начало отсчёта смещения: начало файла, текущая позиция либо конец. † |

**Тип результата LMX:** `WRes`.

```c
WRes File_Seek ( CSzFile * p , Int64 * pos , ESzSeek origin )
```

**Нативный результат:** `WRes`.

**Форма вызова [`File_Seek`](../archive.lm2#L5943):**

```lm2
archive\lzma_sdk\File_Seek(input_p input_pos input_origin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-283)

Источник: [7zFile.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L54)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2ac31661116890ca"></a>
## `File_Write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |
| `data` | `const_void_ptr` | Исходные байты для записи в файл. † |
| `size` | `@size_t` | Запрашиваемое число байтов на входе; получает фактически записанное число. † |

**Тип результата LMX:** `WRes`.

```c
WRes File_Write ( CSzFile * p , const void * data , size_t * size )
```

записывает *размер в byte

**Нативный результат:** `WRes`.

**Форма вызова [`File_Write`](../archive.lm2#L5929):**

```lm2
archive\lzma_sdk\File_Write(input_p input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-221)

Источник: [7zFile.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L51) · [7zFile.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L52)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_76e59a883c275a6a"></a>
## `GetMatchesSpec1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lenLimit` | `UInt32` | Максимальное число сравниваемых байтов кандидата совпадения. † |
| `curMatch` | `UInt32` | Позиция кандидата в истории, с которой начинается поиск по дереву совпадений. † |
| `pos` | `UInt32` | Логическая текущая входная позиция для вычисления обратных расстояний. † |
| `buffer` | `@const_Byte` | Указатель на текущие входные байты, сравниваемые с предыдущими позициями истории. † |
| `son` | `@CLzRef` | Изменяемый массив ссылок на дочерние узлы двоичного дерева позиций истории. † |
| `_cyclicBufferPos` | `size_t` | Текущий слот кольцевого буфера ссылок истории. † |
| `_cyclicBufferSize` | `UInt32` | Число слотов кольцевой истории, равное historySize + 1. † |
| `_cutValue` | `UInt32` | Предел числа проверяемых ссылок дерева кандидатов при этом поиске. † |
| `distances` | `@UInt32` | Выходная последовательность пар длины совпадения и обратного расстояния для текущей позиции. † |
| `maxLen` | `UInt32` | Длина уже найденного лучшего совпадения; новые выдаваемые совпадения должны улучшать её. † |

**Тип результата LMX:** `@UInt32`.

```c
UInt32 * GetMatchesSpec1 ( UInt32 lenLimit , UInt32 curMatch , UInt32 pos , const Byte * buffer , CLzRef * son , size_t _cyclicBufferPos , UInt32 _cyclicBufferSize , UInt32 _cutValue , UInt32 * distances , UInt32 maxLen )
```

**Нативный результат:** `UInt32 *`.

**Форма вызова [`GetMatchesSpec1`](../archive.lm2#L4874):**

```lm2
archive\lzma_sdk\GetMatchesSpec1(input_lenLimit input_curMatch input_pos input_buffer input_son input__cyclicBufferPos input__cyclicBufferSize input__cutValue input_distances input_maxLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L117)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_231a075e47eb45ea"></a>
## `HandlePtr_Close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `@HANDLE` | Адрес дескриптора операционной системы для закрытия и обновления. † |

**Тип результата LMX:** `Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER_Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER_EXTERN_C_BEGIN_WRes`.

```c
Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes HandlePtr_Close ( HANDLE * h )
```

#pragma message(" ==== _GNU_SOURCE set") нам нужен _GNU_SOURCE для cpu_set_t, если мы компилируем для MUSL

**Нативный результат:** `Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes`.

**Форма вызова [`HandlePtr_Close`](../archive.lm2#L7509):**

```lm2
archive\lzma_sdk\HandlePtr_Close(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L21) · [Threads.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L41)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0e9f6d0a4fac6cf0"></a>
## `Handle_WaitObject`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `HANDLE` | Дескриптор объекта синхронизации или потока, перехода которого в сигнальное или завершённое состояние ожидают. † |

**Тип результата LMX:** `WRes`.

```c
WRes Handle_WaitObject ( HANDLE h )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Handle_WaitObject`](../archive.lm2#L3971):**

```lm2
archive\lzma_sdk\Handle_WaitObject(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L42)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5d5cb52426b75b50"></a>
## `Hc3Zip_MatchFinder_GetMatches`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `distances` | `@UInt32` | Выходная последовательность пар длины совпадения и обратного расстояния для текущей позиции. † |

**Тип результата LMX:** `@UInt32`.

```c
UInt32 * Hc3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )
```

**Нативный результат:** `UInt32 *`.

**Форма вызова [`Hc3Zip_MatchFinder_GetMatches`](../archive.lm2#L5683):**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_GetMatches(input_p input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L151)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3dc5590b434607c3"></a>
## `Hc3Zip_MatchFinder_Skip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `num` | `UInt32` | Число пропускаемых входных позиций с обновлением истории поиска совпадений. † |

```c
void Hc3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )
```

**Нативный результат:** `void`.

**Форма вызова [`Hc3Zip_MatchFinder_Skip`](../archive.lm2#L5634):**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_Skip(input_p input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L154)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c92c38cdfc7401b4"></a>
## `HeapSort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@UInt32` | Массив беззнаковых 32-битных значений, сортируемый на месте. † |
| `size` | `size_t` | Число сортируемых 32-битных элементов массива. † |

**Тип результата LMX:** `EXTERN_C_BEGIN_void_Z7_FASTCALL`.

```c
EXTERN_C_BEGIN void Z7_FASTCALL HeapSort ( UInt32 * p , size_t size )
```

Sort.h — function сортировки: Игорь Павлов: Public Domain

**Нативный результат:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Форма вызова [`HeapSort`](../archive.lm2#L6442):**

```lm2
archive\lzma_sdk\HeapSort(input_p input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sort.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L1) · [Sort.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L11)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9230b9fb3288f6ac"></a>
## `InFile_Open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |
| `name` | `const_char_ptr` | Путь файловой системы, открываемый для ввода или вывода; вариант W принимает широкие символы. † |

**Тип результата LMX:** `WRes`.

```c
WRes InFile_Open ( CSzFile * p , const char * name )
```

**Нативный результат:** `WRes`.

**Форма вызова [`InFile_Open`](../archive.lm2#L5908):**

```lm2
archive\lzma_sdk\InFile_Open(input_p input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-86)

Источник: [7zFile.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b9e19c1fd3036a0a"></a>
## `InFile_OpenW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |
| `name` | `@const_WCHAR` | Путь файловой системы, открываемый для ввода или вывода; вариант W принимает широкие символы. † |

**Тип результата LMX:** `WRes`.

```c
WRes InFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Нативный результат:** `WRes`.

**Форма вызова [`InFile_OpenW`](../archive.lm2#L5982):**

```lm2
archive\lzma_sdk\InFile_OpenW(input_p input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-111)

Источник: [7zFile.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L43)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b50c3dff15bacb2e"></a>
## `InterlockedDecrement`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addend` | `@LONG_volatile` | Общее целое значение, атомарно увеличиваемое или уменьшаемое на единицу. † |

**Тип результата LMX:** `LONG`.

```c
LONG InterlockedDecrement ( LONG volatile * addend )
```

**Нативный результат:** `LONG`.

**Форма вызова [`InterlockedDecrement`](../archive.lm2#L7519):**

```lm2
archive\lzma_sdk\InterlockedDecrement(input_addend)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L252)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8619afe34679b9b0"></a>
## `InterlockedIncrement`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addend` | `@LONG_volatile` | Общее целое значение, атомарно увеличиваемое или уменьшаемое на единицу. † |

**Тип результата LMX:** `LONG`.

```c
LONG InterlockedIncrement ( LONG volatile * addend )
```

**Нативный результат:** `LONG`.

**Форма вызова [`InterlockedIncrement`](../archive.lm2#L7524):**

```lm2
archive\lzma_sdk\InterlockedIncrement(input_addend)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0c8db74485af222b"></a>
## `LoadSecurityDlls`

### Аргументы

Без аргументов.

```c
void LoadSecurityDlls ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`LoadSecurityDlls`](../archive.lm2#L6774):**

```lm2
archive\lzma_sdk\LoadSecurityDlls()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [DllSecur.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_601d0a1570807f6a"></a>
## `LookInStream_LookRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `buf` | `@` | Буфер назначения для байтов из входного потока с предварительным просмотром. † |
| `size` | `@size_t` | Максимальное запрошенное число байтов на входе; заменяется числом скопированных и потреблённых байтов предварительного просмотра. † |

**Тип результата LMX:** `SRes`.

```c
SRes LookInStream_LookRead ( ILookInStreamPtr stream , void * buf , size_t * size )
```

**Нативный результат:** `SRes`.

**Форма вызова [`LookInStream_LookRead`](../archive.lm2#L4729):**

```lm2
archive\lzma_sdk\LookInStream_LookRead(input_stream input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zStream.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-67)

Источник: [7zTypes.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L402)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5d8f69b62c82dc20"></a>
## `LookInStream_Read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `buf` | `@` | Буфер назначения для байтов из входного потока с предварительным просмотром. † |
| `size` | `size_t` | Точное число читаемых байтов; преждевременный конец считается ошибкой. † |

**Тип результата LMX:** `SRes`.

```c
SRes LookInStream_Read ( ILookInStreamPtr stream , void * buf , size_t size )
```

**Нативный результат:** `SRes`.

**Форма вызова [`LookInStream_Read`](../archive.lm2#L4743):**

```lm2
archive\lzma_sdk\LookInStream_Read(input_stream input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zStream.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-91)

Источник: [7zTypes.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L407)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_56f634c61f74c9bb"></a>
## `LookInStream_Read2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `buf` | `@` | Буфер назначения для байтов из входного потока с предварительным просмотром. † |
| `size` | `size_t` | Точное число читаемых байтов; преждевременный конец считается ошибкой. † |
| `errorType` | `SRes` | Код ошибки при завершении потока до чтения запрошенного числа байтов. † |

**Тип результата LMX:** `SRes`.

```c
SRes LookInStream_Read2 ( ILookInStreamPtr stream , void * buf , size_t size , SRes errorType )
```

читает через ILookInStream::Read

**Нативный результат:** `SRes`.

**Форма вызова [`LookInStream_Read2`](../archive.lm2#L4760):**

```lm2
archive\lzma_sdk\LookInStream_Read2(input_stream input_buf input_size input_errorType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zStream.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-77)

Источник: [7zTypes.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L405) · [7zTypes.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L406)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_abcac241f253cb48"></a>
## `LookInStream_SeekTo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `offset` | `UInt64` | Абсолютное смещение в байтах для перехода во входном потоке. † |

**Тип результата LMX:** `SRes`.

```c
SRes LookInStream_SeekTo ( ILookInStreamPtr stream , UInt64 offset )
```

**Нативный результат:** `SRes`.

**Форма вызова [`LookInStream_SeekTo`](../archive.lm2#L4715):**

```lm2
archive\lzma_sdk\LookInStream_SeekTo(input_stream input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zStream.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-61)

Источник: [7zTypes.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L403)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e185c0c5cb4c4dcc"></a>
## `LookToRead2_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLookToRead2` | Адаптер предварительного просмотра с исходным позиционируемым потоком, пользовательским буфером, числом накопленных байтов и позицией чтения. † |
| `lookahead` | `int` | Выбирает, будет ли Look предварительно читать дополнительные байты либо ограничится запрошенным объёмом. † |

```c
void LookToRead2_CreateVTable ( CLookToRead2 * p , int lookahead )
```

**Нативный результат:** `void`.

**Форма вызова [`LookToRead2_CreateVTable`](../archive.lm2#L5353):**

```lm2
archive\lzma_sdk\LookToRead2_CreateVTable(input_p input_lookahead)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zStream.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-167)

Источник: [7zTypes.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L423) · [7zTypes.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L421)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_83e70464d4cc3ad9"></a>
## `LzFindPrepare`

### Аргументы

Без аргументов.

```c
void LzFindPrepare ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`LzFindPrepare`](../archive.lm2#L6779):**

```lm2
archive\lzma_sdk\LzFindPrepare()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [LzFind.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2564707aa1fc50d4"></a>
## `Lzma2DecMtProps_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzma2DecMtProps` | Настройки декодера LZMA2: размеры однопоточных буферов и необязательные ограничения потоков и блоков параллельного режима. † |

```c
void Lzma2DecMtProps_Init ( CLzma2DecMtProps * p )
```

инициализация в однопоточном режиме

**Нативный результат:** `void`.

**Форма вызова [`Lzma2DecMtProps_Init`](../archive.lm2#L7030):**

```lm2
archive\lzma_sdk\Lzma2DecMtProps_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L24) · [Lzma2DecMt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L25) · [Lzma2DecMt.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L22)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_74f1966981851baf"></a>
## `Lzma2DecMt_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `allocMid` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `CLzma2DecMtHandle`.

```c
CLzma2DecMtHandle Lzma2DecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )
```

Z7_DECLARE_HANDLE(CLzma2DecMtHandle)

**Нативный результат:** `CLzma2DecMtHandle`.

**Форма вызова [`Lzma2DecMt_Create`](../archive.lm2#L4088):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Create(input_alloc input_allocMid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L43) · [Lzma2DecMt.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L45)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_69d76e2ac2570be0"></a>
## `Lzma2DecMt_Decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzma2DecMtHandle` | Дескриптор декодера LZMA2, координирующего потоковый вход, распаковку блоков и необязательные рабочие потоки. † |
| `prop` | `Byte` | Закодированный байт свойства размера словаря LZMA2. † |
| `props` | `@const_CLzma2DecMtProps` | Настройки декодера LZMA2: размеры однопоточных буферов и необязательные ограничения потоков и блоков параллельного режима. † |
| `outStream` | `ISeqOutStreamPtr` | Интерфейс выходного потока закодированных или декодированных байтов. † |
| `outDataSize` | `@const_UInt64` | NULL означает, что значение не задано |
| `finishMode` | `int` | 0 — частичная распаковка разрешена; 1 — lzma2 stream должен быть завершён |
| `inStream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `inProcessed` | `@UInt64` | Выходное число сжатых байтов, обработанных из входного потока. † |
| `isMT` | `@int` | Выход: (*isMT == 0), если использовалось декодирование в один thread |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2DecMt_Decode ( CLzma2DecMtHandle p , Byte prop , const CLzma2DecMtProps * props , ISeqOutStreamPtr outStream , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream , UInt64 * inProcessed , int * isMT , ICompressProgressPtr progress )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma2DecMt_Decode`](../archive.lm2#L4457):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Decode(input_p input_prop input_props input_outStream input_outDataSize input_finishMode input_inStream input_inProcessed input_isMT input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L48) · [Lzma2DecMt.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L53) · [Lzma2DecMt.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L60) · [Lzma2DecMt.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L52) · [Lzma2DecMt.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L22)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c6cceee999a5a539"></a>
## `Lzma2DecMt_Destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzma2DecMtHandle` | Дескриптор декодера LZMA2, координирующего потоковый вход, распаковку блоков и необязательные рабочие потоки. † |

```c
void Lzma2DecMt_Destroy ( CLzma2DecMtHandle p )
```

**Нативный результат:** `void`.

**Форма вызова [`Lzma2DecMt_Destroy`](../archive.lm2#L3395):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Destroy(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L46)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c7421b40f79c0dbc"></a>
## `Lzma2DecMt_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pp` | `CLzma2DecMtHandle` | Дескриптор декодера LZMA2, координирующего потоковый вход, распаковку блоков и необязательные рабочие потоки. † |
| `prop` | `Byte` | Закодированный байт свойства размера словаря LZMA2. † |
| `props` | `@const_CLzma2DecMtProps` | Настройки декодера LZMA2: размеры однопоточных буферов и необязательные ограничения потоков и блоков параллельного режима. † |
| `outDataSize` | `@const_UInt64` | Необязательный ожидаемый несжатый размер; NULL оставляет его неопределённым. † |
| `finishMode` | `int` | Ноль допускает частичный выход; единица требует завершения потока LZMA2. † |
| `inStream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2DecMt_Init ( CLzma2DecMtHandle pp , Byte prop , const CLzma2DecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma2DecMt_Init`](../archive.lm2#L4477):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Init(input_pp input_prop input_props input_outDataSize input_finishMode input_inStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L68) · [Lzma2DecMt.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L22)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f776b3e127290b3f"></a>
## `Lzma2DecMt_Read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pp` | `CLzma2DecMtHandle` | Дескриптор декодера LZMA2, координирующего потоковый вход, распаковку блоков и необязательные рабочие потоки. † |
| `data` | `@Byte` | Выходной буфер следующей порции распакованных байтов. † |
| `outSize` | `@size_t` | Вместимость выходного буфера в байтах на входе; получает число возвращённых распакованных байтов. † |
| `inStreamProcessed` | `@UInt64` | Выходное число сжатых байтов, обработанных из входного потока. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2DecMt_Read ( CLzma2DecMtHandle pp , Byte * data , size_t * outSize , UInt64 * inStreamProcessed )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma2DecMt_Read`](../archive.lm2#L4493):**

```lm2
archive\lzma_sdk\Lzma2DecMt_Read(input_pp input_data input_outSize input_inStreamProcessed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L74)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4215bfaa6c8fa089"></a>
## `Lzma2Dec_Allocate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzma2Dec` | Состояние распаковки LZMA. † |
| `prop` | `Byte` | Закодированный байт свойства размера словаря LZMA2. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2Dec_Allocate ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma2Dec_Allocate`](../archive.lm2#L5367):**

```lm2
archive\lzma_sdk\Lzma2Dec_Allocate(input_p input_prop input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Lzma2Dec.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-78)

Источник: [Lzma2Dec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L31)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8e732bab9cfc1b56"></a>
## `Lzma2Dec_AllocateProbs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzma2Dec` | Состояние распаковки LZMA. † |
| `prop` | `Byte` | Закодированный байт свойства размера словаря LZMA2. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2Dec_AllocateProbs ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma2Dec_AllocateProbs`](../archive.lm2#L5374):**

```lm2
archive\lzma_sdk\Lzma2Dec_AllocateProbs(input_p input_prop input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Lzma2Dec.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-71)

Источник: [Lzma2Dec.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L30)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ad8be639ead7ed24"></a>
## `Lzma2Dec_DecodeToBuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzma2Dec` | Состояние распаковки LZMA. † |
| `dest` | `@Byte` | Целевое хранилище результата операции. † |
| `destLen` | `@SizeT` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `@SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `finishMode` | `ELzmaFinishMode` | Можно ли остановить декодирование на выходном пределе либо требуется также достичь маркера конца потока. † |
| `status` | `@ELzmaStatus` | Выходной статус распаковки, различающий завершение по маркеру, незавершённый поток и потребность в дополнительном входе. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2Dec_DecodeToBuf ( CLzma2Dec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma2Dec_DecodeToBuf`](../archive.lm2#L5440):**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Lzma2Dec.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-430)

Источник: [Lzma2Dec.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L52)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_33284b84197f5bcf"></a>
## `Lzma2Dec_DecodeToDic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzma2Dec` | Состояние распаковки LZMA. † |
| `dicLimit` | `SizeT` | Исключительная граница записи в буфере словаря декодера. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `@SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `finishMode` | `ELzmaFinishMode` | Имеет значение только при достижении предела вывода (*destLen или dicLimit). LZMA_FINISH_ANY — использовать наименьшее число входных байтов. LZMA_FINISH_END — после декодирования прочитать маркер конца потока EndOfStream. |
| `status` | `@ELzmaStatus` | Возможные значения: LZMA_STATUS_FINISHED_WITH_MARK, LZMA_STATUS_NOT_FINISHED, LZMA_STATUS_NEEDS_MORE_INPUT. |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2Dec_DecodeToDic ( CLzma2Dec * p , SizeT dicLimit , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

finishMode: имеет смысл только в том случае, если декодирование достигает предела вывода (*destLen или dicLimit). LZMA_FINISH_ANY -  используйте наименьшее количество входных byte LZMA_FINISH_END - прочтите маркер EndOfStream после декодирования

**Результат:** SZ_OK
статус:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
LZMA_STATUS_NEEDS_MORE_INPUT
SZ_ERROR_DATA - Ошибка данных

**Форма вызова [`Lzma2Dec_DecodeToDic`](../archive.lm2#L5399):**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Lzma2Dec.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-178)

Источник: [Lzma2Dec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L34) · [Lzma2Dec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L49) · [Lzma2Dec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L35) · [Lzma2Dec.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L42)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4454b1bca4fa2361"></a>
## `Lzma2Dec_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzma2Dec` | Состояние распаковки LZMA. † |

```c
void Lzma2Dec_Init ( CLzma2Dec * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Lzma2Dec_Init`](../archive.lm2#L7020):**

```lm2
archive\lzma_sdk\Lzma2Dec_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Lzma2Dec.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-85)

Источник: [Lzma2Dec.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L32)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_af80a79fc8a3bcc2"></a>
## `Lzma2Dec_Parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzma2Dec` | Состояние распаковки LZMA. † |
| `outSize` | `SizeT` | Размер выхода |
| `src` | `@const_Byte` | Входные байты пакетов LZMA2, проверяемые структурным разборщиком. † |
| `srcLen` | `@SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `checkFinishBlock` | `int` | Установить (checkFinishBlock = 1), если при достижении decoder.dicPos позиции blockMax необходимо прочитать все входные данные. |

**Тип результата LMX:** `ELzma2ParseStatus`.

```c
ELzma2ParseStatus Lzma2Dec_Parse ( CLzma2Dec * p , SizeT outSize , const Byte * src , SizeT * srcLen , int checkFinishBlock )
```

**Нативный результат:** `ELzma2ParseStatus`.

**Форма вызова [`Lzma2Dec_Parse`](../archive.lm2#L5418):**

```lm2
archive\lzma_sdk\Lzma2Dec_Parse(input_p input_outSize input_src input_srcLen input_checkFinishBlock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Lzma2Dec.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-309)

Источник: [Lzma2Dec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L79) · [Lzma2Dec.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L82) · [Lzma2Dec.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L80)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b8abfc8ac2ef4898"></a>
## `Lzma2Decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Byte` | Целевое хранилище результата операции. † |
| `destLen` | `@SizeT` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `@SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `prop` | `Byte` | Закодированный байт свойства размера словаря LZMA2. † |
| `finishMode` | `ELzmaFinishMode` | Имеет значение только при достижении предела вывода (*destLen). LZMA_FINISH_ANY — использовать наименьшее число входных байтов. LZMA_FINISH_END — после декодирования прочитать маркер конца потока EndOfStream. |
| `status` | `@ELzmaStatus` | Возможные значения: LZMA_STATUS_FINISHED_WITH_MARK, LZMA_STATUS_NOT_FINISHED. |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , Byte prop , ELzmaFinishMode finishMode , ELzmaStatus * status , ISzAllocPtr alloc )
```

finishMode: имеет смысл только в том случае, если декодирование достигает предела вывода (*destLen). LZMA_FINISH_ANY - используйте наименьшее количество входных byte LZMA_FINISH_END - читайте маркер EndOfStream после декодирования

**Результат:** SZ_OK
статус:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
SZ_ERROR_DATA - Ошибка данных SZ_ERROR_MEM — Ошибка memory allocation SZ_ERROR_UNSUPPORTED — Неподдерживаемые свойства SZ_ERROR_INPUT_EOF — Требуется больше byte во input buffer (src).

**Форма вызова [`Lzma2Decode`](../archive.lm2#L5200):**

```lm2
archive\lzma_sdk\Lzma2Decode(input_dest input_destLen input_src input_srcLen input_prop input_finishMode input_status input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Lzma2Dec.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-471)

Источник: [Lzma2Dec.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L99) · [Lzma2Dec.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L116) · [Lzma2Dec.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L100) · [Lzma2Dec.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e2b0589698563d9d"></a>
## `Lzma2EncProps_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzma2EncProps` | Настройки LZMA2, объединяющие свойства модели LZMA, размер блока и число потоков блока или всего кодера. † |

```c
void Lzma2EncProps_Init ( CLzma2EncProps * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Lzma2EncProps_Init`](../archive.lm2#L7039):**

```lm2
archive\lzma_sdk\Lzma2EncProps_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L24) · [Lzma2Enc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L22)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_51f8e6813c822bd5"></a>
## `Lzma2EncProps_Normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzma2EncProps` | Настройки LZMA2, объединяющие свойства модели LZMA, размер блока и число потоков блока или всего кодера. † |

```c
void Lzma2EncProps_Normalize ( CLzma2EncProps * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Lzma2EncProps_Normalize`](../archive.lm2#L7044):**

```lm2
archive\lzma_sdk\Lzma2EncProps_Normalize(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L25) · [Lzma2Enc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L22)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_756b24afadc650b9"></a>
## `Lzma2Enc_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `allocBig` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `CLzma2EncHandle`.

```c
CLzma2EncHandle Lzma2Enc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

Z7_DECLARE_HANDLE(CLzma2EncHandle)

**Нативный результат:** `CLzma2EncHandle`.

**Форма вызова [`Lzma2Enc_Create`](../archive.lm2#L4064):**

```lm2
archive\lzma_sdk\Lzma2Enc_Create(input_alloc input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L42) · [Lzma2Enc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L44)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c0d11dec3f9aa958"></a>
## `Lzma2Enc_Destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Состояние кодера сжатия LZMA. † |

```c
void Lzma2Enc_Destroy ( CLzma2EncHandle p )
```

**Нативный результат:** `void`.

**Форма вызова [`Lzma2Enc_Destroy`](../archive.lm2#L3433):**

```lm2
archive\lzma_sdk\Lzma2Enc_Destroy(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L45)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bbff482c048867b0"></a>
## `Lzma2Enc_Encode2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Состояние кодера сжатия LZMA. † |
| `outStream` | `ISeqOutStreamPtr` | Интерфейс выходного потока закодированных или декодированных байтов. † |
| `outBuf` | `@Byte` | Память назначения закодированных байтов LZMA2 при выводе в память. † |
| `outBufSize` | `@size_t` | Длина или размер данных, на которые ссылается `outBuf`. † |
| `inStream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `inData` | `@const_Byte` | Несжатые исходные данные в памяти для интерфейса ввода из памяти. † |
| `inDataSize` | `size_t` | Длина или размер данных, на которые ссылается `inData`. † |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2Enc_Encode2 ( CLzma2EncHandle p , ISeqOutStreamPtr outStream , Byte * outBuf , size_t * outBufSize , ISeqInStreamPtr inStream , const Byte * inData , size_t inDataSize , ICompressProgressPtr progress )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma2Enc_Encode2`](../archive.lm2#L4517):**

```lm2
archive\lzma_sdk\Lzma2Enc_Encode2(input_p input_outStream input_outBuf input_outBufSize input_inStream input_inData input_inDataSize input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L49)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_151d319bdff3ecf1"></a>
## `Lzma2Enc_SetDataSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Состояние кодера сжатия LZMA. † |
| `expectedDataSiize` | `UInt64` | Ожидаемый размер несжатого входа в байтах как подсказка кодеру для выбора размеров. † |

```c
void Lzma2Enc_SetDataSize ( CLzma2EncHandle p , UInt64 expectedDataSiize )
```

**Нативный результат:** `void`.

**Форма вызова [`Lzma2Enc_SetDataSize`](../archive.lm2#L4528):**

```lm2
archive\lzma_sdk\Lzma2Enc_SetDataSize(input_p input_expectedDataSiize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L47)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ca29934f029a232d"></a>
## `Lzma2Enc_SetProps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Состояние кодера сжатия LZMA. † |
| `props` | `@const_CLzma2EncProps` | Настройки LZMA2, объединяющие свойства модели LZMA, размер блока и число потоков блока или всего кодера. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma2Enc_SetProps ( CLzma2EncHandle p , const CLzma2EncProps * props )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma2Enc_SetProps`](../archive.lm2#L4540):**

```lm2
archive\lzma_sdk\Lzma2Enc_SetProps(input_p input_props)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L46) · [Lzma2Enc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L22)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ebd4f68894271d78"></a>
## `Lzma2Enc_WriteProperties`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Состояние кодера сжатия LZMA. † |

**Тип результата LMX:** `Byte`.

```c
Byte Lzma2Enc_WriteProperties ( CLzma2EncHandle p )
```

**Нативный результат:** `Byte`.

**Форма вызова [`Lzma2Enc_WriteProperties`](../archive.lm2#L3425):**

```lm2
archive\lzma_sdk\Lzma2Enc_WriteProperties(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L48)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b1342c6a681d7eaa"></a>
## `Lzma86_Decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Byte` | Выходные данные |
| `destLen` | `@SizeT` | Размер выходных данных |
| `src` | `@const_Byte` | Входные данные |
| `srcLen` | `@SizeT` | Размер входных данных. |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma86_Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen )
```

Lzma86_Decode: In: dest — выходные данные destLen — размер выходных данных src — входные данные srcLen — размер входных данных Out: destLen — размер обработанных выходных данных srcLen — размер обработанных входных данных Код возврата: SZ_OK - OK SZ_ERROR_DATA - Ошибка данных SZ_ERROR_MEM — memory allocation ошибка SZ_ERROR_UNSUPPORTED - неподдерживаемый файл SZ_ERROR_INPUT_EOF - ему нужно больше byte во input buffer

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma86_Decode`](../archive.lm2#L5170):**

```lm2
archive\lzma_sdk\Lzma86_Decode(input_dest input_destLen input_src input_srcLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma86.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L89) · [Lzma86.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L107) · [Lzma86.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L92) · [Lzma86.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L93) · [Lzma86.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L94) · [Lzma86.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L95)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_85de16af4b40dca2"></a>
## `Lzma86_Encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Byte` | Целевое хранилище результата операции. † |
| `destLen` | `@size_t` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `level` | `int` | Уровень сжатия LZMA от 0 до 9. † |
| `dictSize` | `UInt32` | Размер словаря истории LZMA в байтах. † |
| `filterMode` | `int` | Выбирает отсутствие фильтра ветвлений x86, обязательную фильтрацию либо автоматическое сравнение обоих вариантов. † |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma86_Encode ( Byte * dest , size_t * destLen , const Byte * src , size_t srcLen , int level , UInt32 dictSize , int filterMode )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma86_Encode`](../archive.lm2#L5255):**

```lm2
archive\lzma_sdk\Lzma86_Encode(input_dest input_destLen input_src input_srcLen input_level input_dictSize input_filterMode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma86.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L71)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_41feba63899392cc"></a>
## `Lzma86_GetUnpackSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_Byte` | Входные данные |
| `srcLen` | `SizeT` | Размер входных данных. |
| `unpackSize` | `@UInt64` | Размер несжатого stream |

**Тип результата LMX:** `SRes`.

```c
SRes Lzma86_GetUnpackSize ( const Byte * src , SizeT srcLen , UInt64 * unpackSize )
```

Lzma86_GetUnpackSize: In: src - входные данные srcLen - размер входных данных Out: unpackSize - размер несжатого stream Код возврата: SZ_OK - OK SZ_ERROR_INPUT_EOF - Ошибка в заголовках

**Нативный результат:** `SRes`.

**Форма вызова [`Lzma86_GetUnpackSize`](../archive.lm2#L6470):**

```lm2
archive\lzma_sdk\Lzma86_GetUnpackSize(input_src input_srcLen input_unpackSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma86.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L75) · [Lzma86.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L87) · [Lzma86.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L78) · [Lzma86.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L79) · [Lzma86.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L81)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_dbb5fe3d0f1a2708"></a>
## `LzmaCompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | Buffer выходных данных |
| `destLen` | `@size_t` | Размер buffer выходных данных |
| `src` | `const_uchar_ptr` | Входные данные |
| `srcLen` | `size_t` | Размер входных данных. |
| `outProps` | `@uchar` | Выходной буфер пятибайтного представления свойств LZMA. † |
| `outPropsSize` | `@size_t` | outPropsSize должен быть = 5 |
| `level` | `int` | Уровень compression: 0 <= level <= 9; |
| `dictSize` | `uint` | Размер dictionary в bytes. Максимум составляет 128 MB = (1 << 27) bytes для 32-bit версии и 1 GB = (1 << 30) bytes для 64-bit версии. Default — 16 MB = (1 << 24) bytes. Рекомендуется dictionary больше 4 KB с размером, представимым как (1 << N) или (3 << N). |
| `lc` | `int` | Число literal context bits (старшие bits предыдущего literal). Диапазон от 0 до 8. Default равен 3. Иногда lc=4 улучшает результат для больших файлов. |
| `lp` | `int` | Число literal pos bits (младшие bits текущей позиции literals). Диапазон от 0 до 4. Default равен 0. Параметр lp предназначен для периодических данных с периодом 2^lp. Например, для периодических 32-bit (4 bytes) данных можно задать lp=2. При изменении lp часто лучше установить lc=0. |
| `pb` | `int` | Число pos bits (младшие bits текущей позиции). Диапазон от 0 до 4. Default равен 2. Параметр pb предназначен для периодических данных с периодом 2^pb. |
| `fb` | `int` | Word size (число fast bytes). Диапазон от 5 до 273. Default равен 32. Обычно увеличение немного улучшает compression ratio, замедляя compression. |
| `numThreads` | `int` | Число threads: 1 или 2. Default равен 2. Fast mode (algo = 0) может использовать только 1 thread. |

**Тип результата LMX:** `EXTERN_C_BEGIN_Z7_STDAPI`.

```c
EXTERN_C_BEGIN Z7_STDAPI LzmaCompress ( unsigned char * dest , size_t * destLen , const unsigned char * src , size_t srcLen , unsigned char * outProps , size_t * outPropsSize , int level , unsigned dictSize , int lc , int lp , int pb , int fb , int numThreads )
```

LzmaCompress ------------

outPropsSize -
In:  pointer на размер buffer outProps; *outPropsSize = LZMA_PROPS_SIZE = 5.
Out: pointer на размер properties, записанных в buffer outProps; *outPropsSize = LZMA_PROPS_SIZE = 5.

LZMA Encoder использует значения по умолчанию для любого parameter, если он равен
-1  для любого из: level, loc, lp, pb, fb, numThreads
0  для dictSize

level - уровень compression: 0 <= level <= 9;

level dictSize algo  fb
0:    64 KB   0    32
1:   256 KB   0    32
2:     1 MB   0    32
3:     4 MB   0    32
4:    16 MB   0    32
5:    16 MB   1    32
6:    32 MB   1    32
7:    32 MB   1    64
8:    64 MB   1    64
9:    64 MB   1    64

Значение по умолчанию для "level" равно 5.

algo = 0 означает быстрый method
algo = 1 означает обычный method

dictSize — Размер словаря в byte. Максимальное значение — 128 MB = (1 << 27) bytes для 32-битной версии. 1 GB = (1 << 30) bytes для 64-битной версии. Значение по умолчанию — 16 MB = (1 << 24) bytes.
Рекомендуется использовать словарь размером больше 4 KB , который можно рассчитать как размеры (1 << N) или (3 << N).

lc — количество bit context литерала (старшие bit предыдущего литерала).
Оно может находиться в диапазоне от 0 до 8. Значение по умолчанию — 3.
Иногда lc=4 дает выигрыш для больших файлов.

lp — количество литеральных pos-bit (младшие bit текущей позиции литералов).
Оно может находиться в диапазоне от 0 до 4. Значение по умолчанию — 0.
Переключатель lp предназначен для периодических данных, период которых равен 2^lp.
Например, для периодических данных 32-bit (4 byte) можно использовать lp=2. Часто лучше установить lc=0, если вы меняете переключатель lp.

pb — количество pos bit (младших bit текущей позиции).
Оно может находиться в диапазоне от 0 до 4. Значение по умолчанию — 2.
Переключатель pb предназначен для периодических данных, когда период равен 2^pb.

fb — Размер слова (количество быстрых byte).
Оно может находиться в диапазоне от 5 до 273. Значение по умолчанию — 32.
Обычно большое число дает немного лучшую степень сжатия и более медленный процесс сжатия.

numThreads — Количество операций чтения. 1 или 2. Значение по умолчанию — 2.
Быстрый режим (алгоритм = 0) может использовать только thread 1.

В:
dest - buffer выходных данных destLen - размер buffer выходных данных src - входные данные srcLen - размер входных данных
Выход:
destLen — размер обработанного вывода

**Результат:** SZ_OK               - OK
SZ_ERROR_MEM        - Ошибка memory allocation SZ_ERROR_PARAM - Неверный параметр SZ_ERROR_OUTPUT_EOF - переполнение output buffer SZ_ERROR_THREAD - ошибки в function многопоточности (только для версии Mt)

**Форма вызова [`LzmaCompress`](../archive.lm2#L6637):**

```lm2
archive\lzma_sdk\LzmaCompress(input_dest input_destLen input_src input_srcLen input_outProps input_outPropsSize input_level input_dictSize input_lc input_lp input_pb input_fb input_numThreads)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaLib.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L28) · [LzmaLib.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L103) · [LzmaLib.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L89) · [LzmaLib.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L90) · [LzmaLib.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L59) · [LzmaLib.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L80) · [LzmaLib.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L66) · [LzmaLib.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L40) · [LzmaLib.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L70) · [LzmaLib.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L85) · [LzmaLib.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L104) · [LzmaLib.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L76) · [LzmaLib.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L91) · [LzmaLib.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L92)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_38050a1c80788e0f"></a>
## `LzmaDec_Allocate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaDec` | Состояние распаковки LZMA. † |
| `props` | `@const_Byte` | Пять закодированных байтов свойств LZMA, задающих lc/lp/pb и размер словаря. † |
| `propsSize` | `uint` | Длина или размер данных, на которые ссылается `props`. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaDec_Allocate ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

**Нативный результат:** `SRes`.

**Форма вызова [`LzmaDec_Allocate`](../archive.lm2#L5525):**

```lm2
archive\lzma_sdk\LzmaDec_Allocate(input_p input_props input_propsSize input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [LzmaDec.c:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1312)

Источник: [LzmaDec.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L143)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bfa5133ef6dbb568"></a>
## `LzmaDec_AllocateProbs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaDec` | Состояние распаковки LZMA. † |
| `props` | `@const_Byte` | Пять закодированных байтов свойств LZMA, задающих lc/lp/pb и размер словаря. † |
| `propsSize` | `uint` | Длина или размер данных, на которые ссылается `props`. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaDec_AllocateProbs ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

Существует два варианта выделения состояния для интерфейса словаря: 1) LzmaDec_Allocate / LzmaDec_Free 2) LzmaDec_AllocateProbs / LzmaDec_FreeProbs . Вы можете использовать вариант 2, если вы устанавливаете buffer словаря вручную. Для буферного интерфейса всегда необходимо использовать вариант 1.

LzmaDec_Allocate* может вернуть:
SZ_OK
SZ_ERROR_MEM         - Ошибка memory allocation SZ_ERROR_UNSUPPORTED — неподдерживаемые свойства

**Нативный результат:** `SRes`.

**Форма вызова [`LzmaDec_AllocateProbs`](../archive.lm2#L5536):**

```lm2
archive\lzma_sdk\LzmaDec_AllocateProbs(input_p input_props input_propsSize input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [LzmaDec.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1303)

Источник: [LzmaDec.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L128) · [LzmaDec.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L140)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ee6c3eba5faf4fa7"></a>
## `LzmaDec_DecodeToBuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaDec` | Состояние распаковки LZMA. † |
| `dest` | `@Byte` | Целевое хранилище результата операции. † |
| `destLen` | `@SizeT` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `@SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `finishMode` | `ELzmaFinishMode` | Имеет значение только при достижении предельного объёма вывода (*destLen). LZMA_FINISH_ANY — декодировать только destLen байтов. LZMA_FINISH_END — поток должен завершиться после (*destLen). |
| `status` | `@ELzmaStatus` | Выходной статус распаковки, различающий завершение по маркеру, незавершённый поток и потребность в дополнительном входе. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaDec_DecodeToBuf ( CLzmaDec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

Это zlib-подобный интерфейс. См. описание LzmaDec_DecodeToDic для получения информации о STEPS и возвращаемых результатах, но вы должны использовать LzmaDec_DecodeToBuf вместо LzmaDec_DecodeToDic, и вам не нужно работать с переменными CLzmaDec вручную.

finishMode:
Имеет значение только при достижении output limit (*destLen) во время декодирования.
LZMA_FINISH_ANY - Декодировать только destLen bytes.
LZMA_FINISH_END - Stream должен завершиться после (*destLen).

**Нативный результат:** `SRes`.

**Форма вызова [`LzmaDec_DecodeToBuf`](../archive.lm2#L5509):**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [LzmaDec.c:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1204)

Источник: [LzmaDec.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L194) · [LzmaDec.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L205) · [LzmaDec.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L199)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ab84a067825a1aa5"></a>
## `LzmaDec_DecodeToDic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaDec` | Состояние распаковки LZMA. † |
| `dicLimit` | `SizeT` | Исключительная граница записи в буфере словаря декодера. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `@SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `finishMode` | `ELzmaFinishMode` | Имеет значение только при достижении предела вывода dicLimit. LZMA_FINISH_ANY — декодировать только dicLimit байтов. LZMA_FINISH_END — поток должен завершиться после dicLimit. |
| `status` | `@ELzmaStatus` | Возможные значения: LZMA_STATUS_FINISHED_WITH_MARK, LZMA_STATUS_NOT_FINISHED, LZMA_STATUS_NEEDS_MORE_INPUT, LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK. |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaDec_DecodeToDic ( CLzmaDec * p , SizeT dicLimit , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

LzmaDec_DecodeToDic

Декодирование во внутренний buffer словаря (CLzmaDec::dic).
Необходимо вручную обновить CLzmaDec::dicPos, если доходит до CLzmaDec::dicBufSize !!!

finishMode:
Это имеет смысл только в том случае, если декодирование достигает предела вывода (dicLimit).
LZMA_FINISH_ANY - Decode только dicLimit byte.
LZMA_FINISH_END — трансляция должна быть завершена после dicLimit.

**Результат:** SZ_OK
статус:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
LZMA_STATUS_NEEDS_MORE_INPUT
LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
SZ_ERROR_DATA - Ошибка данных SZ_ERROR_FAIL — некоторая непредвиденная ошибка: внутренняя ошибка кода, повреждение memory или аппаратный сбой.

**Форма вызова [`LzmaDec_DecodeToDic`](../archive.lm2#L5483):**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [LzmaDec.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-956)

Источник: [LzmaDec.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L167) · [LzmaDec.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L188) · [LzmaDec.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L172) · [LzmaDec.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L179)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5a1efea6cb596ca7"></a>
## `LzmaDec_Free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaDec` | Состояние распаковки LZMA. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void LzmaDec_Free ( CLzmaDec * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`LzmaDec_Free`](../archive.lm2#L5451):**

```lm2
archive\lzma_sdk\LzmaDec_Free(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [LzmaDec.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1256)

Источник: [LzmaDec.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L144)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0d7cab883232dacf"></a>
## `LzmaDec_FreeProbs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaDec` | Состояние распаковки LZMA. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void LzmaDec_FreeProbs ( CLzmaDec * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`LzmaDec_FreeProbs`](../archive.lm2#L5457):**

```lm2
archive\lzma_sdk\LzmaDec_FreeProbs(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [LzmaDec.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1244)

Источник: [LzmaDec.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L141)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f0a58eb6bf2125ca"></a>
## `LzmaDec_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaDec` | Состояние распаковки LZMA. † |

```c
void LzmaDec_Init ( CLzmaDec * p )
```

**Нативный результат:** `void`.

**Форма вызова [`LzmaDec_Init`](../archive.lm2#L7053):**

```lm2
archive\lzma_sdk\LzmaDec_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [LzmaDec.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-926)

Источник: [LzmaDec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L79)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_10053ab7084b6456"></a>
## `LzmaDecode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Byte` | Целевое хранилище результата операции. † |
| `destLen` | `@SizeT` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `@SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `propData` | `@const_Byte` | Закодированные свойства LZMA, необходимые для распаковки исходного потока. † |
| `propSize` | `uint` | Длина закодированных свойств LZMA в байтах, обычно пять. † |
| `finishMode` | `ELzmaFinishMode` | Имеет значение только при достижении предельного объёма вывода (*destLen). LZMA_FINISH_ANY — декодировать только destLen байтов. LZMA_FINISH_END — поток должен завершиться после (*destLen). |
| `status` | `@ELzmaStatus` | Возможные значения: LZMA_STATUS_FINISHED_WITH_MARK, LZMA_STATUS_NOT_FINISHED, LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK. |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaDecode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , const Byte * propData , unsigned propSize , ELzmaFinishMode finishMode , ELzmaStatus * status , ISzAllocPtr alloc )
```

LzmaDecode

finishMode:
Имеет значение только при достижении output limit (*destLen) во время декодирования.
LZMA_FINISH_ANY - Декодировать только destLen bytes.
LZMA_FINISH_END - Stream должен завершиться после (*destLen).

**Результат:** SZ_OK
статус:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
SZ_ERROR_DATA - Ошибка данных SZ_ERROR_MEM — Ошибка memory allocation SZ_ERROR_UNSUPPORTED — Неподдерживаемые свойства SZ_ERROR_INPUT_EOF — Требуется больше byte во input buffer (src).
SZ_ERROR_FAIL — некоторая непредвиденная ошибка: внутренняя ошибка кода, повреждение memory или аппаратный сбой.

**Форма вызова [`LzmaDecode`](../archive.lm2#L5233):**

```lm2
archive\lzma_sdk\LzmaDecode(input_dest input_destLen input_src input_srcLen input_propData input_propSize input_finishMode input_status input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [LzmaDec.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1344)

Источник: [LzmaDec.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L211) · [LzmaDec.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L231) · [LzmaDec.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L213) · [LzmaDec.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L220)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_aa6ea01878db3f15"></a>
## `LzmaEncProps_GetDictSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `props2` | `@const_CLzmaEncProps` | Настройки кодера LZMA: размер словаря, контекстные биты литералов и позиций, интенсивность поиска совпадений, уровень сжатия и потоки. † |

**Тип результата LMX:** `UInt32`.

```c
UInt32 LzmaEncProps_GetDictSize ( const CLzmaEncProps * props2 )
```

**Нативный результат:** `UInt32`.

**Форма вызова [`LzmaEncProps_GetDictSize`](../archive.lm2#L7534):**

```lm2
archive\lzma_sdk\LzmaEncProps_GetDictSize(input_props2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L43) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_34172ad2da898484"></a>
## `LzmaEncProps_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaEncProps` | Настройки кодера LZMA: размер словаря, контекстные биты литералов и позиций, интенсивность поиска совпадений, уровень сжатия и потоки. † |

```c
void LzmaEncProps_Init ( CLzmaEncProps * p )
```

**Нативный результат:** `void`.

**Форма вызова [`LzmaEncProps_Init`](../archive.lm2#L7062):**

```lm2
archive\lzma_sdk\LzmaEncProps_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L41) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d33cd1e66e3ff8dd"></a>
## `LzmaEncProps_Normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaEncProps` | Настройки кодера LZMA: размер словаря, контекстные биты литералов и позиций, интенсивность поиска совпадений, уровень сжатия и потоки. † |

```c
void LzmaEncProps_Normalize ( CLzmaEncProps * p )
```

**Нативный результат:** `void`.

**Форма вызова [`LzmaEncProps_Normalize`](../archive.lm2#L7067):**

```lm2
archive\lzma_sdk\LzmaEncProps_Normalize(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L42) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_94339ddec32d49c6"></a>
## `LzmaEnc_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `CLzmaEncHandle`.

```c
CLzmaEncHandle LzmaEnc_Create ( ISzAllocPtr alloc )
```

Z7_DECLARE_HANDLE(CLzmaEncHandle)

**Нативный результат:** `CLzmaEncHandle`.

**Форма вызова [`LzmaEnc_Create`](../archive.lm2#L4109):**

```lm2
archive\lzma_sdk\LzmaEnc_Create(input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L61) · [LzmaEnc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L63)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_932e9d642a4e8b86"></a>
## `LzmaEnc_Destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Состояние кодера сжатия LZMA. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `allocBig` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void LzmaEnc_Destroy ( CLzmaEncHandle p , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Нативный результат:** `void`.

**Форма вызова [`LzmaEnc_Destroy`](../archive.lm2#L4573):**

```lm2
archive\lzma_sdk\LzmaEnc_Destroy(input_p input_alloc input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L64)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3c868520d8d317e5"></a>
## `LzmaEnc_Encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Состояние кодера сжатия LZMA. † |
| `outStream` | `ISeqOutStreamPtr` | Интерфейс выходного потока закодированных или декодированных байтов. † |
| `inStream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `allocBig` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaEnc_Encode ( CLzmaEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Нативный результат:** `SRes`.

**Форма вызова [`LzmaEnc_Encode`](../archive.lm2#L4560):**

```lm2
archive\lzma_sdk\LzmaEnc_Encode(input_p input_outStream input_inStream input_progress input_alloc input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L71)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b51c9756c01df2e8"></a>
## `LzmaEnc_IsWriteEndMark`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Состояние кодера сжатия LZMA. † |

**Тип результата LMX:** `uint`.

```c
unsigned LzmaEnc_IsWriteEndMark ( CLzmaEncHandle p )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`LzmaEnc_IsWriteEndMark`](../archive.lm2#L3473):**

```lm2
archive\lzma_sdk\LzmaEnc_IsWriteEndMark(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L69)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_20ac83f2ab6dd867"></a>
## `LzmaEnc_MemEncode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Состояние кодера сжатия LZMA. † |
| `dest` | `@Byte` | Целевое хранилище результата операции. † |
| `destLen` | `@SizeT` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `writeEndMark` | `int` | Запрашивает маркер конца полезных данных LZMA в кодируемом потоке. † |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `allocBig` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaEnc_MemEncode ( CLzmaEncHandle p , Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Нативный результат:** `SRes`.

**Форма вызова [`LzmaEnc_MemEncode`](../archive.lm2#L4624):**

```lm2
archive\lzma_sdk\LzmaEnc_MemEncode(input_p input_dest input_destLen input_src input_srcLen input_writeEndMark input_progress input_alloc input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L73)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_00806b834bf773df"></a>
## `LzmaEnc_SetDataSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Состояние кодера сжатия LZMA. † |
| `expectedDataSiize` | `UInt64` | Ожидаемый размер несжатого входа в байтах как подсказка кодеру для выбора размеров. † |

```c
void LzmaEnc_SetDataSize ( CLzmaEncHandle p , UInt64 expectedDataSiize )
```

**Нативный результат:** `void`.

**Форма вызова [`LzmaEnc_SetDataSize`](../archive.lm2#L4584):**

```lm2
archive\lzma_sdk\LzmaEnc_SetDataSize(input_p input_expectedDataSiize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L67)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_edbef6ce52337374"></a>
## `LzmaEnc_SetProps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Состояние кодера сжатия LZMA. † |
| `props` | `@const_CLzmaEncProps` | Настройки кодера LZMA: размер словаря, контекстные биты литералов и позиций, интенсивность поиска совпадений, уровень сжатия и потоки. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaEnc_SetProps ( CLzmaEncHandle p , const CLzmaEncProps * props )
```

**Нативный результат:** `SRes`.

**Форма вызова [`LzmaEnc_SetProps`](../archive.lm2#L4636):**

```lm2
archive\lzma_sdk\LzmaEnc_SetProps(input_p input_props)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L66) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e44bc8909a8ba438"></a>
## `LzmaEnc_WriteProperties`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Состояние кодера сжатия LZMA. † |
| `properties` | `@Byte` | Выходной буфер пятибайтного представления свойств LZMA. † |
| `size` | `@SizeT` | Вместимость буфера свойств на входе; получает число записанных байтов свойств. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaEnc_WriteProperties ( CLzmaEncHandle p , Byte * properties , SizeT * size )
```

**Нативный результат:** `SRes`.

**Форма вызова [`LzmaEnc_WriteProperties`](../archive.lm2#L4598):**

```lm2
archive\lzma_sdk\LzmaEnc_WriteProperties(input_p input_properties input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L68)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_93b2bea978caf310"></a>
## `LzmaEncode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@Byte` | Целевое хранилище результата операции. † |
| `destLen` | `@SizeT` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `props` | `@const_CLzmaEncProps` | Настройки кодера LZMA: размер словаря, контекстные биты литералов и позиций, интенсивность поиска совпадений, уровень сжатия и потоки. † |
| `propsEncoded` | `@Byte` | Выходной буфер пятибайтного представления свойств LZMA. † |
| `propsSize` | `@SizeT` | Длина или размер данных, на которые ссылается `props`. † |
| `writeEndMark` | `int` | Запрашивает маркер конца полезных данных LZMA в кодируемом потоке. † |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `allocBig` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaEncode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , const CLzmaEncProps * props , Byte * propsEncoded , SizeT * propsSize , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Нативный результат:** `SRes`.

**Форма вызова [`LzmaEncode`](../archive.lm2#L5151):**

```lm2
archive\lzma_sdk\LzmaEncode(input_dest input_destLen input_src input_srcLen input_props input_propsEncoded input_propsSize input_writeEndMark input_progress input_alloc input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L79) · [LzmaEnc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cba760168e78c782"></a>
## `LzmaProps_Decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CLzmaProps` | Выходная запись свойств LZMA с контекстными настройками lc/lp/pb и размером словаря. † |
| `data` | `@const_Byte` | Входные закодированные байты свойств LZMA для разбора. † |
| `size` | `uint` | Число доступных входных байтов для пятибайтных свойств LZMA. † |

**Тип результата LMX:** `SRes`.

```c
SRes LzmaProps_Decode ( CLzmaProps * p , const Byte * data , unsigned size )
```

LzmaProps_Decode — декодирует свойства

**Результат:** SZ_OK
SZ_ERROR_UNSUPPORTED - Неподдерживаемые свойства

**Форма вызова [`LzmaProps_Decode`](../archive.lm2#L5552):**

```lm2
archive\lzma_sdk\LzmaProps_Decode(input_p input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [LzmaDec.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1262)

Источник: [LzmaDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L37) · [LzmaDec.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L43) · [LzmaDec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L35)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2c17b07ecf284df4"></a>
## `LzmaUncompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | Buffer выходных данных |
| `destLen` | `@size_t` | Размер buffer выходных данных |
| `src` | `const_uchar_ptr` | Входные данные |
| `srcLen` | `@SizeT` | Размер входных данных. |
| `props` | `const_uchar_ptr` | Пять закодированных байтов свойств LZMA, задающих lc/lp/pb и размер словаря. † |
| `propsSize` | `size_t` | Длина или размер данных, на которые ссылается `props`. † |

**Тип результата LMX:** `Z7_STDAPI`.

```c
Z7_STDAPI LzmaUncompress ( unsigned char * dest , size_t * destLen , const unsigned char * src , SizeT * srcLen , const unsigned char * props , size_t propsSize )
```

LzmaUncompress -------------- In: dest - buffer выходных данных destLen - размер buffer выходных данных src - входные данные srcLen - размер входных данных Out: destLen - размер обработанных выходных данных srcLen - размер обработанных входных данных

**Результат:** SZ_OK                - OK
SZ_ERROR_DATA        - Ошибка данных SZ_ERROR_MEM — ошибка memory allocation SZ_ERROR_UNSUPPORTED — неподдерживаемые свойства SZ_ERROR_INPUT_EOF — требуется больше byte во input buffer (src)

**Форма вызова [`LzmaUncompress`](../archive.lm2#L6589):**

```lm2
archive\lzma_sdk\LzmaUncompress(input_dest input_destLen input_src input_srcLen input_props input_propsSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaLib.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L114) · [LzmaLib.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L133) · [LzmaLib.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L118) · [LzmaLib.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L119) · [LzmaLib.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L120) · [LzmaLib.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L121)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fc64aeac41e0f916"></a>
## `ManualResetEvent_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CManualResetEvent` | Объект события синхронизации потоков. † |
| `signaled` | `int` | Должно ли событие изначально находиться в сигнальном состоянии. † |

**Тип результата LMX:** `WRes`.

```c
WRes ManualResetEvent_Create ( CManualResetEvent * p , int signaled )
```

**Нативный результат:** `WRes`.

**Форма вызова [`ManualResetEvent_Create`](../archive.lm2#L5564):**

```lm2
archive\lzma_sdk\ManualResetEvent_Create(input_p input_signaled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L171)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4d3679c85b996b1f"></a>
## `ManualResetEvent_CreateNotSignaled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CManualResetEvent` | Объект события синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes ManualResetEvent_CreateNotSignaled ( CManualResetEvent * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`ManualResetEvent_CreateNotSignaled`](../archive.lm2#L7077):**

```lm2
archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L172)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2decd468b05e047f"></a>
## `MatchFinderMt_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinderMt` | Состояние поиска повторяющихся последовательностей входных данных. † |

```c
void MatchFinderMt_Construct ( CMatchFinderMt * p )
```

только для части горы

**Нативный результат:** `void`.

**Форма вызова [`MatchFinderMt_Construct`](../archive.lm2#L7143):**

```lm2
archive\lzma_sdk\MatchFinderMt_Construct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L100) · [LzFindMt.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L101)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_15551a859b7b8309"></a>
## `MatchFinderMt_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinderMt` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `historySize` | `UInt32` | Размер окна истории в байтах для поиска предыдущих совпадений. † |
| `keepAddBufferBefore` | `UInt32` | Дополнительные входные байты, сохраняемые перед текущей позицией сверх истории совпадений. † |
| `matchMaxLen` | `UInt32` | Максимальная длина совпадения в байтах, поддерживаемая поиском. † |
| `keepAddBufferAfter` | `UInt32` | Дополнительные байты, сохраняемые после текущей позиции сверх максимальной длины совпадения. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes MatchFinderMt_Create ( CMatchFinderMt * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )
```

**Нативный результат:** `SRes`.

**Форма вызова [`MatchFinderMt_Create`](../archive.lm2#L5595):**

```lm2
archive\lzma_sdk\MatchFinderMt_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L104)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_02ae59eb95277dff"></a>
## `MatchFinderMt_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinderMt` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `vTable` | `@IMatchFinder2` | Выходной интерфейс поиска совпадений с функциями инициализации, числа доступных байтов, текущего указателя, поиска и пропуска. † |

```c
void MatchFinderMt_CreateVTable ( CMatchFinderMt * p , IMatchFinder2 * vTable )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinderMt_CreateVTable`](../archive.lm2#L5606):**

```lm2
archive\lzma_sdk\MatchFinderMt_CreateVTable(input_p input_vTable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L106)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f85d5c0243dc442b"></a>
## `MatchFinderMt_Destruct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinderMt` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void MatchFinderMt_Destruct ( CMatchFinderMt * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinderMt_Destruct`](../archive.lm2#L5575):**

```lm2
archive\lzma_sdk\MatchFinderMt_Destruct(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L102)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_653465804516f13d"></a>
## `MatchFinderMt_InitMt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinderMt` | Состояние поиска повторяющихся последовательностей входных данных. † |

**Тип результата LMX:** `SRes`.

```c
SRes MatchFinderMt_InitMt ( CMatchFinderMt * p )
```

вызовите MatchFinderMt_InitMt() перед IMatchFinder::Init()

**Нативный результат:** `SRes`.

**Форма вызова [`MatchFinderMt_InitMt`](../archive.lm2#L7134):**

```lm2
archive\lzma_sdk\MatchFinderMt_InitMt(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L108) · [LzFindMt.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L109)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3f477c10165e161d"></a>
## `MatchFinderMt_ReleaseStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinderMt` | Состояние поиска повторяющихся последовательностей входных данных. † |

```c
void MatchFinderMt_ReleaseStream ( CMatchFinderMt * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinderMt_ReleaseStream`](../archive.lm2#L7148):**

```lm2
archive\lzma_sdk\MatchFinderMt_ReleaseStream(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L110)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9386629ab08056eb"></a>
## `MatchFinder_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |

```c
void MatchFinder_Construct ( CMatchFinder * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_Construct`](../archive.lm2#L7097):**

```lm2
archive\lzma_sdk\MatchFinder_Construct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L72)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ec1d568e1489a8eb"></a>
## `MatchFinder_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `historySize` | `UInt32` | Размер окна истории в байтах для поиска предыдущих совпадений. † |
| `keepAddBufferBefore` | `UInt32` | Дополнительные входные байты, сохраняемые перед текущей позицией сверх истории совпадений. † |
| `matchMaxLen` | `UInt32` | Максимальная длина совпадения в байтах, поддерживаемая поиском. † |
| `keepAddBufferAfter` | `UInt32` | Дополнительные байты, сохраняемые после текущей позиции сверх максимальной длины совпадения. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `int`.

```c
int MatchFinder_Create ( CMatchFinder * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )
```

**Нативный результат:** `int`.

**Форма вызова [`MatchFinder_Create`](../archive.lm2#L5654):**

```lm2
archive\lzma_sdk\MatchFinder_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L99)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9aee373ca7867b61"></a>
## `MatchFinder_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `vTable` | `@IMatchFinder2` | Выходной интерфейс поиска совпадений с функциями инициализации, числа доступных байтов, текущего указателя, поиска и пропуска. † |

```c
void MatchFinder_CreateVTable ( CMatchFinder * p , IMatchFinder2 * vTable )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_CreateVTable`](../archive.lm2#L5665):**

```lm2
archive\lzma_sdk\MatchFinder_CreateVTable(input_p input_vTable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L142)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c2cdd034a93dcdfa"></a>
## `MatchFinder_Free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void MatchFinder_Free ( CMatchFinder * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_Free`](../archive.lm2#L5617):**

```lm2
archive\lzma_sdk\MatchFinder_Free(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L102)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c4a4fe4a12ab3a91"></a>
## `MatchFinder_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Объект CMatchFinder, для которого инициализируются позиции истории, хеш-ссылки и состояние входа. † |

```c
void MatchFinder_Init ( void * p )
```

void MatchFinder_Init(CMatchFinder *p);

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_Init`](../archive.lm2#L6828):**

```lm2
archive\lzma_sdk\MatchFinder_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L147) · [LzFind.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L148)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7c5847136ffb4713"></a>
## `MatchFinder_Init_4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |

```c
void MatchFinder_Init_4 ( CMatchFinder * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_Init_4`](../archive.lm2#L7102):**

```lm2
archive\lzma_sdk\MatchFinder_Init_4(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a85fa87d89593bbb"></a>
## `MatchFinder_Init_HighHash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |

```c
void MatchFinder_Init_HighHash ( CMatchFinder * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_Init_HighHash`](../archive.lm2#L7107):**

```lm2
archive\lzma_sdk\MatchFinder_Init_HighHash(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L145)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c4d3981d8c654952"></a>
## `MatchFinder_Init_LowHash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |

```c
void MatchFinder_Init_LowHash ( CMatchFinder * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_Init_LowHash`](../archive.lm2#L7112):**

```lm2
archive\lzma_sdk\MatchFinder_Init_LowHash(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L144)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2f61eaf6328d196d"></a>
## `MatchFinder_MoveBlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |

```c
void MatchFinder_MoveBlock ( CMatchFinder * p )
```

byte *MatchFinder_GetPointerToCurrentPos(CMatchFinder *p);

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_MoveBlock`](../archive.lm2#L7118):**

```lm2
archive\lzma_sdk\MatchFinder_MoveBlock(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L68) · [LzFind.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L69)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5101770240f841b1"></a>
## `MatchFinder_NeedMove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |

**Тип результата LMX:** `int`.

```c
int MatchFinder_NeedMove ( CMatchFinder * p )
```

#define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

**Нативный результат:** `int`.

**Форма вызова [`MatchFinder_NeedMove`](../archive.lm2#L7089):**

```lm2
archive\lzma_sdk\MatchFinder_NeedMove(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L60) · [LzFind.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L67)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_04364e121ba41e3d"></a>
## `MatchFinder_Normalize3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `subValue` | `UInt32` | Смещение позиции, вычитаемое из сохранённых ссылок совпадений при нормализации. † |
| `items` | `@CLzRef` | Изменяемый массив ссылок на позиции совпадений для перенормировки. † |
| `numItems` | `size_t` | Количество элементов `items`. † |

```c
void MatchFinder_Normalize3 ( UInt32 subValue , CLzRef * items , size_t numItems )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_Normalize3`](../archive.lm2#L4913):**

```lm2
archive\lzma_sdk\MatchFinder_Normalize3(input_subValue input_items input_numItems)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L103)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_89f4e0a903af3406"></a>
## `MatchFinder_ReadIfRequired`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMatchFinder` | Состояние поиска повторяющихся последовательностей входных данных. † |

```c
void MatchFinder_ReadIfRequired ( CMatchFinder * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MatchFinder_ReadIfRequired`](../archive.lm2#L7123):**

```lm2
archive\lzma_sdk\MatchFinder_ReadIfRequired(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L70)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_35ec9d373ef14646"></a>
## `MidAlloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Запрашиваемый размер выделения памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
void * MidAlloc ( size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`MidAlloc`](../archive.lm2#L7608):**

```lm2
archive\lzma_sdk\MidAlloc(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L32)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6dca5f3800472f9b"></a>
## `MidFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@` | Блок памяти, освобождаемый соответствующим распределителем SDK. † |

```c
void MidFree ( void * address )
```

**Нативный результат:** `void`.

**Форма вызова [`MidFree`](../archive.lm2#L6814):**

```lm2
archive\lzma_sdk\MidFree(input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L33)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c1e196b2e7279b82"></a>
## `MtCoder_Code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtCoder` | Состояние многопоточного сжатия или распаковки. † |

**Тип результата LMX:** `SRes`.

```c
SRes MtCoder_Code ( CMtCoder * p )
```

**Нативный результат:** `SRes`.

**Форма вызова [`MtCoder_Code`](../archive.lm2#L7158):**

```lm2
archive\lzma_sdk\MtCoder_Code(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtCoder.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L136)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_996a3b21e3253d90"></a>
## `MtCoder_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtCoder` | Состояние многопоточного сжатия или распаковки. † |

```c
void MtCoder_Construct ( CMtCoder * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MtCoder_Construct`](../archive.lm2#L7166):**

```lm2
archive\lzma_sdk\MtCoder_Construct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtCoder.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L134)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_24b6c73f3d88ef09"></a>
## `MtCoder_Destruct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtCoder` | Состояние многопоточного сжатия или распаковки. † |

```c
void MtCoder_Destruct ( CMtCoder * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MtCoder_Destruct`](../archive.lm2#L7171):**

```lm2
archive\lzma_sdk\MtCoder_Destruct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtCoder.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a1105c1c6b05ecb5"></a>
## `MtDecThread_FreeInBufs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@CMtDecThread` | Запись рабочего потока декодера с входными буферами, счётчиками байтов, дескриптором потока и событиями чтения или записи. † |

```c
void MtDecThread_FreeInBufs ( CMtDecThread * t )
```

**Нативный результат:** `void`.

**Форма вызова [`MtDecThread_FreeInBufs`](../archive.lm2#L7223):**

```lm2
archive\lzma_sdk\MtDecThread_FreeInBufs(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L56) · [MtDec.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L54)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_53230e60128dc070"></a>
## `MtDec_Code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtDec` | Состояние многопоточного сжатия или распаковки. † |

**Тип результата LMX:** `SRes`.

```c
SRes MtDec_Code ( CMtDec * p )
```

MtDec_Code() возвращает: SZ_OK - в большинстве случаев MY_SRes_HRESULT_FROM_WRes(WRes_error) - в случае неожиданной ошибки в function обработки потоков.

**Нативный результат:** `SRes`.

**Форма вызова [`MtDec_Code`](../archive.lm2#L7183):**

```lm2
archive\lzma_sdk\MtDec_Code(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L186) · [MtDec.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L192)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_721336b99185d769"></a>
## `MtDec_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtDec` | Состояние многопоточного сжатия или распаковки. † |

```c
void MtDec_Construct ( CMtDec * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MtDec_Construct`](../archive.lm2#L7209):**

```lm2
archive\lzma_sdk\MtDec_Construct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L183)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_75ecb90ac962c66b"></a>
## `MtDec_Destruct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtDec` | Состояние многопоточного сжатия или распаковки. † |

```c
void MtDec_Destruct ( CMtDec * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MtDec_Destruct`](../archive.lm2#L7214):**

```lm2
archive\lzma_sdk\MtDec_Destruct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L184)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_756fca6f956a5b3c"></a>
## `MtDec_GetCrossBuff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtDec` | Состояние многопоточного сжатия или распаковки. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * MtDec_GetCrossBuff ( CMtDec * p )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`MtDec_GetCrossBuff`](../archive.lm2#L7201):**

```lm2
archive\lzma_sdk\MtDec_GetCrossBuff(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L193)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bf4c6e3472bfa8b7"></a>
## `MtDec_PrepareRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtDec` | Состояние многопоточного сжатия или распаковки. † |

**Тип результата LMX:** `int`.

```c
int MtDec_PrepareRead ( CMtDec * p )
```

**Нативный результат:** `int`.

**Форма вызова [`MtDec_PrepareRead`](../archive.lm2#L7192):**

```lm2
archive\lzma_sdk\MtDec_PrepareRead(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L195)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_288615ba6cf109fe"></a>
## `MtDec_Read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtDec` | Состояние многопоточного сжатия или распаковки. † |
| `inLim` | `@size_t` | Длина в байтах входного диапазона, возвращаемого устройством чтения многопоточного декодера. † |

**Тип результата LMX:** `@const_Byte`.

```c
const Byte * MtDec_Read ( CMtDec * p , size_t * inLim )
```

**Нативный результат:** `const Byte *`.

**Форма вызова [`MtDec_Read`](../archive.lm2#L5695):**

```lm2
archive\lzma_sdk\MtDec_Read(input_p input_inLim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L196)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9f871b498a7b2046"></a>
## `MtProgressThunk_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtProgressThunk` | Адаптер функции прогресса с общим CMtProgress и собственными входным и выходным счётчиками. † |

```c
void MtProgressThunk_CreateVTable ( CMtProgressThunk * p )
```

**Нативный результат:** `void`.

**Форма вызова [`MtProgressThunk_CreateVTable`](../archive.lm2#L7247):**

```lm2
archive\lzma_sdk\MtProgressThunk_CreateVTable(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtCoder.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L38) · [MtCoder.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L36)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0572204ee180fa13"></a>
## `MtProgress_GetError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtProgress` | Синхронизированное состояние прогресса с функцией обратного вызова, накопленными входным и выходным размерами, ошибкой и критической секцией. † |

**Тип результата LMX:** `SRes`.

```c
SRes MtProgress_GetError ( CMtProgress * p )
```

**Нативный результат:** `SRes`.

**Форма вызова [`MtProgress_GetError`](../archive.lm2#L7233):**

```lm2
archive\lzma_sdk\MtProgress_GetError(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L36) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_378cd2be3c74be7f"></a>
## `MtProgress_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtProgress` | Синхронизированное состояние прогресса с функцией обратного вызова, накопленными входным и выходным размерами, ошибкой и критической секцией. † |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |

```c
void MtProgress_Init ( CMtProgress * p , ICompressProgressPtr progress )
```

**Нативный результат:** `void`.

**Форма вызова [`MtProgress_Init`](../archive.lm2#L5706):**

```lm2
archive\lzma_sdk\MtProgress_Init(input_p input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L33) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_700ad6e3c0bcadef"></a>
## `MtProgress_ProgressAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtProgress` | Синхронизированное состояние прогресса с функцией обратного вызова, накопленными входным и выходным размерами, ошибкой и критической секцией. † |
| `inSize` | `UInt64` | Дополнительное число входных байтов, прибавляемое к общему прогрессу. † |
| `outSize` | `UInt64` | Дополнительное число выходных байтов, прибавляемое к общему прогрессу. † |

**Тип результата LMX:** `SRes`.

```c
SRes MtProgress_ProgressAdd ( CMtProgress * p , UInt64 inSize , UInt64 outSize )
```

**Нативный результат:** `SRes`.

**Форма вызова [`MtProgress_ProgressAdd`](../archive.lm2#L5731):**

```lm2
archive\lzma_sdk\MtProgress_ProgressAdd(input_p input_inSize input_outSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L35) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d634784551208bb4"></a>
## `MtProgress_Progress_ST`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtProgress` | Синхронизированное состояние прогресса с функцией обратного вызова, накопленными входным и выходным размерами, ошибкой и критической секцией. † |

**Тип результата LMX:** `SRes`.

```c
SRes MtProgress_Progress_ST ( CMtProgress * p )
```

**Нативный результат:** `SRes`.

**Форма вызова [`MtProgress_Progress_ST`](../archive.lm2#L7238):**

```lm2
archive\lzma_sdk\MtProgress_Progress_ST(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L34) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1c7a3683e020d9ab"></a>
## `MtProgress_SetError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CMtProgress` | Синхронизированное состояние прогресса с функцией обратного вызова, накопленными входным и выходным размерами, ошибкой и критической секцией. † |
| `res` | `SRes` | Код состояния, сохраняемый как общий результат прогресса или ошибки. † |

```c
void MtProgress_SetError ( CMtProgress * p , SRes res )
```

**Нативный результат:** `void`.

**Форма вызова [`MtProgress_SetError`](../archive.lm2#L5717):**

```lm2
archive\lzma_sdk\MtProgress_SetError(input_p input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L37) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fdaaec6546c064eb"></a>
## `MyAlloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Запрашиваемый размер выделения памяти в байтах. † |

**Тип результата LMX:** `@EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void * MyAlloc ( size_t size )
```

разрешено, так как free(NULL) MyAlloc(0) : возвращает NULL : но malloc(0) разрешено возвращать NULL или non_NULL MyRealloc(NULL, 0) : returns NULL : но realloc(NULL, 0) может возвращать NULL или non_NULL. MyRealloc() аналогичен realloc() в следующих случаях: MyRealloc(non_NULL, 0) :  возвращает NULL и всегда вызывает MyFree(ptr) MyRealloc(NULL, non_ZERO) :  возвращает NULL, если выделение не удалось. MyRealloc(non_NULL, non_ZERO) :  возвращает NULL, если не удалось перераспределение.

**Нативный результат:** `EXTERN_C_BEGIN void *`.

**Форма вызова [`MyAlloc`](../archive.lm2#L7626):**

```lm2
archive\lzma_sdk\MyAlloc(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L11) · [Alloc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L21)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_50edf92c04c9fa3d"></a>
## `MyFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@` | Блок памяти, освобождаемый соответствующим распределителем SDK. † |

```c
void MyFree ( void * address )
```

**Нативный результат:** `void`.

**Форма вызова [`MyFree`](../archive.lm2#L6819):**

```lm2
archive\lzma_sdk\MyFree(input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L22)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_995b18af81b1d421"></a>
## `MyRealloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@` | Существующий блок для изменения размера либо NULL для нового выделения. † |
| `size` | `size_t` | Запрашиваемый размер выделения памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
void * MyRealloc ( void * address , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`MyRealloc`](../archive.lm2#L6454):**

```lm2
archive\lzma_sdk\MyRealloc(input_address input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L23)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e9065355e35f6e3e"></a>
## `My_SetDefaultDllDirectories`

### Аргументы

Без аргументов.

**Тип результата LMX:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void My_SetDefaultDllDirectories ( void )
```

DllSecur.h -- DLL загрузка для безопасности 2023-03-03 : Игорь Павлов : Public Domain

**Нативный результат:** `EXTERN_C_BEGIN void`.

**Форма вызова [`My_SetDefaultDllDirectories`](../archive.lm2#L6750):**

```lm2
archive\lzma_sdk\My_SetDefaultDllDirectories()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [DllSecur.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L1) · [DllSecur.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L13)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bb3fcdeabc8cc937"></a>
## `OutFile_Open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |
| `name` | `const_char_ptr` | Путь файловой системы, открываемый для ввода или вывода; вариант W принимает широкие символы. † |

**Тип результата LMX:** `WRes`.

```c
WRes OutFile_Open ( CSzFile * p , const char * name )
```

**Нативный результат:** `WRes`.

**Форма вызова [`OutFile_Open`](../archive.lm2#L5914):**

```lm2
archive\lzma_sdk\OutFile_Open(input_p input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-88)

Источник: [7zFile.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L40)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_28118bd0c223b982"></a>
## `OutFile_OpenW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzFile` | Файловый дескриптор SDK сжатия. † |
| `name` | `@const_WCHAR` | Путь файловой системы, открываемый для ввода или вывода; вариант W принимает широкие символы. † |

**Тип результата LMX:** `WRes`.

```c
WRes OutFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Нативный результат:** `WRes`.

**Форма вызова [`OutFile_OpenW`](../archive.lm2#L5988):**

```lm2
archive\lzma_sdk\OutFile_OpenW(input_p input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zFile.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zFile.c&lang=ru#line-112)

Источник: [7zFile.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L44)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a4393a2a7c06427f"></a>
## `Ppmd7_Alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |
| `size` | `UInt32` | Размер области памяти модели PPMd в байтах. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `BoolInt`.

```c
BoolInt Ppmd7_Alloc ( CPpmd7 * p , UInt32 size , ISzAllocPtr alloc )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`Ppmd7_Alloc`](../archive.lm2#L5756):**

```lm2
archive\lzma_sdk\Ppmd7_Alloc(input_p input_size input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-92)

Источник: [Ppmd7.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L107)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_4ad7b33260f1f11d"></a>
## `Ppmd7_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |

```c
void Ppmd7_Construct ( CPpmd7 * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Ppmd7_Construct`](../archive.lm2#L7271):**

```lm2
archive\lzma_sdk\Ppmd7_Construct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-52)

Источник: [Ppmd7.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L106)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_66ee8b34b2b5e9a7"></a>
## `Ppmd7_Free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void Ppmd7_Free ( CPpmd7 * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`Ppmd7_Free`](../archive.lm2#L5742):**

```lm2
archive\lzma_sdk\Ppmd7_Free(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-84)

Источник: [Ppmd7.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L108)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_463e36d7276ad98c"></a>
## `Ppmd7_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |
| `maxOrder` | `uint` | Максимальный порядок контекста модели предсказания PPMd. † |

```c
void Ppmd7_Init ( CPpmd7 * p , unsigned maxOrder )
```

**Нативный результат:** `void`.

**Форма вызова [`Ppmd7_Init`](../archive.lm2#L5781):**

```lm2
archive\lzma_sdk\Ppmd7_Init(input_p input_maxOrder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-431)

Источник: [Ppmd7.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L109)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_268116de36e5df14"></a>
## `Ppmd7_MakeEscFreq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |
| `numMasked` | `uint` | Число символов, исключённых маской при оценке частоты ухода из контекста. † |
| `scale` | `@UInt32` | Получает оценённую частоту символа ухода из текущего контекста PPMd. † |

**Тип результата LMX:** `@CPpmd_See`.

```c
CPpmd_See * Ppmd7_MakeEscFreq ( CPpmd7 * p , unsigned numMasked , UInt32 * scale )
```

**Нативный результат:** `CPpmd_See *`.

**Форма вызова [`Ppmd7_MakeEscFreq`](../archive.lm2#L5795):**

```lm2
archive\lzma_sdk\Ppmd7_MakeEscFreq(input_p input_numMasked input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-930)

Источник: [Ppmd7.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9a420dc2b9529c3e"></a>
## `Ppmd7_Update1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |

```c
void Ppmd7_Update1 ( CPpmd7 * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Ppmd7_Update1`](../archive.lm2#L7276):**

```lm2
archive\lzma_sdk\Ppmd7_Update1(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-970)

Источник: [Ppmd7.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L119)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_67008ba256df9164"></a>
## `Ppmd7_Update1_0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |

```c
void Ppmd7_Update1_0 ( CPpmd7 * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Ppmd7_Update1_0`](../archive.lm2#L7281):**

```lm2
archive\lzma_sdk\Ppmd7_Update1_0(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7.c:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-988)

Источник: [Ppmd7.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L120)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f4cfc7d0816c0c7f"></a>
## `Ppmd7_Update2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |

```c
void Ppmd7_Update2 ( CPpmd7 * p )
```

void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

**Нативный результат:** `void`.

**Форма вызова [`Ppmd7_Update2`](../archive.lm2#L7288):**

```lm2
archive\lzma_sdk\Ppmd7_Update2(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-1016)

Источник: [Ppmd7.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.c#L1005) · [Ppmd7.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L121)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_245f2256db21757c"></a>
## `Ppmd7a_DecodeSymbol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |

**Тип результата LMX:** `int`.

```c
int Ppmd7a_DecodeSymbol ( CPpmd7 * p )
```

**Нативный результат:** `int`.

**Форма вызова [`Ppmd7a_DecodeSymbol`](../archive.lm2#L7257):**

```lm2
archive\lzma_sdk\Ppmd7a_DecodeSymbol(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L163)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8db2325d20765e99"></a>
## `Ppmd7a_RangeDec_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7_RangeDec` | Состояние диапазонного декодера PPMd с входным байтовым потоком и арифметическими состояниями диапазона и кода. † |

**Тип результата LMX:** `BoolInt`.

```c
BoolInt Ppmd7a_RangeDec_Init ( CPpmd7_RangeDec * p )
```

Ppmd7a_* : исходный PPMdH

**Нативный результат:** `BoolInt`.

**Форма вызова [`Ppmd7a_RangeDec_Init`](../archive.lm2#L7309):**

```lm2
archive\lzma_sdk\Ppmd7a_RangeDec_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L160) · [Ppmd7.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L161) · [Ppmd7.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L59)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_85c270961063ece7"></a>
## `Ppmd7z_DecodeSymbol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |

**Тип результата LMX:** `int`.

```c
int Ppmd7z_DecodeSymbol ( CPpmd7 * p )
```

Z7_FORCE_INLINE статический

**Нативный результат:** `int`.

**Форма вызова [`Ppmd7z_DecodeSymbol`](../archive.lm2#L7263):**

```lm2
archive\lzma_sdk\Ppmd7z_DecodeSymbol(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7Dec.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=ru#line-64)

Источник: [Ppmd7Dec.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L62) · [Ppmd7.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L168)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cffad1c5bc3d1803"></a>
## `Ppmd7z_EncodeSymbols`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |
| `buf` | `@const_Byte` | Первый входной байт последовательности кодируемых символов. † |
| `lim` | `@const_Byte` | Указатель сразу за последним байтом входной последовательности символов. † |

```c
void Ppmd7z_EncodeSymbols ( CPpmd7 * p , const Byte * buf , const Byte * lim )
```

void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

**Нативный результат:** `void`.

**Форма вызова [`Ppmd7z_EncodeSymbols`](../archive.lm2#L5770):**

```lm2
archive\lzma_sdk\Ppmd7z_EncodeSymbols(input_p input_buf input_lim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L176) · [Ppmd7.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L177)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7a7443e8c6e09c65"></a>
## `Ppmd7z_Flush_RangeEnc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |

```c
void Ppmd7z_Flush_RangeEnc ( CPpmd7 * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Ppmd7z_Flush_RangeEnc`](../archive.lm2#L7293):**

```lm2
archive\lzma_sdk\Ppmd7z_Flush_RangeEnc(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L175)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_dc4661165c5a4a2b"></a>
## `Ppmd7z_Init_RangeEnc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7` | Модель и состояние кодирования PPMd. † |

```c
void Ppmd7z_Init_RangeEnc ( CPpmd7 * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Ppmd7z_Init_RangeEnc`](../archive.lm2#L7298):**

```lm2
archive\lzma_sdk\Ppmd7z_Init_RangeEnc(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L174)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_95482de3e29f1f83"></a>
## `Ppmd7z_RangeDec_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CPpmd7_RangeDec` | Состояние диапазонного декодера PPMd с входным байтовым потоком и арифметическими состояниями диапазона и кода. † |

**Тип результата LMX:** `BoolInt`.

```c
BoolInt Ppmd7z_RangeDec_Init ( CPpmd7_RangeDec * p )
```

Ppmd7z_*: модифицированный PPMdH с кодером диапазона 7z.

Ppmd7Dec.c — Ppmd7z (PPMdH с кодером диапазона 7z) Декодер 2023-09-07 : Игорь Павлов: общественное достояние. Этот код основан на:
PPMd var.H (2001): Дмитрий Шкарин : Public Domain

**Нативный результат:** `BoolInt`.

**Форма вызова [`Ppmd7z_RangeDec_Init`](../archive.lm2#L7315):**

```lm2
archive\lzma_sdk\Ppmd7z_RangeDec_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Ppmd7Dec.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=ru#line-16)

Источник: [Ppmd7Dec.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L1) · [Ppmd7.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L165) · [Ppmd7.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L166) · [Ppmd7.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L59)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c83bc8c5436dd03e"></a>
## `SecToLook_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSecToLook` | Обёртка последовательного ввода над ILookInStream, использующая интерфейс предварительного просмотра. † |

```c
void SecToLook_CreateVTable ( CSecToLook * p )
```

**Нативный результат:** `void`.

**Форма вызова [`SecToLook_CreateVTable`](../archive.lm2#L7324):**

```lm2
archive\lzma_sdk\SecToLook_CreateVTable(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zStream.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-185)

Источник: [7zTypes.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L434) · [7zTypes.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6c3761bb2a237aab"></a>
## `SecToRead_CreateVTable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSecToRead` | Обёртка последовательного ввода над операцией Read потока ILookInStream. † |

```c
void SecToRead_CreateVTable ( CSecToRead * p )
```

**Нативный результат:** `void`.

**Форма вызова [`SecToRead_CreateVTable`](../archive.lm2#L7333):**

```lm2
archive\lzma_sdk\SecToRead_CreateVTable(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zStream.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-196)

Источник: [7zTypes.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L444) · [7zTypes.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L442)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cbbac3ae80ea81f9"></a>
## `Semaphore_Close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSemaphore` | Семафор синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes Semaphore_Close ( CSemaphore * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Semaphore_Close`](../archive.lm2#L7343):**

```lm2
archive\lzma_sdk\Semaphore_Close(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L238)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_50f6fe8945c11884"></a>
## `Semaphore_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSemaphore` | Семафор синхронизации потоков. † |
| `initCount` | `UInt32` | Начальное число доступных разрешений семафора. † |
| `maxCount` | `UInt32` | Максимально допустимое значение счётчика семафора. † |

**Тип результата LMX:** `WRes`.

```c
WRes Semaphore_Create ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Semaphore_Create`](../archive.lm2#L5821):**

```lm2
archive\lzma_sdk\Semaphore_Create(input_p input_initCount input_maxCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L181)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_643fd9fea1b0664d"></a>
## `Semaphore_OptCreateInit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSemaphore` | Семафор синхронизации потоков. † |
| `initCount` | `UInt32` | Начальное число доступных разрешений семафора. † |
| `maxCount` | `UInt32` | Максимально допустимое значение счётчика семафора. † |

**Тип результата LMX:** `WRes`.

```c
WRes Semaphore_OptCreateInit ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Semaphore_OptCreateInit`](../archive.lm2#L5828):**

```lm2
archive\lzma_sdk\Semaphore_OptCreateInit(input_p input_initCount input_maxCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L182)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5066e7d365b195a9"></a>
## `Semaphore_Release1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSemaphore` | Семафор синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes Semaphore_Release1 ( CSemaphore * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Semaphore_Release1`](../archive.lm2#L7348):**

```lm2
archive\lzma_sdk\Semaphore_Release1(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L184)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2db4164d6bc8d494"></a>
## `Semaphore_ReleaseN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSemaphore` | Семафор синхронизации потоков. † |
| `num` | `UInt32` | Число разрешений, добавляемых семафору. † |

**Тип результата LMX:** `WRes`.

```c
WRes Semaphore_ReleaseN ( CSemaphore * p , UInt32 num )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Semaphore_ReleaseN`](../archive.lm2#L5807):**

```lm2
archive\lzma_sdk\Semaphore_ReleaseN(input_p input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L183)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c2112f2f32071215"></a>
## `Semaphore_Wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSemaphore` | Семафор синхронизации потоков. † |

**Тип результата LMX:** `WRes`.

```c
WRes Semaphore_Wait ( CSemaphore * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Semaphore_Wait`](../archive.lm2#L7353):**

```lm2
archive\lzma_sdk\Semaphore_Wait(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L237)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3af223889aafd1b0"></a>
## `SeqInStream_ReadByte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `buf` | `@Byte` | Выходное место для одного входного байта. † |

**Тип результата LMX:** `SRes`.

```c
SRes SeqInStream_ReadByte ( ISeqInStreamPtr stream , Byte * buf )
```

SRes SeqInStream_Read (stream ISeqInStreamPtr, void *buf, размер size_t); SRes SeqInStream_Read2 (stream ISeqInStreamPtr, void *buf, размер size_t, SRes errorType);

SRes SeqInStream_Read2(ISeqInStreamPtr stream, void *buf, size_t size, SRes errorType)
{
while (size != 0)
{
size_t processed = size;
RINOK(ISeqInStream_Read(stream, buf, &processed))
if (processed == 0)
return errorType;
buf = (void *)((Byte *)buf + processed);
size -= processed;
}
return SZ_OK;
}

SRes SeqInStream_Read(ISeqInStreamPtr stream, void *buf, size_t size)
{
return SeqInStream_Read2(stream, buf, size, SZ_ERROR_INPUT_EOF);
}

**Нативный результат:** `SRes`.

**Форма вызова [`SeqInStream_ReadByte`](../archive.lm2#L4774):**

```lm2
archive\lzma_sdk\SeqInStream_ReadByte(input_stream input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zStream.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-52)

Источник: [7zStream.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L30) · [7zTypes.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L353) · [7zTypes.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L355)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e604efaf8baf89a2"></a>
## `SeqInStream_ReadMax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `buf` | `@` | Выходной буфер для байтов до запрошенного количества либо конца потока. † |
| `processedSize` | `@size_t` | Максимальное запрошенное число байтов на входе; получает фактическое число, включая неполное чтение в конце потока. † |

**Тип результата LMX:** `SRes`.

```c
SRes SeqInStream_ReadMax ( ISeqInStreamPtr stream , void * buf , size_t * processedSize )
```

попробуйте прочитать столько, сколько доступно в stream и ограничено (*processedSize)

7zStream.c -- 7z Потоковые function 2023-04-02 : Игорь Павлов : Общественное достояние

**Нативный результат:** `SRes`.

**Форма вызова [`SeqInStream_ReadMax`](../archive.lm2#L4789):**

```lm2
archive\lzma_sdk\SeqInStream_ReadMax(input_stream input_buf input_processedSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zStream.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zStream.c&lang=ru#line-11)

Источник: [7zStream.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L1) · [7zTypes.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L350) · [7zTypes.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L351)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6058ff26ea4d79ba"></a>
## `Sha256Prepare`

### Аргументы

Без аргументов.

```c
void Sha256Prepare ( void )
```

вызовите Sha256Prepare() один раз при запуске программы. Он подготавливает все поддерживаемые реализации и определяет самую быструю реализацию.

**Нативный результат:** `void`.

**Форма вызова [`Sha256Prepare`](../archive.lm2#L6786):**

```lm2
archive\lzma_sdk\Sha256Prepare()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [Sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L77) · [Sha256.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1bf0462f6e2bb8cd"></a>
## `Sha256_Final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSha256` | Состояние поэтапного хеширования SHA-256. † |
| `digest` | `@Byte` | Выходная память для 32-байтной суммы SHA-256. † |

```c
void Sha256_Final ( CSha256 * p , Byte * digest )
```

**Нативный результат:** `void`.

**Форма вызова [`Sha256_Final`](../archive.lm2#L5839):**

```lm2
archive\lzma_sdk\Sha256_Final(input_p input_digest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cac6b8088009928a"></a>
## `Sha256_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSha256` | Состояние поэтапного хеширования SHA-256. † |

```c
void Sha256_Init ( CSha256 * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Sha256_Init`](../archive.lm2#L7362):**

```lm2
archive\lzma_sdk\Sha256_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_417b3d3b006effd9"></a>
## `Sha256_InitState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSha256` | Состояние поэтапного хеширования SHA-256. † |

```c
void Sha256_InitState ( CSha256 * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Sha256_InitState`](../archive.lm2#L7367):**

```lm2
archive\lzma_sdk\Sha256_InitState(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ff5051eb8ecbf20d"></a>
## `Sha256_SetFunction`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSha256` | Состояние поэтапного хеширования SHA-256. † |
| `algo` | `uint` | Выбор реализации SHA-256: обычная или самая быстрая, программная либо аппаратная. † |

**Тип результата LMX:** `BoolInt`.

```c
BoolInt Sha256_SetFunction ( CSha256 * p , unsigned algo )
```

Sha256_SetFunction()

**Результат:** 0 - значение (алгоритм) не поддерживается, и func_UpdateBlocks не менялось. 1 - func_UpdateBlocks  был установлен в соответствии со значением (алгоритм).

**Форма вызова [`Sha256_SetFunction`](../archive.lm2#L5867):**

```lm2
archive\lzma_sdk\Sha256_SetFunction(input_p input_algo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L58) · [Sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1847108accd55c54"></a>
## `Sha256_Update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSha256` | Состояние поэтапного хеширования SHA-256. † |
| `data` | `@const_Byte` | Входные байты, добавляемые в вычисление SHA-256. † |
| `size` | `size_t` | Число байтов сообщения в этом обновлении. † |

```c
void Sha256_Update ( CSha256 * p , const Byte * data , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`Sha256_Update`](../archive.lm2#L5852):**

```lm2
archive\lzma_sdk\Sha256_Update(input_p input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_46dd6a691edb7b39"></a>
## `SzAlloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `size` | `size_t` | Запрашиваемый размер выделения памяти в байтах. † |

**Тип результата LMX:** `@EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void * SzAlloc ( ISzAllocPtr p , size_t size )
```

7zAlloc.h -- function распределения 2023-03-04 : Игорь Павлов : Общественное достояние

**Нативный результат:** `EXTERN_C_BEGIN void *`.

**Форма вызова [`SzAlloc`](../archive.lm2#L4846):**

```lm2
archive\lzma_sdk\SzAlloc(input_p input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zAlloc.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-38)

Источник: [7zAlloc.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L1) · [7zAlloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L11)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a8513a999a59f4c9"></a>
## `SzAllocTemp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `size` | `size_t` | Запрашиваемый размер выделения памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
void * SzAllocTemp ( ISzAllocPtr p , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`SzAllocTemp`](../archive.lm2#L4834):**

```lm2
archive\lzma_sdk\SzAllocTemp(input_p input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zAlloc.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-59)

Источник: [7zAlloc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L14)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_129fb708ed963e15"></a>
## `SzArEx_Extract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@const_CSzArEx` | Каталог и метаданные декодирования архива 7-Zip. † |
| `inStream` | `ILookInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `fileIndex` | `UInt32` | Index файла |
| `blockIndex` | `@UInt32` | Index solid block |
| `outBuffer` | `@@Byte` | Указатель на указатель на выходной буфер, выделенный с помощью allocMain. |
| `outBufferSize` | `@size_t` | Размер выходного buffer |
| `offset` | `@size_t` | Offset stream нужного файла в *outBuffer |
| `outSizeProcessed` | `@size_t` | Размер файла в *outBuffer |
| `allocMain` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `allocTemp` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes SzArEx_Extract ( const CSzArEx * db , ILookInStreamPtr inStream , UInt32 fileIndex , UInt32 * blockIndex , Byte * * outBuffer , size_t * outBufferSize , size_t * offset , size_t * outSizeProcessed , ISzAllocPtr allocMain , ISzAllocPtr allocTemp )
```

SzArEx_Extract извлекает файл из архива

outBuffer должен быть 0 перед первым вызовом для каждого нового архива.

Извлечение cache:
Если вам нужно распаковать более одного файла, вы можете отправить эти значения из предыдущего вызова:
blockIndex,
outBuffer,
outBufferSize
Вы можете рассматривать "*outBuffer" как cache сплошного блока. Если ваш архив надежный, это увеличит скорость распаковки.

Если вы используете внешнюю function, вы можете объявить эти переменные cache 3 (blockIndex, outBuffer, outBufferSize) as static в этой внешней function.

Освободите *outBuffer и установите для *outBuffer значение 0, если вы хотите очистить cache.

**Нативный результат:** `SRes`.

**Форма вызова [`SzArEx_Extract`](../archive.lm2#L6514):**

```lm2
archive\lzma_sdk\SzArEx_Extract(input_db input_inStream input_fileIndex input_blockIndex input_outBuffer input_outBufferSize input_offset input_outSizeProcessed input_allocMain input_allocTemp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zArcIn.c:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-1603)

Источник: [7z.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L155) · [7z.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L175) · [7z.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L179) · [7z.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L178) · [7z.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L182) · [7z.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L180) · [7z.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L181) · [7z.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L183)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_045ea1790a6ee0bc"></a>
## `SzArEx_Free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzArEx` | Каталог и метаданные декодирования архива 7-Zip. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void SzArEx_Free ( CSzArEx * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`SzArEx_Free`](../archive.lm2#L5896):**

```lm2
archive\lzma_sdk\SzArEx_Free(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L136)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7915902e2274ebd4"></a>
## `SzArEx_GetFileNameUtf16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CSzArEx` | Каталог и метаданные декодирования архива 7-Zip. † |
| `fileIndex` | `size_t` | Индекс члена архива, для которого запрашивается имя UTF-16. † |
| `dest` | `@UInt16` | Выходной буфер кодовых единиц UTF-16 с завершающим нулём; NULL запрашивает требуемую длину в 16-битных единицах. † |

**Тип результата LMX:** `size_t`.

```c
size_t SzArEx_GetFileNameUtf16 ( const CSzArEx * p , size_t fileIndex , UInt16 * dest )
```

если dest == NULL, return value указывает требуемый размер buffer в битовых символах 16, включая символ, завершающийся нулем. если dest != NULL, return value определяет количество битовых символов 16, записываемых в dest, включая символ, заканчивающийся нулем.

**Нативный результат:** `size_t`.

**Форма вызова [`SzArEx_GetFileNameUtf16`](../archive.lm2#L6531):**

```lm2
archive\lzma_sdk\SzArEx_GetFileNameUtf16(input_p input_fileIndex input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zArcIn.c:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-1680)

Источник: [7z.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L140) · [7z.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_891e9f66a39807ee"></a>
## `SzArEx_GetFolderFullPackSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CSzArEx` | Каталог и метаданные декодирования архива 7-Zip. † |
| `folderIndex` | `UInt32` | Индекс папки кодирования 7z, которая может содержать непрерывно сжатую группу нескольких файлов архива. † |
| `resSize` | `@UInt64` | Получает суммарный сжатый размер всех потоков выбранной папки в байтах. † |

**Тип результата LMX:** `int`.

```c
int SzArEx_GetFolderFullPackSize ( const CSzArEx * p , UInt32 folderIndex , UInt64 * resSize )
```

**Нативный результат:** `int`.

**Форма вызова `SzArEx_GetFolderFullPackSize`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [7z.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L138)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_402528a16b0f02bc"></a>
## `SzArEx_GetFolderStreamPos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CSzArEx` | Каталог и метаданные декодирования архива 7-Zip. † |
| `folderIndex` | `UInt32` | Индекс папки кодирования 7z, которая может содержать непрерывно сжатую группу нескольких файлов архива. † |
| `indexInFolder` | `UInt32` | Индекс сжатого потока внутри выбранной папки кодирования. † |

**Тип результата LMX:** `UInt64`.

```c
UInt64 SzArEx_GetFolderStreamPos ( const CSzArEx * p , UInt32 folderIndex , UInt32 indexInFolder )
```

**Нативный результат:** `UInt64`.

**Форма вызова `SzArEx_GetFolderStreamPos`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [7z.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L137)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e593529153a14804"></a>
## `SzArEx_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzArEx` | Каталог и метаданные декодирования архива 7-Zip. † |

```c
void SzArEx_Init ( CSzArEx * p )
```

**Нативный результат:** `void`.

**Форма вызова [`SzArEx_Init`](../archive.lm2#L7376):**

```lm2
archive\lzma_sdk\SzArEx_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_095cda4e784a1bfd"></a>
## `SzArEx_Open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CSzArEx` | Каталог и метаданные декодирования архива 7-Zip. † |
| `inStream` | `ILookInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `allocMain` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `allocTemp` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes SzArEx_Open ( CSzArEx * p , ILookInStreamPtr inStream , ISzAllocPtr allocMain , ISzAllocPtr allocTemp )
```

SzArEx_Open Ошибки: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

**Нативный результат:** `SRes`.

**Форма вызова [`SzArEx_Open`](../archive.lm2#L5885):**

```lm2
archive\lzma_sdk\SzArEx_Open(input_p input_inStream input_allocMain input_allocTemp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zArcIn.c:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-1593)

Источник: [7z.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L188) · [7z.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L199)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_370a7833effae010"></a>
## `SzAr_DecodeFolder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CSzAr` | Каталог и метаданные декодирования архива 7-Zip. † |
| `folderIndex` | `UInt32` | Индекс папки кодирования 7z, которая может содержать непрерывно сжатую группу нескольких файлов архива. † |
| `stream` | `ILookInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `startPos` | `UInt64` | Базовое смещение во входном потоке в байтах, прибавляемое к позициям сжатых потоков папки. † |
| `outBuffer` | `@Byte` | Буфер назначения всех распакованных данных папки. † |
| `outSize` | `size_t` | Длина выхода в байтах, которая должна совпадать с объявленным несжатым размером папки. † |
| `allocMain` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes SzAr_DecodeFolder ( const CSzAr * p , UInt32 folderIndex , ILookInStreamPtr stream , UInt64 startPos , Byte * outBuffer , size_t outSize , ISzAllocPtr allocMain )
```

**Нативный результат:** `SRes`.

**Форма вызова [`SzAr_DecodeFolder`](../archive.lm2#L6565):**

```lm2
archive\lzma_sdk\SzAr_DecodeFolder(input_p input_folderIndex input_stream input_startPos input_outBuffer input_outSize input_allocMain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zDec.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zDec.c&lang=ru#line-630)

Источник: [7z.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L100)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_67e42cf1bc4e0005"></a>
## `SzAr_GetFolderUnpackSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CSzAr` | Каталог и метаданные декодирования архива 7-Zip. † |
| `folderIndex` | `UInt32` | Индекс папки кодирования 7z, которая может содержать непрерывно сжатую группу нескольких файлов архива. † |

**Тип результата LMX:** `UInt64`.

```c
UInt64 SzAr_GetFolderUnpackSize ( const CSzAr * p , UInt32 folderIndex )
```

**Нативный результат:** `UInt64`.

**Форма вызова [`SzAr_GetFolderUnpackSize`](../archive.lm2#L6543):**

```lm2
archive\lzma_sdk\SzAr_GetFolderUnpackSize(input_p input_folderIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zArcIn.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-816)

Источник: [7z.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L98)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0fde5807fe2e6492"></a>
## `SzFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `address` | `@` | Блок памяти, освобождаемый соответствующим распределителем SDK. † |

```c
void SzFree ( ISzAllocPtr p , void * address )
```

**Нативный результат:** `void`.

**Форма вызова [`SzFree`](../archive.lm2#L4816):**

```lm2
archive\lzma_sdk\SzFree(input_p input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zAlloc.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-49)

Источник: [7zAlloc.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L12)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6380116b057a9c7a"></a>
## `SzFreeTemp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `address` | `@` | Блок памяти, освобождаемый соответствующим распределителем SDK. † |

```c
void SzFreeTemp ( ISzAllocPtr p , void * address )
```

**Нативный результат:** `void`.

**Форма вызова [`SzFreeTemp`](../archive.lm2#L4822):**

```lm2
archive\lzma_sdk\SzFreeTemp(input_p input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zAlloc.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zAlloc.c&lang=ru#line-75)

Источник: [7zAlloc.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L15)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b7c78653b4b87f51"></a>
## `SzGetNextFolderItem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@CSzFolder` | Выходной граф кодирования папки 7z: кодеры, связи потоков и индексы сжатых потоков. † |
| `sd` | `@CSzData` | Входной диапазон байтов и оставшаяся длина, обновляемые при разборе графа кодирования следующей папки. † |

**Тип результата LMX:** `SRes`.

```c
SRes SzGetNextFolderItem ( CSzFolder * f , CSzData * sd )
```

**Нативный результат:** `SRes`.

**Форма вызова [`SzGetNextFolderItem`](../archive.lm2#L6000):**

```lm2
archive\lzma_sdk\SzGetNextFolderItem(input_f input_sd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zArcIn.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-424)

Источник: [7z.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L54) · [7z.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L51) · [7z.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L20)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e78321a45061d3f5"></a>
## `ThreadNextGroup_GetNext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CThreadNextGroup` | Состояние выбора группы процессоров с числом групп и индексом следующей группы. † |

**Тип результата LMX:** `uint`.

```c
unsigned ThreadNextGroup_GetNext ( CThreadNextGroup * p )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`ThreadNextGroup_GetNext`](../archive.lm2#L7423):**

```lm2
archive\lzma_sdk\ThreadNextGroup_GetNext(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L157) · [Threads.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L154)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a024fae4902e247a"></a>
## `ThreadNextGroup_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CThreadNextGroup` | Состояние выбора группы процессоров с числом групп и индексом следующей группы. † |
| `numGroups` | `uint` | Число групп процессоров, между которыми распределяется размещение потоков. † |
| `startGroup` | `uint` | Начальный индекс группы процессоров для последующего выбора групп. † |

```c
void ThreadNextGroup_Init ( CThreadNextGroup * p , unsigned numGroups , unsigned startGroup )
```

**Нативный результат:** `void`.

**Форма вызова [`ThreadNextGroup_Init`](../archive.lm2#L6013):**

```lm2
archive\lzma_sdk\ThreadNextGroup_Init(input_p input_numGroups input_startGroup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L156) · [Threads.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L154)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_256df3f9057a57c2"></a>
## `Thread_Close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CThread` | Объект рабочего потока выполнения. † |

**Тип результата LMX:** `WRes`.

```c
WRes Thread_Close ( CThread * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Thread_Close`](../archive.lm2#L7408):**

```lm2
archive\lzma_sdk\Thread_Close(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L83)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_001f7fa8d8478dc0"></a>
## `Thread_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CThread` | Объект рабочего потока выполнения. † |
| `func` | `THREAD_FUNC_TYPE` | Функция входа потока, вызываемая с param. † |
| `param` | `LPVOID` | Непрозрачный аргумент, передаваемый функции входа нового потока. † |

**Тип результата LMX:** `WRes`.

```c
WRes Thread_Create ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Thread_Create`](../archive.lm2#L6027):**

```lm2
archive\lzma_sdk\Thread_Create(input_p input_func input_param)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L138)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d2724a75ee394086"></a>
## `Thread_Create_With_Affinity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CThread` | Объект рабочего потока выполнения. † |
| `func` | `THREAD_FUNC_TYPE` | Функция входа потока, вызываемая с param. † |
| `param` | `LPVOID` | Непрозрачный аргумент, передаваемый функции входа нового потока. † |
| `affinity` | `CAffinityMask` | Битовая маска процессоров, на которых может выполняться новый поток. † |

**Тип результата LMX:** `WRes`.

```c
WRes Thread_Create_With_Affinity ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , CAffinityMask affinity )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Thread_Create_With_Affinity`](../archive.lm2#L6043):**

```lm2
archive\lzma_sdk\Thread_Create_With_Affinity(input_p input_func input_param input_affinity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L139)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5f33c35acd21637f"></a>
## `Thread_Create_With_CpuSet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CThread` | Объект рабочего потока выполнения. † |
| `func` | `THREAD_FUNC_TYPE` | Функция входа потока, вызываемая с param. † |
| `param` | `LPVOID` | Непрозрачный аргумент, передаваемый функции входа нового потока. † |
| `cpuSet` | `@const_CCpuSet` | Набор процессоров, ограничивающий размещение нового потока. † |

**Тип результата LMX:** `WRes`.

```c
WRes Thread_Create_With_CpuSet ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , const CCpuSet * cpuSet )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Thread_Create_With_CpuSet`](../archive.lm2#L6059):**

```lm2
archive\lzma_sdk\Thread_Create_With_CpuSet(input_p input_func input_param input_cpuSet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L147)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b9ee5d4d4e242871"></a>
## `Thread_Create_With_Group`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CThread` | Объект рабочего потока выполнения. † |
| `func` | `THREAD_FUNC_TYPE` | Функция входа потока, вызываемая с param. † |
| `param` | `LPVOID` | Непрозрачный аргумент, передаваемый функции входа нового потока. † |
| `group` | `uint` | Группа процессоров операционной системы для нового потока. † |
| `affinityMask` | `CAffinityMask` | Битовая маска процессоров, на которых может выполняться новый поток. † |

**Тип результата LMX:** `WRes`.

```c
WRes Thread_Create_With_Group ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , unsigned group , CAffinityMask affinityMask )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Thread_Create_With_Group`](../archive.lm2#L6077):**

```lm2
archive\lzma_sdk\Thread_Create_With_Group(input_p input_func input_param input_group input_affinityMask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L143)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_2264742d1be4ffc3"></a>
## `Thread_Wait_Close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CThread` | Объект рабочего потока выполнения. † |

**Тип результата LMX:** `WRes`.

```c
WRes Thread_Wait_Close ( CThread * p )
```

**Нативный результат:** `WRes`.

**Форма вызова [`Thread_Wait_Close`](../archive.lm2#L7413):**

```lm2
archive\lzma_sdk\Thread_Wait_Close(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L140)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_384306a894335c5d"></a>
## `XzBlock_Parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzBlock` | Выходное описание блока XZ со сжатым и несжатым размерами, флагами и идентификаторами или свойствами фильтров. † |
| `header` | `@const_Byte` | Закодированные байты заголовка блока XZ с флагами, размерами и свойствами фильтров. † |

**Тип результата LMX:** `SRes`.

```c
SRes XzBlock_Parse ( CXzBlock * p , const Byte * header )
```

**Нативный результат:** `SRes`.

**Форма вызова [`XzBlock_Parse`](../archive.lm2#L6105):**

```lm2
archive\lzma_sdk\XzBlock_Parse(input_p input_header)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L58) · [Xz.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L51)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b5a103ed4d363a4a"></a>
## `XzBlock_ReadHeader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzBlock` | Выходное описание блока XZ со сжатым и несжатым размерами, флагами и идентификаторами или свойствами фильтров. † |
| `inStream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `isIndex` | `@BoolInt` | Получает признак начала индекса XZ вместо блока данных. † |
| `headerSizeRes` | `@UInt32` | Получает размер заголовка блока в байтах. † |

**Тип результата LMX:** `SRes`.

```c
SRes XzBlock_ReadHeader ( CXzBlock * p , ISeqInStreamPtr inStream , BoolInt * isIndex , UInt32 * headerSizeRes )
```

**Нативный результат:** `SRes`.

**Форма вызова [`XzBlock_ReadHeader`](../archive.lm2#L6093):**

```lm2
archive\lzma_sdk\XzBlock_ReadHeader(input_p input_inStream input_isIndex input_headerSizeRes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L59) · [Xz.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L51)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_87cb8e97d322f752"></a>
## `XzCheck_Final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzCheck` | Состояние проверки целостности XZ с выбранным идентификатором и накопителем CRC32, CRC64 либо SHA-256. † |
| `digest` | `@Byte` | Выходные байты проверки целостности размером согласно выбранной CRC32, CRC64 либо SHA-256. † |

**Тип результата LMX:** `int`.

```c
int XzCheck_Final ( CXzCheck * p , Byte * digest )
```

**Нативный результат:** `int`.

**Форма вызова [`XzCheck_Final`](../archive.lm2#L6130):**

```lm2
archive\lzma_sdk\XzCheck_Final(input_p input_digest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L97) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_722b45497f850207"></a>
## `XzCheck_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzCheck` | Состояние проверки целостности XZ с выбранным идентификатором и накопителем CRC32, CRC64 либо SHA-256. † |
| `mode` | `uint` | Идентификатор проверки XZ: отсутствует, CRC32, CRC64 либо SHA-256. † |

```c
void XzCheck_Init ( CXzCheck * p , unsigned mode )
```

**Нативный результат:** `void`.

**Форма вызова [`XzCheck_Init`](../archive.lm2#L6141):**

```lm2
archive\lzma_sdk\XzCheck_Init(input_p input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L95) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_49f8f083c267fd22"></a>
## `XzCheck_Update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzCheck` | Состояние проверки целостности XZ с выбранным идентификатором и накопителем CRC32, CRC64 либо SHA-256. † |
| `data` | `const_void_ptr` | Входные байты для проверки целостности XZ. † |
| `size` | `size_t` | Число входных байтов, добавляемых в проверку целостности. † |

```c
void XzCheck_Update ( CXzCheck * p , const void * data , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`XzCheck_Update`](../archive.lm2#L6118):**

```lm2
archive\lzma_sdk\XzCheck_Update(input_p input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L96) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_71aa1a68b1dac5df"></a>
## `XzDecMtProps_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzDecMtProps` | Настройки декодера XZ: размеры буферов, необязательное восстановление после ошибок и ограничения памяти или потоков параллельного режима. † |

```c
void XzDecMtProps_Init ( CXzDecMtProps * p )
```

**Нативный результат:** `void`.

**Форма вызова [`XzDecMtProps_Init`](../archive.lm2#L7432):**

```lm2
archive\lzma_sdk\XzDecMtProps_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L457) · [Xz.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L455)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_7670cfae59085ab3"></a>
## `XzDecMt_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | XzDecMt использует CAlignOffsetAlloc для address, выделенных с помощью (alloc). |
| `allocMid` | `ISzAllocPtr` | для больших выделений лучше использовать выровненное распределение |

**Тип результата LMX:** `CXzDecMtHandle`.

```c
CXzDecMtHandle XzDecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )
```

**Нативный результат:** `CXzDecMtHandle`.

**Форма вызова [`XzDecMt_Create`](../archive.lm2#L4099):**

```lm2
archive\lzma_sdk\XzDecMt_Create(input_alloc input_allocMid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L463) · [Xz.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L468)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_299ee1d125f40022"></a>
## `XzDecMt_Decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CXzDecMtHandle` | Состояние распаковки потока XZ. † |
| `props` | `@const_CXzDecMtProps` | Настройки декодера XZ: размеры буферов, необязательное восстановление после ошибок и ограничения памяти или потоков параллельного режима. † |
| `outDataSize` | `@const_UInt64` | NULL означает, что значение не задано |
| `finishMode` | `int` | 0 — частичная распаковка разрешена; 1 — xz stream(s) должны быть завершены |
| `outStream` | `ISeqOutStreamPtr` | Интерфейс выходного потока закодированных или декодированных байтов. † |
| `inStream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `stat` | `@CXzStatInfo` | Выход: результаты и статистика декодирования |
| `isMT` | `@int` | Выходной признак: 0 означает использование однопоточной версии (ST), 1 — многопоточной версии (MT). |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes XzDecMt_Decode ( CXzDecMtHandle p , const CXzDecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , CXzStatInfo * stat , int * isMT , ICompressProgressPtr progress )
```

XzDecMt_Decode() SRes: это комбинированный результат декодирования. Он также равен stat->CombinedRes.

SZ_OK — проверка отсутствия ошибок также выводит значение в (stat->DataAfterEnd), которое может отображать дополнительные возможные ошибки.

SZ_ERROR_MEM — ошибка memory allocation SZ_ERROR_NO_ARCHIVE — это не архив xz SZ_ERROR_ARCHIVE — ошибка заголовков SZ_ERROR_DATA — ошибка данных SZ_ERROR_UNSUPPORTED — неподдерживаемый method или свойства method SZ_ERROR_CRC        - CRC Error SZ_ERROR_INPUT_EOF — требуется больше входных данных SZ_ERROR_WRITE - ошибка ISeqOutStream (SZ_ERROR_READ) - ошибки ISeqInStream (SZ_ERROR_PROGRESS) - ошибки ICompressProgress SZ_ERROR_THREAD - ошибка в многопоточных function MY_SRes_HRESULT_FROM_WRes(WRes_error) - ошибка в многопоточной function

**Нативный результат:** `SRes`.

**Форма вызова [`XzDecMt_Decode`](../archive.lm2#L4664):**

```lm2
archive\lzma_sdk\XzDecMt_Decode(input_p input_props input_outDataSize input_finishMode input_outStream input_inStream input_stat input_isMT input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L504) · [Xz.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L527) · [Xz.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L530) · [Xz.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L536) · [Xz.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L529) · [Xz.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L455) · [Xz.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L535)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a231f06416bea8dc"></a>
## `XzDecMt_Destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CXzDecMtHandle` | Состояние распаковки потока XZ. † |

```c
void XzDecMt_Destroy ( CXzDecMtHandle p )
```

**Нативный результат:** `void`.

**Форма вызова [`XzDecMt_Destroy`](../archive.lm2#L3742):**

```lm2
archive\lzma_sdk\XzDecMt_Destroy(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L469)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e4e67b2a14f85836"></a>
## `XzEnc_Create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |
| `allocBig` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `CXzEncHandle`.

```c
CXzEncHandle XzEnc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

Z7_DECLARE_HANDLE(CXzEncHandle)

**Нативный результат:** `CXzEncHandle`.

**Форма вызова [`XzEnc_Create`](../archive.lm2#L4076):**

```lm2
archive\lzma_sdk\XzEnc_Create(input_alloc input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L47) · [XzEnc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L49)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_838816b18ad119c8"></a>
## `XzEnc_Destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CXzEncHandle` | Состояние кодера потока XZ. † |

```c
void XzEnc_Destroy ( CXzEncHandle p )
```

**Нативный результат:** `void`.

**Форма вызова [`XzEnc_Destroy`](../archive.lm2#L3771):**

```lm2
archive\lzma_sdk\XzEnc_Destroy(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L50)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_180a177dbb38e2f1"></a>
## `XzEnc_Encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CXzEncHandle` | Состояние кодера потока XZ. † |
| `outStream` | `ISeqOutStreamPtr` | Интерфейс выходного потока закодированных или декодированных байтов. † |
| `inStream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes XzEnc_Encode ( CXzEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress )
```

**Нативный результат:** `SRes`.

**Форма вызова [`XzEnc_Encode`](../archive.lm2#L4680):**

```lm2
archive\lzma_sdk\XzEnc_Encode(input_p input_outStream input_inStream input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L53)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5eae06bea828ca52"></a>
## `XzEnc_SetDataSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CXzEncHandle` | Состояние кодера потока XZ. † |
| `expectedDataSiize` | `UInt64` | Ожидаемый размер несжатого входа в байтах как подсказка кодеру для выбора размеров. † |

```c
void XzEnc_SetDataSize ( CXzEncHandle p , UInt64 expectedDataSiize )
```

**Нативный результат:** `void`.

**Форма вызова [`XzEnc_SetDataSize`](../archive.lm2#L4691):**

```lm2
archive\lzma_sdk\XzEnc_SetDataSize(input_p input_expectedDataSiize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L52)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d0a72de0f62d9f8f"></a>
## `XzEnc_SetProps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `CXzEncHandle` | Состояние кодера потока XZ. † |
| `props` | `@const_CXzProps` | Настройки кодирования XZ, объединяющие свойства LZMA2 и фильтра, тип контрольной суммы, размеры блоков и потоки. † |

**Тип результата LMX:** `SRes`.

```c
SRes XzEnc_SetProps ( CXzEncHandle p , const CXzProps * props )
```

**Нативный результат:** `SRes`.

**Форма вызова [`XzEnc_SetProps`](../archive.lm2#L4703):**

```lm2
archive\lzma_sdk\XzEnc_SetProps(input_p input_props)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L51) · [XzEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L41)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_96735bd0cda0115f"></a>
## `XzFilterProps_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzFilterProps` | Настройки фильтра с идентификатором метода, расстоянием дельта-фильтра и необязательным начальным адресом инструкции. † |

```c
void XzFilterProps_Init ( CXzFilterProps * p )
```

**Нативный результат:** `void`.

**Форма вызова [`XzFilterProps_Init`](../archive.lm2#L7441):**

```lm2
archive\lzma_sdk\XzFilterProps_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L26) · [XzEnc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L24)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_35830e5254859224"></a>
## `XzFlags_GetCheckSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `CXzStreamFlags` | Флаги потока XZ, младшие биты идентификатора проверки которых определяют размер контрольного значения. † |

**Тип результата LMX:** `uint`.

```c
unsigned XzFlags_GetCheckSize ( CXzStreamFlags f )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`XzFlags_GetCheckSize`](../archive.lm2#L3831):**

```lm2
archive\lzma_sdk\XzFlags_GetCheckSize(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L104)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a35956fddf606937"></a>
## `XzProps_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzProps` | Настройки кодирования XZ, объединяющие свойства LZMA2 и фильтра, тип контрольной суммы, размеры блоков и потоки. † |

```c
void XzProps_Init ( CXzProps * p )
```

**Нативный результат:** `void`.

**Форма вызова [`XzProps_Init`](../archive.lm2#L7450):**

```lm2
archive\lzma_sdk\XzProps_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L43) · [XzEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L41)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_50f69c9e8bc1bf20"></a>
## `XzStatInfo_Clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzStatInfo` | Отчёт распаковки со счётчиками байтов, потоков и блоков, признаками усечения или лишних данных и ошибками декодирования, ввода-вывода или прогресса. † |

```c
void XzStatInfo_Clear ( CXzStatInfo * p )
```

**Нативный результат:** `void`.

**Форма вызова [`XzStatInfo_Clear`](../archive.lm2#L7459):**

```lm2
archive\lzma_sdk\XzStatInfo_Clear(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L502) · [Xz.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L500)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ac9a919122bc76ea"></a>
## `XzUnpacker_Code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzUnpacker` | Состояние распаковки потока XZ. † |
| `dest` | `@Byte` | Целевое хранилище результата операции. † |
| `destLen` | `@SizeT` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `@SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `srcFinished` | `int` | Показывает, что после переданного входа больше исходных байтов не будет. † |
| `finishMode` | `ECoderFinishMode` | Имеет значение только при достижении предела вывода (*destLen). CODER_FINISH_ANY — использовать наименьшее число входных байтов. CODER_FINISH_END — после декодирования прочитать маркер конца потока EndOfStream. |
| `status` | `@ECoderStatus` | CODER_STATUS_NOT_FINISHED; CODER_STATUS_NEEDS_MORE_INPUT — декодер возвращает это значение в двух случаях: 1) для завершения текущего потока xz нужны дополнительные входные данные; 2) поток xz успешно завершён, но декодер поддерживает несколько последовательно соединённых потоков и ожидает данные следующего. XzUnpacker_IsStreamWasFinished() позволяет проверить успешное завершение последнего потока xz. |

**Тип результата LMX:** `SRes`.

```c
SRes XzUnpacker_Code ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , int srcFinished , ECoderFinishMode finishMode , ECoderStatus * status )
```

finishMode: имеет смысл только в том случае, если декодирование достигает предела вывода (*destLen). CODER_FINISH_ANY - используйте наименьшее количество входных byte CODER_FINISH_END - читайте маркер EndOfStream после декодирования

**Результат:** SZ_OK
статус:
CODER_STATUS_NOT_FINISHED,
CODER_STATUS_NEEDS_MORE_INPUT - декодер может вернуть его в двух случаях:
1) для завершения текущего stream xz требуется больше входных данных. 2) stream xz успешно завершен. Но декодер поддерживает несколько объединенных stream xz. Поэтому он ожидает больше входных данных для новых stream xz.
Вызовите XzUnpacker_IsStreamWasFinished(), чтобы убедиться, что последний stream xz успешно завершен.

SZ_ERROR_MEM — Ошибка memory allocation. SZ_ERROR_DATA — Ошибка данных. SZ_ERROR_UNSUPPORTED — Неподдерживаемый method или свойства method. SZ_ERROR_CRC  - CRC Error SZ_ERROR_INPUT_EOF — Требуется больше byte во input buffer (src).

SZ_ERROR_NO_ARCHIVE — ошибка с заголовком stream xz по одной из следующих причин:
- ошибка подписи stream xz
- Ошибка CRC32 заголовка stream xz.
— Размер заполнения stream не кратен четырем byte.
Эту ошибку можно получить, если stream xz был завершен и stream содержит другие данные. В этом случае вы можете вызвать function XzUnpacker_GetExtraSize(), чтобы получить реальный размер stream xz.

**Форма вызова [`XzUnpacker_Code`](../archive.lm2#L6250):**

```lm2
archive\lzma_sdk\XzUnpacker_Code(input_p input_dest input_destLen input_src input_srcLen input_srcFinished input_finishMode input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L333) · [Xz.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L365) · [Xz.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L334) · [Xz.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L341)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9ed6eba5267164cc"></a>
## `XzUnpacker_CodeFull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzUnpacker` | Состояние распаковки потока XZ. † |
| `dest` | `@Byte` | Целевое хранилище результата операции. † |
| `destLen` | `@SizeT` | Длина или размер данных, на которые ссылается `dest`. † |
| `src` | `@const_Byte` | Исходные данные операции. † |
| `srcLen` | `@SizeT` | Длина или размер данных, на которые ссылается `src`. † |
| `finishMode` | `ECoderFinishMode` | Можно ли остановить декодирование на выходном пределе либо требуется также достичь маркера конца потока. † |
| `status` | `@ECoderStatus` | Выходной статус распаковки, различающий завершение по маркеру, незавершённый поток и потребность в дополнительном входе. † |

**Тип результата LMX:** `SRes`.

```c
SRes XzUnpacker_CodeFull ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ECoderFinishMode finishMode , ECoderStatus * status )
```

**Нативный результат:** `SRes`.

**Форма вызова [`XzUnpacker_CodeFull`](../archive.lm2#L6209):**

```lm2
archive\lzma_sdk\XzUnpacker_CodeFull(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L369)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_adaa4ce9b72ea487"></a>
## `XzUnpacker_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzUnpacker` | Состояние распаковки потока XZ. † |
| `alloc` | `ISzAllocPtr` | лучше выровнено для распределения строк cache |

```c
void XzUnpacker_Construct ( CXzUnpacker * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`XzUnpacker_Construct`](../archive.lm2#L6187):**

```lm2
archive\lzma_sdk\XzUnpacker_Construct(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L281) · [Xz.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L282)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_98d916c80bdb3d6b"></a>
## `XzUnpacker_Free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzUnpacker` | Состояние распаковки потока XZ. † |

```c
void XzUnpacker_Free ( CXzUnpacker * p )
```

**Нативный результат:** `void`.

**Форма вызова [`XzUnpacker_Free`](../archive.lm2#L7477):**

```lm2
archive\lzma_sdk\XzUnpacker_Free(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L285)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_cb841abc19aaeba2"></a>
## `XzUnpacker_GetExtraSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CXzUnpacker` | Состояние распаковки потока XZ. † |

**Тип результата LMX:** `UInt64`.

```c
UInt64 XzUnpacker_GetExtraSize ( const CXzUnpacker * p )
```

XzUnpacker_GetExtraSize() возвращает количество неподтвержденных byte, если он находится в состоянии (XZ_STATE_STREAM_HEADER) или в состоянии (XZ_STATE_STREAM_PADDING). Эти byte могут быть какими-то данными после архива xz или началом нового stream xz.

Вызовите XzUnpacker_GetExtraSize() после function XzUnpacker_Code(), чтобы определить реальный размер stream xz в двух случаях, если XzUnpacker_Code() возвращает:
res == SZ_OK && status == CODER_STATUS_NEEDS_MORE_INPUT res == SZ_ERROR_NO_ARCHIVE

**Нативный результат:** `UInt64`.

**Форма вызова [`XzUnpacker_GetExtraSize`](../archive.lm2#L7578):**

```lm2
archive\lzma_sdk\XzUnpacker_GetExtraSize(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L380) · [Xz.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L392)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6571961d03f23f20"></a>
## `XzUnpacker_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzUnpacker` | Состояние распаковки потока XZ. † |

```c
void XzUnpacker_Init ( CXzUnpacker * p )
```

**Нативный результат:** `void`.

**Форма вызова [`XzUnpacker_Init`](../archive.lm2#L7482):**

```lm2
archive\lzma_sdk\XzUnpacker_Init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L283)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_8d2bb4d4b69f56ca"></a>
## `XzUnpacker_IsBlockFinished`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CXzUnpacker` | Состояние распаковки потока XZ. † |

**Тип результата LMX:** `BoolInt`.

```c
BoolInt XzUnpacker_IsBlockFinished ( const CXzUnpacker * p )
```

**Нативный результат:** `BoolInt`.

**Форма вызова [`XzUnpacker_IsBlockFinished`](../archive.lm2#L7559):**

```lm2
archive\lzma_sdk\XzUnpacker_IsBlockFinished(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L408)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_623bf777b5095345"></a>
## `XzUnpacker_IsStreamWasFinished`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CXzUnpacker` | Состояние распаковки потока XZ. † |

**Тип результата LMX:** `BoolInt`.

```c
BoolInt XzUnpacker_IsStreamWasFinished ( const CXzUnpacker * p )
```

Если вы декодируете полный stream(и) xz, то вы можете вызвать XzUnpacker_IsStreamWasFinished() после успешного XzUnpacker_CodeFull() или после последнего вызова XzUnpacker_Code().

**Нативный результат:** `BoolInt`.

**Форма вызова [`XzUnpacker_IsStreamWasFinished`](../archive.lm2#L7566):**

```lm2
archive\lzma_sdk\XzUnpacker_IsStreamWasFinished(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L373) · [Xz.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L378)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_d97732b5346d8643"></a>
## `XzUnpacker_PrepareToRandomBlockDecoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzUnpacker` | Состояние распаковки потока XZ. † |

```c
void XzUnpacker_PrepareToRandomBlockDecoding ( CXzUnpacker * p )
```

для случайного декодирования блоков: XzUnpacker_Init(); установите CXzUnpacker::streamFlags XzUnpacker_PrepareToRandomBlockDecoding() loop { XzUnpacker_Code() XzUnpacker_IsBlockFinished() }

**Нативный результат:** `void`.

**Форма вызова [`XzUnpacker_PrepareToRandomBlockDecoding`](../archive.lm2#L7489):**

```lm2
archive\lzma_sdk\XzUnpacker_PrepareToRandomBlockDecoding(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L395) · [Xz.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L407)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_36030e45b47d0a6a"></a>
## `XzUnpacker_SetOutBuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzUnpacker` | Состояние распаковки потока XZ. † |
| `outBuf` | `@Byte` | Пользовательский буфер полных распакованных данных, также используемый как словарь LZMA2 при прямом выводе. † |
| `outBufSize` | `size_t` | Длина или размер данных, на которые ссылается `outBuf`. † |

```c
void XzUnpacker_SetOutBuf ( CXzUnpacker * p , Byte * outBuf , size_t outBufSize )
```

**Нативный результат:** `void`.

**Форма вызова [`XzUnpacker_SetOutBuf`](../archive.lm2#L6263):**

```lm2
archive\lzma_sdk\XzUnpacker_SetOutBuf(input_p input_outBuf input_outBufSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L284)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fcdd9923d1554325"></a>
## `Xz_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzStream` | Индекс потока XZ с флагами, сжатыми и несжатыми размерами блоков и начальным смещением в архиве. † |

```c
void Xz_Construct ( CXzStream * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Xz_Construct`](../archive.lm2#L7468):**

```lm2
archive\lzma_sdk\Xz_Construct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L125) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_31b9667a45821fde"></a>
## `Xz_Encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `outStream` | `ISeqOutStreamPtr` | Интерфейс выходного потока закодированных или декодированных байтов. † |
| `inStream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `props` | `@const_CXzProps` | Настройки кодирования XZ, объединяющие свойства LZMA2 и фильтра, тип контрольной суммы, размеры блоков и потоки. † |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes Xz_Encode ( ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , const CXzProps * props , ICompressProgressPtr progress )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Xz_Encode`](../archive.lm2#L4805):**

```lm2
archive\lzma_sdk\Xz_Encode(input_outStream input_inStream input_props input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L55) · [XzEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L41)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c69014159b831da0"></a>
## `Xz_EncodeEmpty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `outStream` | `ISeqOutStreamPtr` | Интерфейс выходного потока закодированных или декодированных байтов. † |

**Тип результата LMX:** `SRes`.

```c
SRes Xz_EncodeEmpty ( ISeqOutStreamPtr outStream )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Xz_EncodeEmpty`](../archive.lm2#L4031):**

```lm2
archive\lzma_sdk\Xz_EncodeEmpty(input_outStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L58)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_63e63a3775cbcf5b"></a>
## `Xz_Free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzStream` | Индекс потока XZ с флагами, сжатыми и несжатыми размерами блоков и начальным смещением в архиве. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void Xz_Free ( CXzStream * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`Xz_Free`](../archive.lm2#L6176):**

```lm2
archive\lzma_sdk\Xz_Free(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L126) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b39f2d9f97fe21f0"></a>
## `Xz_GetPackSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CXzStream` | Индекс потока XZ с флагами, сжатыми и несжатыми размерами блоков и начальным смещением в архиве. † |

**Тип результата LMX:** `UInt64`.

```c
UInt64 Xz_GetPackSize ( const CXzStream * p )
```

**Нативный результат:** `UInt64`.

**Форма вызова [`Xz_GetPackSize`](../archive.lm2#L7544):**

```lm2
archive\lzma_sdk\Xz_GetPackSize(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L131) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_9c9a3171f7884100"></a>
## `Xz_GetUnpackSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CXzStream` | Индекс потока XZ с флагами, сжатыми и несжатыми размерами блоков и начальным смещением в архиве. † |

**Тип результата LMX:** `UInt64`.

```c
UInt64 Xz_GetUnpackSize ( const CXzStream * p )
```

**Нативный результат:** `UInt64`.

**Форма вызова [`Xz_GetUnpackSize`](../archive.lm2#L7549):**

```lm2
archive\lzma_sdk\Xz_GetUnpackSize(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L130) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_204286e8e6b2c457"></a>
## `Xz_ParseHeader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzStreamFlags` | Получает проверенные флаги потока XZ, включая идентификатор проверки целостности. † |
| `buf` | `@const_Byte` | Входные байты заголовка потока XZ с сигнатурой, флагами и CRC заголовка. † |

**Тип результата LMX:** `SRes`.

```c
SRes Xz_ParseHeader ( CXzStreamFlags * p , const Byte * buf )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Xz_ParseHeader`](../archive.lm2#L6165):**

```lm2
archive\lzma_sdk\Xz_ParseHeader(input_p input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L106)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_208413b13a59d0cf"></a>
## `Xz_ReadHeader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzStreamFlags` | Получает проверенные флаги потока XZ, включая идентификатор проверки целостности. † |
| `inStream` | `ISeqInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |

**Тип результата LMX:** `SRes`.

```c
SRes Xz_ReadHeader ( CXzStreamFlags * p , ISeqInStreamPtr inStream )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Xz_ReadHeader`](../archive.lm2#L6153):**

```lm2
archive\lzma_sdk\Xz_ReadHeader(input_p input_inStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ee478932fdf30738"></a>
## `Xz_ReadVarInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_Byte` | Входные байты беззнакового целого XZ переменной длины. † |
| `maxSize` | `size_t` | Максимальное число доступных входных байтов при разборе целого переменной длины. † |
| `value` | `@UInt64` | Получает декодированное беззнаковое целое. † |

**Тип результата LMX:** `EXTERN_C_BEGIN_unsigned`.

```c
EXTERN_C_BEGIN unsigned Xz_ReadVarInt ( const Byte * p , size_t maxSize , UInt64 * value )
```

Xz.h - Интерфейс Xz Игорь Павлов : Общественное достояние

**Нативный результат:** `EXTERN_C_BEGIN unsigned`.

**Форма вызова [`Xz_ReadVarInt`](../archive.lm2#L6485):**

```lm2
archive\lzma_sdk\Xz_ReadVarInt(input_p input_maxSize input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L1) · [Xz.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L24)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_fc3533fc3bb7331a"></a>
## `Xz_StateCoder_Bc_SetFromMethod_Func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@IStateCoder` | Интерфейс кодера с состоянием, настраиваемый выбранным фильтром преобразования ветвлений. † |
| `id` | `UInt64` | Идентификатор метода фильтра XZ, выбирающий преобразование ветвлений машинного кода. † |
| `func` | `Xz_Func_BcFilterStateBase_Filter` | Реализация фильтра ветвлений, устанавливаемая в интерфейс кодера с состоянием. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes Xz_StateCoder_Bc_SetFromMethod_Func ( IStateCoder * p , UInt64 id , Xz_Func_BcFilterStateBase_Filter func , ISzAllocPtr alloc )
```

**Нативный результат:** `SRes`.

**Форма вызова [`Xz_StateCoder_Bc_SetFromMethod_Func`](../archive.lm2#L6310):**

```lm2
archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(input_p input_id input_func input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L198)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_e35c24a860241f74"></a>
## `Xz_WriteVarInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@Byte` | Выходной буфер кодировки целого XZ переменной длины. † |
| `v` | `UInt64` | Беззнаковое целое для кодирования в формате XZ переменной длины. † |

**Тип результата LMX:** `uint`.

```c
unsigned Xz_WriteVarInt ( Byte * buf , UInt64 v )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`Xz_WriteVarInt`](../archive.lm2#L5121):**

```lm2
archive\lzma_sdk\Xz_WriteVarInt(input_buf input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L25)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5abc4ae0f7388288"></a>
## `Xzs_Construct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzs` | Набор индексов потоков XZ с числом потоков, выделенной вместимостью и метаданными блоков каждого потока. † |

```c
void Xzs_Construct ( CXzs * p )
```

**Нативный результат:** `void`.

**Форма вызова [`Xzs_Construct`](../archive.lm2#L7498):**

```lm2
archive\lzma_sdk\Xzs_Construct(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L141) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1f42c4c91a787cc2"></a>
## `Xzs_Free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzs` | Набор индексов потоков XZ с числом потоков, выделенной вместимостью и метаданными блоков каждого потока. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

```c
void Xzs_Free ( CXzs * p , ISzAllocPtr alloc )
```

**Нативный результат:** `void`.

**Форма вызова [`Xzs_Free`](../archive.lm2#L6294):**

```lm2
archive\lzma_sdk\Xzs_Free(input_p input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L142) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b4022215fd42b336"></a>
## `Xzs_GetNumBlocks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CXzs` | Набор индексов потоков XZ с числом потоков, выделенной вместимостью и метаданными блоков каждого потока. † |

**Тип результата LMX:** `UInt64`.

```c
UInt64 Xzs_GetNumBlocks ( const CXzs * p )
```

**Нативный результат:** `UInt64`.

**Форма вызова [`Xzs_GetNumBlocks`](../archive.lm2#L7588):**

```lm2
archive\lzma_sdk\Xzs_GetNumBlocks(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L149) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a4f6d97e7e1ed5b9"></a>
## `Xzs_GetUnpackSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_CXzs` | Набор индексов потоков XZ с числом потоков, выделенной вместимостью и метаданными блоков каждого потока. † |

**Тип результата LMX:** `UInt64`.

```c
UInt64 Xzs_GetUnpackSize ( const CXzs * p )
```

**Нативный результат:** `UInt64`.

**Форма вызова [`Xzs_GetUnpackSize`](../archive.lm2#L7593):**

```lm2
archive\lzma_sdk\Xzs_GetUnpackSize(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L150) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3d5563a82d6a5a9c"></a>
## `Xzs_ReadBackward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@CXzs` | Набор индексов потоков XZ с числом потоков, выделенной вместимостью и метаданными блоков каждого потока. † |
| `inStream` | `ILookInStreamPtr` | Интерфейс входного потока сжатых или несжатых байтов. † |
| `startOffset` | `@Int64` | Позиция в байтах, определяющая начало или границу, найденную при обратном просмотре сцепленных потоков XZ. † |
| `progress` | `ICompressProgressPtr` | Интерфейс сообщения о ходе операции сжатия. † |
| `alloc` | `ISzAllocPtr` | Интерфейс выделения и освобождения памяти библиотеки сжатия. † |

**Тип результата LMX:** `SRes`.

```c
SRes Xzs_ReadBackward ( CXzs * p , ILookInStreamPtr inStream , Int64 * startOffset , ICompressProgressPtr progress , ISzAllocPtr alloc )
```

Xzs_ReadBackward() необходимо вызывать для пустого object CXzs. Xzs_ReadBackward() может возвращать непустой object с (p->num != 0) даже в случае ошибки.

**Нативный результат:** `SRes`.

**Форма вызова [`Xzs_ReadBackward`](../archive.lm2#L6283):**

```lm2
archive\lzma_sdk\Xzs_ReadBackward(input_p input_inStream input_startOffset input_progress input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L143) · [Xz.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L147) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_f1defc5b6872b893"></a>
## `z7_AlignedAlloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Запрашиваемый размер выделения памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
void * z7_AlignedAlloc ( size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`z7_AlignedAlloc`](../archive.lm2#L7613):**

```lm2
archive\lzma_sdk\z7_AlignedAlloc(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L25)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_bbdda0adf6b5f3a9"></a>
## `z7_AlignedFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Блок памяти, освобождаемый соответствующим распределителем SDK. † |

```c
void z7_AlignedFree ( void * p )
```

**Нативный результат:** `void`.

**Форма вызова [`z7_AlignedFree`](../archive.lm2#L6833):**

```lm2
archive\lzma_sdk\z7_AlignedFree(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L26)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ff151bc923abdc1f"></a>
## `z7_BranchConvSt_X86_Dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |
| `state` | `@UInt32` | Сохраняемое состояние конвертера x86, передаваемое между последовательными блоками. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConvSt_X86_Dec ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConvSt_X86_Dec`](../archive.lm2#L5101):**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Dec(input_data input_size input_pc input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L27)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_b3f194cd65c394fe"></a>
## `z7_BranchConvSt_X86_Enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |
| `state` | `@UInt32` | Сохраняемое состояние конвертера x86, передаваемое между последовательными блоками. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConvSt_X86_Enc ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConvSt_X86_Enc`](../archive.lm2#L5109):**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Enc(input_data input_size input_pc input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L28)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_0c9ce546919d813e"></a>
## `z7_BranchConv_ARM64_Dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_ARM64_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_ARM64_Dec`](../archive.lm2#L4994):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Dec(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a2cf273a70493174"></a>
## `z7_BranchConv_ARM64_Enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_ARM64_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_ARM64_Enc`](../archive.lm2#L5001):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Enc(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_35bfc5d3cd7c5b31"></a>
## `z7_BranchConv_ARMT_Dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_ARMT_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_ARMT_Dec`](../archive.lm2#L5008):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Dec(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_1e5db40db9c4326a"></a>
## `z7_BranchConv_ARMT_Enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_ARMT_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_ARMT_Enc`](../archive.lm2#L5015):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Enc(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_eef83e40d737c30b"></a>
## `z7_BranchConv_ARM_Dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_ARM_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_ARM_Dec`](../archive.lm2#L5022):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Dec(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_6af1ada2d827e494"></a>
## `z7_BranchConv_ARM_Enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_ARM_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_ARM_Enc`](../archive.lm2#L5029):**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Enc(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_83b03597fad83491"></a>
## `z7_BranchConv_IA64_Dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_IA64_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_IA64_Dec`](../archive.lm2#L5036):**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Dec(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c5f45196498a6485"></a>
## `z7_BranchConv_IA64_Enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_IA64_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_IA64_Enc`](../archive.lm2#L5043):**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Enc(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_18ed28288f3866e2"></a>
## `z7_BranchConv_PPC_Dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_PPC_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_PPC_Dec`](../archive.lm2#L5050):**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Dec(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_28c433a141d7c620"></a>
## `z7_BranchConv_PPC_Enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_PPC_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_PPC_Enc`](../archive.lm2#L5057):**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Enc(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_dc33850622dff097"></a>
## `z7_BranchConv_RISCV_Dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_RISCV_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_RISCV_Dec`](../archive.lm2#L5064):**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Dec(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_10658db91cc58661"></a>
## `z7_BranchConv_RISCV_Enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_RISCV_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_RISCV_Enc`](../archive.lm2#L5071):**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Enc(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_faec3c867d44ea03"></a>
## `z7_BranchConv_SPARC_Dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_SPARC_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_SPARC_Dec`](../archive.lm2#L5078):**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Dec(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_eaa9173fe6d60cde"></a>
## `z7_BranchConv_SPARC_Enc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@Byte` | Байты машинного кода, преобразуемые на месте между относительными адресами переходов и удобным для сжатия представлением. † |
| `size` | `SizeT` | Число доступных конвертеру байтов машинного кода. † |
| `pc` | `UInt32` | Адрес инструкции, соответствующий началу переданного блока данных. † |

**Тип результата LMX:** `@Byte`.

```c
Byte * z7_BranchConv_SPARC_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Нативный результат:** `Byte *`.

**Форма вызова [`z7_BranchConv_SPARC_Enc`](../archive.lm2#L5085):**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Enc(input_data input_size input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_a7286ebdd682fea0"></a>
## `z7_GetFunc_CrcUpdate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `algo` | `uint` | Селектор реализации обновления CRC: ноль выбирает обычную, другие поддерживаемые значения — собранные программные или аппаратные варианты. † |

**Тип результата LMX:** `Z7_CRC_UPDATE_FUNC`.

```c
Z7_CRC_UPDATE_FUNC z7_GetFunc_CrcUpdate ( unsigned algo )
```

**Нативный результат:** `Z7_CRC_UPDATE_FUNC`.

**Форма вызова [`z7_GetFunc_CrcUpdate`](../archive.lm2#L7636):**

```lm2
archive\lzma_sdk\z7_GetFunc_CrcUpdate(input_algo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [7zCrc.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=ru#line-377)

Источник: [7zCrc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_c062609fa27ee2a7"></a>
## `z7_LargePage_Set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `UInt32` | Флаги Z7_LARGE_PAGES_FLAG для выделения крупных страниц, рекомендаций ядру и явных размера страницы или порога. † |
| `pageSize` | `size_t` | Запрашиваемый размер крупной страницы в байтах при явном выборе флагами. † |
| `threshold` | `size_t` | Порог размера выделения памяти в байтах для применения политики крупных страниц. † |

```c
void z7_LargePage_Set ( UInt32 flags , size_t pageSize , size_t threshold )
```

**Нативный результат:** `void`.

**Форма вызова [`z7_LargePage_Set`](../archive.lm2#L4926):**

```lm2
archive\lzma_sdk\z7_LargePage_Set(input_flags input_pageSize input_threshold)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L51)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_af4a9199a63fb5ff"></a>
## `z7_SwapBytes2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@UInt16` | Массив 16- или 32-битных слов, порядок байтов которых меняется на месте. † |
| `numItems` | `size_t` | Число слов для перестановки байтов, а не длина в байтах. † |

**Тип результата LMX:** `EXTERN_C_BEGIN_void`.

```c
EXTERN_C_BEGIN void z7_SwapBytes2 ( UInt16 * data , size_t numItems )
```

SwapBytes.h — фильтр преобразования байтового обмена 2023-04-02 : Игорь Павлов: Public Domain

**Нативный результат:** `EXTERN_C_BEGIN void`.

**Форма вызова [`z7_SwapBytes2`](../archive.lm2#L6323):**

```lm2
archive\lzma_sdk\z7_SwapBytes2(input_data input_numItems)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [SwapBytes.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L1) · [SwapBytes.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L11)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5458b0869ad0b376"></a>
## `z7_SwapBytes4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@UInt32` | Массив 16- или 32-битных слов, порядок байтов которых меняется на месте. † |
| `numItems` | `size_t` | Число слов для перестановки байтов, а не длина в байтах. † |

```c
void z7_SwapBytes4 ( UInt32 * data , size_t numItems )
```

**Нативный результат:** `void`.

**Форма вызова [`z7_SwapBytes4`](../archive.lm2#L6430):**

```lm2
archive\lzma_sdk\z7_SwapBytes4(input_data input_numItems)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [SwapBytes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L12)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_5a9b04cfcbe9285d"></a>
## `z7_SwapBytesPrepare`

### Аргументы

Без аргументов.

```c
void z7_SwapBytesPrepare ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`z7_SwapBytesPrepare`](../archive.lm2#L6791):**

```lm2
archive\lzma_sdk\z7_SwapBytesPrepare()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [SwapBytes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_19e9ddf857a22d2f"></a>
## `z7_sysctlbyname_Get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Имя системного свойства, запрашиваемого через sysctlbyname. † |
| `buf` | `@` | Выходной буфер значения запрошенного системного свойства. † |
| `bufSize` | `@size_t` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `int`.

```c
int z7_sysctlbyname_Get ( const char * name , void * buf , size_t * bufSize )
```

MY_HWCAP_CHECK_FUNC (SHA3)

**Нативный результат:** `int`.

**Форма вызова [`z7_sysctlbyname_Get`](../archive.lm2#L4968):**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get(input_name input_buf input_bufSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [CpuArch.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-956)

Источник: [CpuArch.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L942) · [CpuArch.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L713)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_3108367a2ce8d9cc"></a>
## `z7_sysctlbyname_Get_UInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Имя системного свойства, запрашиваемого через sysctlbyname. † |
| `val` | `@UInt32` | Получает запрошенное системное свойство как беззнаковое 32-битное целое. † |

**Тип результата LMX:** `int`.

```c
int z7_sysctlbyname_Get_UInt32 ( const char * name , UInt32 * val )
```

**Нативный результат:** `int`.

**Форма вызова [`z7_sysctlbyname_Get_UInt32`](../archive.lm2#L4953):**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(input_name input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [CpuArch.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-961)

Источник: [CpuArch.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L714)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_63c63ab0931369dd"></a>
## `z7_x86_cpuid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `UInt32_array_4` | Выходные слова регистров CPUID в порядке EAX, EBX, ECX, EDX. † |
| `function` | `UInt32` | Номер запрашиваемой функции CPUID, помещаемый в EAX. † |

**Тип результата LMX:** `EXTERN_C_BEGIN_void_Z7_FASTCALL`.

```c
EXTERN_C_BEGIN void Z7_FASTCALL z7_x86_cpuid ( UInt32 a [ 4 ] , UInt32 function )
```

**Нативный результат:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Форма вызова [`z7_x86_cpuid`](../archive.lm2#L4886):**

```lm2
archive\lzma_sdk\z7_x86_cpuid(input_a input_function)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [CpuArch.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-84) · [CpuArch.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-147) · [CpuArch.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-195)

Источник: [CpuArch.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L671)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)


<a id="method-capi_ca4d8666c20ba872"></a>
## `z7_x86_cpuid_GetMaxFunc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `UInt32_Z7_FASTCALL`.

```c
UInt32 Z7_FASTCALL z7_x86_cpuid_GetMaxFunc ( void )
```

**Нативный результат:** `UInt32 Z7_FASTCALL`.

**Форма вызова [`z7_x86_cpuid_GetMaxFunc`](../archive.lm2#L6767):**

```lm2
archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [CpuArch.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-152) · [CpuArch.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-161)

Источник: [CpuArch.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L672)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)
