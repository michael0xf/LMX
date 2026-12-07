# archives:lzma_sdk — справка по методам

Закреплённая версия исходников: `26.06`. Лицензия: Общественное достояние с явным разрешением на неограниченное использование SDK.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_2ad73c6d2b3f9ad9"></a>
## `AesCbc_Decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ivAes` | `UInt32 *` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `numBlocks` | `size_t` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL AesCbc_Decode ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesCbc_Decode(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_942b95dff400e6b2"></a>
## `AesCbc_Decode_HW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ivAes` | `UInt32 *` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `numBlocks` | `size_t` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL AesCbc_Decode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a269f099b0dce42"></a>
## `AesCbc_Decode_HW_256`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ivAes` | `UInt32 *` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `numBlocks` | `size_t` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL AesCbc_Decode_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesCbc_Decode_HW_256(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c112a4d19b29c3e"></a>
## `AesCbc_Encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ivAes` | `UInt32 *` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `numBlocks` | `size_t` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL AesCbc_Encode ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesCbc_Encode(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_27a1ccc3c5d43a84"></a>
## `AesCbc_Encode_HW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ivAes` | `UInt32 *` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `numBlocks` | `size_t` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL AesCbc_Encode_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesCbc_Encode_HW(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2676b74105034e19"></a>
## `AesCbc_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ivAes` | `UInt32 *` | Параметр исходного C-объявления. |
| `iv` | `const Byte *` | Параметр исходного C-объявления. |

```c
void AesCbc_Init ( UInt32 * ivAes , const Byte * iv )
```

ivAes - 16-байтовый pointer на iv+keyMode+roundKeys последовательность: UInt32[AES_NUM_IVMRK_WORDS]

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesCbc_Init(ivAes := input_ivAes; iv := input_iv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L27) · [Aes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L28)


<a id="method-capi_20946b57b8db9665"></a>
## `AesCtr_Code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ivAes` | `UInt32 *` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `numBlocks` | `size_t` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL AesCtr_Code ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesCtr_Code(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05da4b3a9aca36f0"></a>
## `AesCtr_Code_HW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ivAes` | `UInt32 *` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `numBlocks` | `size_t` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL AesCtr_Code_HW ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesCtr_Code_HW(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a0c674a8a37988a6"></a>
## `AesCtr_Code_HW_256`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ivAes` | `UInt32 *` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `numBlocks` | `size_t` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL AesCtr_Code_HW_256 ( UInt32 * ivAes , Byte * data , size_t numBlocks )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesCtr_Code_HW_256(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc7b57454c26dcce"></a>
## `AesGenTables`

### Аргументы

Без аргументов.

```c
EXTERN_C_BEGIN void AesGenTables ( void )
```

Вызовите AesGenTables один раз перед другими function AES.

**Native result:** `EXTERN_C_BEGIN void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AesGenTables()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [Aes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L13) · [Aes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L14)


<a id="method-capi_7892b6e326a9b602"></a>
## `Aes_SetKey_Dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aes` | `UInt32 *` | Параметр исходного C-объявления. |
| `key` | `const Byte *` | Параметр исходного C-объявления. |
| `keySize` | `unsigned` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL Aes_SetKey_Dec ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Aes_SetKey_Dec(aes := input_aes; key := input_key; keySize := input_keySize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d846925604349a1c"></a>
## `Aes_SetKey_Enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aes` | `UInt32 *` | Параметр исходного C-объявления. |
| `key` | `const Byte *` | Параметр исходного C-объявления. |
| `keySize` | `unsigned` | Параметр исходного C-объявления. |

```c
void Z7_FASTCALL Aes_SetKey_Enc ( UInt32 * aes , const Byte * key , unsigned keySize )
```

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Aes_SetKey_Enc(aes := input_aes; key := input_key; keySize := input_keySize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Aes.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a840e354f802908e"></a>
## `AlignOffsetAlloc_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CAlignOffsetAlloc *` | Параметр исходного C-объявления. |

```c
void AlignOffsetAlloc_CreateVTable ( CAlignOffsetAlloc * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90914f9d3a13ff56"></a>
## `AutoResetEvent_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CAutoResetEvent *` | Параметр исходного C-объявления. |
| `signaled` | `int` | Параметр исходного C-объявления. |

```c
WRes AutoResetEvent_Create ( CAutoResetEvent * p , int signaled )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AutoResetEvent_Create(p := input_p; signaled := input_signaled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L173)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_45ec1972e46fec82"></a>
## `AutoResetEvent_CreateNotSignaled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CAutoResetEvent *` | Параметр исходного C-объявления. |

```c
WRes AutoResetEvent_CreateNotSignaled ( CAutoResetEvent * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L174)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28d847c3263ec752"></a>
## `AutoResetEvent_OptCreate_And_Reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CAutoResetEvent *` | Параметр исходного C-объявления. |

```c
WRes AutoResetEvent_OptCreate_And_Reset ( CAutoResetEvent * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L256)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7fbb0305abbd0f6"></a>
## `Bcj2Dec_Decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CBcj2Dec *` | Параметр исходного C-объявления. |

```c
SRes Bcj2Dec_Decode ( CBcj2Dec * p )
```

**Результат:** SZ_OK
SZ_ERROR_DATA : if данные в стартовых byte 5 stream BCJ2_STREAM_RC неверны.

**Форма вызова:**

```lm2
archive\lzma_sdk\Bcj2Dec_Decode(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bcj2.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L117) · [Bcj2.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L122)


<a id="method-capi_3e211903061412d0"></a>
## `Bcj2Dec_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CBcj2Dec *` | Параметр исходного C-объявления. |

```c
void Bcj2Dec_Init ( CBcj2Dec * p )
```

Примечание. Bcj2Dec_Init() устанавливает (CBcj2Dec::ip = 0), если требуется свойство (ip != 0), вызывающая сторона должна установить CBcj2Dec::ip после Bcj2Dec_Init().

UInt32 bcj2_stats[256 + 2][2];

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Bcj2Dec_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bcj2.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.c#L14) · [Bcj2.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L110) · [Bcj2.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L114)


<a id="method-capi_8059e7128a56d11b"></a>
## `Bcj2Enc_Encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CBcj2Enc *` | Параметр исходного C-объявления. |

```c
void Bcj2Enc_Encode ( CBcj2Enc * p )
```

при выходе: p->State < BCJ2_NUM_STREAMS : нам нужно больше буферного пространства для output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : нам нужно больше данных во входном stream src (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : после полностью закодированного stream.

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Bcj2Enc_Encode(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bcj2.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L294) · [Bcj2.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L302)


<a id="method-capi_df1b693f0808e2ca"></a>
## `Bcj2Enc_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CBcj2Enc *` | Параметр исходного C-объявления. |

```c
void Bcj2Enc_Init ( CBcj2Enc * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Bcj2Enc_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bcj2.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L291)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eae20e335b424a73"></a>
## `BigAlloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * BigAlloc ( size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\BigAlloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81c2d4af3b85613f"></a>
## `BigFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `address` | `void *` | Параметр исходного C-объявления. |

```c
void BigFree ( void * address )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\BigFree(address := input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f66efaa964e1378f"></a>
## `Bt3Zip_MatchFinder_GetMatches`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |
| `distances` | `UInt32 *` | Параметр исходного C-объявления. |

```c
UInt32 * Bt3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )
```

**Native result:** `UInt32 *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_GetMatches(p := input_p; distances := input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f5de13fc57269c4c"></a>
## `Bt3Zip_MatchFinder_Skip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |
| `num` | `UInt32` | Параметр исходного C-объявления. |

```c
void Bt3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Bt3Zip_MatchFinder_Skip(p := input_p; num := input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c38f24d9a2682f0"></a>
## `Buf_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CBuf *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
int Buf_Create ( CBuf * p , size_t size , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Buf_Create(p := input_p; size := input_size; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zBuf.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b70b6dc7a2d51c0"></a>
## `Buf_Free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CBuf *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void Buf_Free ( CBuf * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Buf_Free(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zBuf.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63c5cf29c35b6006"></a>
## `Buf_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CBuf *` | Параметр исходного C-объявления. |

```c
void Buf_Init ( CBuf * p )
```

7zBuf.c — Байтовый buffer 2017-04-03 : Игорь Павлов: Общественное достояние

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Buf_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zBuf.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.c#L1) · [7zBuf.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L17)


<a id="method-capi_c582f59ae58c28ad"></a>
## `CPU_IsSupported_AES`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_AES ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_AES()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L679)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52cfaa9f009e8a94"></a>
## `CPU_IsSupported_AVX`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_AVX ( void )
```

#define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.c:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L638) · [CpuArch.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L680)


<a id="method-capi_a47506ef3bc93ebb"></a>
## `CPU_IsSupported_AVX2`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_AVX2 ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L681)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7824457f35ea9ff"></a>
## `CPU_IsSupported_AVX512F_AVX512VL`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_AVX512F_AVX512VL ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L682)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f04d01dd518d977e"></a>
## `CPU_IsSupported_CMOV`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_CMOV ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_CMOV()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L684)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_95ae6796c331c2a8"></a>
## `CPU_IsSupported_CRC32`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_CRC32 ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRC32()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_565a367ae57cb878"></a>
## `CPU_IsSupported_CRYPTO`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_CRYPTO ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_CRYPTO()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L699)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8150c777608f132"></a>
## `CPU_IsSupported_NEON`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_NEON ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_NEON()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L696)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c7518aadd760ace"></a>
## `CPU_IsSupported_PageGB`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_PageGB ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_PageGB()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L691)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c05ee90bf75eca6f"></a>
## `CPU_IsSupported_SHA`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_SHA ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a61c69e3932e676"></a>
## `CPU_IsSupported_SHA1`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_SHA1 ( void )
```

BoolInt CPU_IsSupported_SHA3(void) {возврат z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA1()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L840) · [CpuArch.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704)


<a id="method-capi_604b8db1da78dfef"></a>
## `CPU_IsSupported_SHA2`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_SHA2 ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d09769f6217928f5"></a>
## `CPU_IsSupported_SHA512`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_SHA512 ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SHA512()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9da3ab7cee06be3a"></a>
## `CPU_IsSupported_SSE`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_SSE ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L685)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4af4cf51e493b35e"></a>
## `CPU_IsSupported_SSE2`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_SSE2 ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L686)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ffccfa8f4b710e81"></a>
## `CPU_IsSupported_SSE41`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_SSE41 ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSE41()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L688)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb2ed2a38975b3de"></a>
## `CPU_IsSupported_SSSE3`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_SSSE3 ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_SSSE3()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L687)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8010c6263cdb9338"></a>
## `CPU_IsSupported_VAES_AVX2`

### Аргументы

Без аргументов.

```c
BoolInt CPU_IsSupported_VAES_AVX2 ( void )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L683)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bdf8aa0eb25c6746"></a>
## `Crc64GenerateTable`

### Аргументы

Без аргументов.

```c
EXTERN_C_BEGIN void Z7_FASTCALL Crc64GenerateTable ( void )
```

внешний UInt64 g_Crc64Table[];

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Crc64GenerateTable()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [XzCrc64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L13) · [XzCrc64.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15)


<a id="method-capi_d653177390a6a770"></a>
## `Crc64Update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `crc` | `UInt64` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
UInt64 Z7_FASTCALL Crc64Update ( UInt64 crc , const void * data , size_t size )
```

#define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

**Native result:** `UInt64 Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Crc64Update(crc := input_crc; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzCrc64.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L19) · [XzCrc64.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21)


<a id="method-capi_bbee104113a18a45"></a>
## `CrcCalc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
UInt32 Z7_FASTCALL CrcCalc ( const void * data , size_t size )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CrcCalc(data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zCrc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_191acfa161c0b61d"></a>
## `CrcGenerateTable`

### Аргументы

Без аргументов.

```c
void Z7_FASTCALL CrcGenerateTable ( void )
```

Вызовите CrcGenerateTable один раз перед другими function CRC.

**Native result:** `void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CrcGenerateTable()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [7zCrc.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L13) · [7zCrc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14)


<a id="method-capi_ab260654a8551074"></a>
## `CrcUpdate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `crc` | `UInt32` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
UInt32 Z7_FASTCALL CrcUpdate ( UInt32 crc , const void * data , size_t size )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CrcUpdate(crc := input_crc; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zCrc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f75c164ad7ec90b1"></a>
## `CriticalSection_Delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cs` | `CCriticalSection *` | Параметр исходного C-объявления. |

```c
void CriticalSection_Delete ( CCriticalSection * cs )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CriticalSection_Delete(cs := input_cs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L247)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c069425a15a5aea"></a>
## `CriticalSection_Enter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cs` | `CCriticalSection *` | Параметр исходного C-объявления. |

```c
void CriticalSection_Enter ( CCriticalSection * cs )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CriticalSection_Enter(cs := input_cs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L248)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e29c4cc0e1cc50d"></a>
## `CriticalSection_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CCriticalSection *` | Параметр исходного C-объявления. |

```c
WRes CriticalSection_Init ( CCriticalSection * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CriticalSection_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L187)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_154423e34bfa02f4"></a>
## `CriticalSection_Leave`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cs` | `CCriticalSection *` | Параметр исходного C-объявления. |

```c
void CriticalSection_Leave ( CCriticalSection * cs )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\CriticalSection_Leave(cs := input_cs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_144eadfc0744a1b0"></a>
## `Delta_Decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `Byte *` | Параметр исходного C-объявления. |
| `delta` | `unsigned` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |

```c
void Delta_Decode ( Byte * state , unsigned delta , Byte * data , SizeT size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Delta_Decode(state := input_state; delta := input_delta; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Delta.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc446e375607c66a"></a>
## `Delta_Encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `Byte *` | Параметр исходного C-объявления. |
| `delta` | `unsigned` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |

```c
void Delta_Encode ( Byte * state , unsigned delta , Byte * data , SizeT size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Delta_Encode(state := input_state; delta := input_delta; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Delta.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5ff9fe9acfe68f4"></a>
## `Delta_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `Byte *` | Параметр исходного C-объявления. |

```c
EXTERN_C_BEGIN void Delta_Init ( Byte * state )
```

Delta.h — Дельта-конвертер 2023-03-03 : Игорь Павлов: Общественное достояние

Delta.c -- Дельта-конвертер 2021-02-09 : Игорь Павлов : Public Domain

**Native result:** `EXTERN_C_BEGIN void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Delta_Init(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Delta.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.c#L1) · [Delta.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L1) · [Delta.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L13)


<a id="method-capi_c48af674e304c716"></a>
## `DynBuf_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CDynBuf *` | Параметр исходного C-объявления. |

```c
void DynBuf_Construct ( CDynBuf * p )
```

7zBuf2.c -- Байтовый buffer 2017-04-03 : Игорь Павлов : Общественное достояние

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\DynBuf_Construct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zBuf2.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf2.c#L1) · [7zBuf.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L28)


<a id="method-capi_80f32b08facb9c83"></a>
## `DynBuf_Free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CDynBuf *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void DynBuf_Free ( CDynBuf * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\DynBuf_Free(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zBuf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14104f65dd6358ab"></a>
## `DynBuf_SeekToBeg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CDynBuf *` | Параметр исходного C-объявления. |

```c
void DynBuf_SeekToBeg ( CDynBuf * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\DynBuf_SeekToBeg(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zBuf.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98a720ba8fdfaefb"></a>
## `DynBuf_Write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CDynBuf *` | Параметр исходного C-объявления. |
| `buf` | `const Byte *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
int DynBuf_Write ( CDynBuf * p , const Byte * buf , size_t size , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\DynBuf_Write(p := input_p; buf := input_buf; size := input_size; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zBuf.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zBuf.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_019441e4d53cf820"></a>
## `Event_Close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CEvent *` | Параметр исходного C-объявления. |

```c
WRes Event_Close ( CEvent * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Event_Close(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L218)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6c750fdea97b767"></a>
## `Event_Reset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CEvent *` | Параметр исходного C-объявления. |

```c
WRes Event_Reset ( CEvent * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Event_Reset(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L170)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_42860ba0a64c2595"></a>
## `Event_Set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CEvent *` | Параметр исходного C-объявления. |

```c
WRes Event_Set ( CEvent * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Event_Set(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ccd7fff138dfe5b"></a>
## `Event_Wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CEvent *` | Параметр исходного C-объявления. |

```c
WRes Event_Wait ( CEvent * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Event_Wait(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L217)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ae921a255d716a5"></a>
## `FileInStream_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CFileInStream *` | Параметр исходного C-объявления. |

```c
void FileInStream_CreateVTable ( CFileInStream * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\FileInStream_CreateVTable(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5c38d8c75813511"></a>
## `FileOutStream_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CFileOutStream *` | Параметр исходного C-объявления. |

```c
void FileOutStream_CreateVTable ( CFileOutStream * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\FileOutStream_CreateVTable(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba03e4c3ec966d20"></a>
## `FileSeqInStream_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CFileSeqInStream *` | Параметр исходного C-объявления. |

```c
void FileSeqInStream_CreateVTable ( CFileSeqInStream * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\FileSeqInStream_CreateVTable(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfcf00c1bb1e0d60"></a>
## `File_Close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |

```c
WRes File_Close ( CSzFile * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\File_Close(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cef4c69fcb86a3ed"></a>
## `File_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |

```c
void File_Construct ( CSzFile * p )
```

function ReadFile и WriteFile в Windows имеют BUG: если вы читаете или записываете 64 МБ или более (вероятно, min_failure_size = 64 МБ - 32 КБ + 1) из/в сетевой файл, он возвращает ERROR_NO_SYSTEM_RESOURCES (недостаточно системных ресурсов для завершения запрошенной службы). Вероятно в какой-то версии Windows проблемы с другими размерами: для 32 MB (, возможно, и для 16 MB). , а сообщение может быть "Network connection was lost".

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\File_Construct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.c#L26) · [7zFile.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L37)


<a id="method-capi_1c281f14de85fefe"></a>
## `File_GetLength`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |
| `length` | `UInt64 *` | Параметр исходного C-объявления. |

```c
WRes File_GetLength ( CSzFile * p , UInt64 * length )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\File_GetLength(p := input_p; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88b7ec68c55a7bc7"></a>
## `File_Read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t *` | Параметр исходного C-объявления. |

```c
WRes File_Read ( CSzFile * p , void * data , size_t * size )
```

читает max(*size, оставшийся размер файла) byte

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\File_Read(p := input_p; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L48) · [7zFile.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L49)


<a id="method-capi_8adcec46ac4d9fed"></a>
## `File_Seek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |
| `pos` | `Int64 *` | Параметр исходного C-объявления. |
| `origin` | `ESzSeek` | Параметр исходного C-объявления. |

```c
WRes File_Seek ( CSzFile * p , Int64 * pos , ESzSeek origin )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\File_Seek(p := input_p; pos := input_pos; origin := input_origin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ac31661116890ca"></a>
## `File_Write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t *` | Параметр исходного C-объявления. |

```c
WRes File_Write ( CSzFile * p , const void * data , size_t * size )
```

записывает *размер в byte

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\File_Write(p := input_p; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L51) · [7zFile.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L52)


<a id="method-capi_76e59a883c275a6a"></a>
## `GetMatchesSpec1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lenLimit` | `UInt32` | Параметр исходного C-объявления. |
| `curMatch` | `UInt32` | Параметр исходного C-объявления. |
| `pos` | `UInt32` | Параметр исходного C-объявления. |
| `buffer` | `const Byte *` | Параметр исходного C-объявления. |
| `son` | `CLzRef *` | Параметр исходного C-объявления. |
| `_cyclicBufferPos` | `size_t` | Параметр исходного C-объявления. |
| `_cyclicBufferSize` | `UInt32` | Параметр исходного C-объявления. |
| `_cutValue` | `UInt32` | Параметр исходного C-объявления. |
| `distances` | `UInt32 *` | Параметр исходного C-объявления. |
| `maxLen` | `UInt32` | Параметр исходного C-объявления. |

```c
UInt32 * GetMatchesSpec1 ( UInt32 lenLimit , UInt32 curMatch , UInt32 pos , const Byte * buffer , CLzRef * son , size_t _cyclicBufferPos , UInt32 _cyclicBufferSize , UInt32 _cutValue , UInt32 * distances , UInt32 maxLen )
```

**Native result:** `UInt32 *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\GetMatchesSpec1(lenLimit := input_lenLimit; curMatch := input_curMatch; pos := input_pos; buffer := input_buffer; son := input_son; _cyclicBufferPos := input__cyclicBufferPos; _cyclicBufferSize := input__cyclicBufferSize; _cutValue := input__cutValue; distances := input_distances; maxLen := input_maxLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_231a075e47eb45ea"></a>
## `HandlePtr_Close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `HANDLE *` | Параметр исходного C-объявления. |

```c
Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes HandlePtr_Close ( HANDLE * h )
```

#pragma message(" ==== _GNU_SOURCE set") нам нужен _GNU_SOURCE для cpu_set_t, если мы компилируем для MUSL

**Native result:** `Z7_DIAGNOSTIC_IGNORE_BEGIN_RESERVED_MACRO_IDENTIFIER Z7_DIAGNOSTIC_IGNORE_END_RESERVED_MACRO_IDENTIFIER EXTERN_C_BEGIN WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\HandlePtr_Close(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L21) · [Threads.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L41)


<a id="method-capi_0e9f6d0a4fac6cf0"></a>
## `Handle_WaitObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `HANDLE` | Параметр исходного C-объявления. |

```c
WRes Handle_WaitObject ( HANDLE h )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Handle_WaitObject(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d5cb52426b75b50"></a>
## `Hc3Zip_MatchFinder_GetMatches`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |
| `distances` | `UInt32 *` | Параметр исходного C-объявления. |

```c
UInt32 * Hc3Zip_MatchFinder_GetMatches ( CMatchFinder * p , UInt32 * distances )
```

**Native result:** `UInt32 *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_GetMatches(p := input_p; distances := input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3dc5590b434607c3"></a>
## `Hc3Zip_MatchFinder_Skip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |
| `num` | `UInt32` | Параметр исходного C-объявления. |

```c
void Hc3Zip_MatchFinder_Skip ( CMatchFinder * p , UInt32 num )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Hc3Zip_MatchFinder_Skip(p := input_p; num := input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c92c38cdfc7401b4"></a>
## `HeapSort`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `UInt32 *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
EXTERN_C_BEGIN void Z7_FASTCALL HeapSort ( UInt32 * p , size_t size )
```

Sort.h — function сортировки: Игорь Павлов: Public Domain

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\HeapSort(p := input_p; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sort.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L1) · [Sort.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L11)


<a id="method-capi_9230b9fb3288f6ac"></a>
## `InFile_Open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
WRes InFile_Open ( CSzFile * p , const char * name )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\InFile_Open(p := input_p; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9e19c1fd3036a0a"></a>
## `InFile_OpenW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |
| `name` | `const WCHAR *` | Параметр исходного C-объявления. |

```c
WRes InFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\InFile_OpenW(p := input_p; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b50c3dff15bacb2e"></a>
## `InterlockedDecrement`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addend` | `LONG volatile *` | Параметр исходного C-объявления. |

```c
LONG InterlockedDecrement ( LONG volatile * addend )
```

**Native result:** `LONG`.

**Форма вызова:**

```lm2
archive\lzma_sdk\InterlockedDecrement(addend := input_addend)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8619afe34679b9b0"></a>
## `InterlockedIncrement`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addend` | `LONG volatile *` | Параметр исходного C-объявления. |

```c
LONG InterlockedIncrement ( LONG volatile * addend )
```

**Native result:** `LONG`.

**Форма вызова:**

```lm2
archive\lzma_sdk\InterlockedIncrement(addend := input_addend)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L251)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c8db74485af222b"></a>
## `LoadSecurityDlls`

### Аргументы

Без аргументов.

```c
void LoadSecurityDlls ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LoadSecurityDlls()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [DllSecur.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_601d0a1570807f6a"></a>
## `LookInStream_LookRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t *` | Параметр исходного C-объявления. |

```c
SRes LookInStream_LookRead ( ILookInStreamPtr stream , void * buf , size_t * size )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LookInStream_LookRead(stream := input_stream; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zTypes.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L402)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d8f69b62c82dc20"></a>
## `LookInStream_Read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
SRes LookInStream_Read ( ILookInStreamPtr stream , void * buf , size_t size )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LookInStream_Read(stream := input_stream; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zTypes.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L407)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56f634c61f74c9bb"></a>
## `LookInStream_Read2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `errorType` | `SRes` | Параметр исходного C-объявления. |

```c
SRes LookInStream_Read2 ( ILookInStreamPtr stream , void * buf , size_t size , SRes errorType )
```

читает через ILookInStream::Read

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LookInStream_Read2(stream := input_stream; buf := input_buf; size := input_size; errorType := input_errorType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zTypes.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L405) · [7zTypes.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L406)


<a id="method-capi_abcac241f253cb48"></a>
## `LookInStream_SeekTo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `ILookInStreamPtr` | Параметр исходного C-объявления. |
| `offset` | `UInt64` | Параметр исходного C-объявления. |

```c
SRes LookInStream_SeekTo ( ILookInStreamPtr stream , UInt64 offset )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LookInStream_SeekTo(stream := input_stream; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zTypes.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L403)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e185c0c5cb4c4dcc"></a>
## `LookToRead2_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLookToRead2 *` | Параметр исходного C-объявления. |
| `lookahead` | `int` | Параметр исходного C-объявления. |

```c
void LookToRead2_CreateVTable ( CLookToRead2 * p , int lookahead )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LookToRead2_CreateVTable(p := input_p; lookahead := input_lookahead)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zTypes.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L423)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83e70464d4cc3ad9"></a>
## `LzFindPrepare`

### Аргументы

Без аргументов.

```c
void LzFindPrepare ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzFindPrepare()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [LzFind.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2564707aa1fc50d4"></a>
## `Lzma2DecMtProps_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2DecMtProps *` | Параметр исходного C-объявления. |

```c
void Lzma2DecMtProps_Init ( CLzma2DecMtProps * p )
```

инициализация в однопоточном режиме

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2DecMtProps_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L24) · [Lzma2DecMt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L25)


<a id="method-capi_74f1966981851baf"></a>
## `Lzma2DecMt_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `allocMid` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
CLzma2DecMtHandle Lzma2DecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )
```

Z7_DECLARE_HANDLE(CLzma2DecMtHandle)

**Native result:** `CLzma2DecMtHandle`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Create(alloc := input_alloc; allocMid := input_allocMid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L43) · [Lzma2DecMt.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L45)


<a id="method-capi_69d76e2ac2570be0"></a>
## `Lzma2DecMt_Decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2DecMtHandle` | Параметр исходного C-объявления. |
| `prop` | `Byte` | Параметр исходного C-объявления. |
| `props` | `const CLzma2DecMtProps *` | Параметр исходного C-объявления. |
| `outStream` | `ISeqOutStreamPtr` | Параметр исходного C-объявления. |
| `outDataSize` | `const UInt64 *` | Параметр исходного C-объявления. |
| `finishMode` | `int` | Параметр исходного C-объявления. |
| `inStream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |
| `inProcessed` | `UInt64 *` | Параметр исходного C-объявления. |
| `isMT` | `int *` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |

```c
SRes Lzma2DecMt_Decode ( CLzma2DecMtHandle p , Byte prop , const CLzma2DecMtProps * props , ISeqOutStreamPtr outStream , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream , UInt64 * inProcessed , int * isMT , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Decode(p := input_p; prop := input_prop; props := input_props; outStream := input_outStream; outDataSize := input_outDataSize; finishMode := input_finishMode; inStream := input_inStream; inProcessed := input_inProcessed; isMT := input_isMT; progress := input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6cceee999a5a539"></a>
## `Lzma2DecMt_Destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2DecMtHandle` | Параметр исходного C-объявления. |

```c
void Lzma2DecMt_Destroy ( CLzma2DecMtHandle p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Destroy(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7421b40f79c0dbc"></a>
## `Lzma2DecMt_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pp` | `CLzma2DecMtHandle` | Параметр исходного C-объявления. |
| `prop` | `Byte` | Параметр исходного C-объявления. |
| `props` | `const CLzma2DecMtProps *` | Параметр исходного C-объявления. |
| `outDataSize` | `const UInt64 *` | Параметр исходного C-объявления. |
| `finishMode` | `int` | Параметр исходного C-объявления. |
| `inStream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |

```c
SRes Lzma2DecMt_Init ( CLzma2DecMtHandle pp , Byte prop , const CLzma2DecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqInStreamPtr inStream )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Init(pp := input_pp; prop := input_prop; props := input_props; outDataSize := input_outDataSize; finishMode := input_finishMode; inStream := input_inStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f776b3e127290b3f"></a>
## `Lzma2DecMt_Read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pp` | `CLzma2DecMtHandle` | Параметр исходного C-объявления. |
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `outSize` | `size_t *` | Параметр исходного C-объявления. |
| `inStreamProcessed` | `UInt64 *` | Параметр исходного C-объявления. |

```c
SRes Lzma2DecMt_Read ( CLzma2DecMtHandle pp , Byte * data , size_t * outSize , UInt64 * inStreamProcessed )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2DecMt_Read(pp := input_pp; data := input_data; outSize := input_outSize; inStreamProcessed := input_inStreamProcessed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2DecMt.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4215bfaa6c8fa089"></a>
## `Lzma2Dec_Allocate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2Dec *` | Параметр исходного C-объявления. |
| `prop` | `Byte` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes Lzma2Dec_Allocate ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Dec_Allocate(p := input_p; prop := input_prop; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Dec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e732bab9cfc1b56"></a>
## `Lzma2Dec_AllocateProbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2Dec *` | Параметр исходного C-объявления. |
| `prop` | `Byte` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes Lzma2Dec_AllocateProbs ( CLzma2Dec * p , Byte prop , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Dec_AllocateProbs(p := input_p; prop := input_prop; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Dec.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad8be639ead7ed24"></a>
## `Lzma2Dec_DecodeToBuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2Dec *` | Параметр исходного C-объявления. |
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `SizeT *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `finishMode` | `ELzmaFinishMode` | Параметр исходного C-объявления. |
| `status` | `ELzmaStatus *` | Параметр исходного C-объявления. |

```c
SRes Lzma2Dec_DecodeToBuf ( CLzma2Dec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToBuf(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Dec.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33284b84197f5bcf"></a>
## `Lzma2Dec_DecodeToDic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2Dec *` | Параметр исходного C-объявления. |
| `dicLimit` | `SizeT` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `finishMode` | `ELzmaFinishMode` | Параметр исходного C-объявления. |
| `status` | `ELzmaStatus *` | Параметр исходного C-объявления. |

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

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Dec_DecodeToDic(p := input_p; dicLimit := input_dicLimit; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Dec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L34) · [Lzma2Dec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L49)


<a id="method-capi_4454b1bca4fa2361"></a>
## `Lzma2Dec_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2Dec *` | Параметр исходного C-объявления. |

```c
void Lzma2Dec_Init ( CLzma2Dec * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Dec_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Dec.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af80a79fc8a3bcc2"></a>
## `Lzma2Dec_Parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2Dec *` | Параметр исходного C-объявления. |
| `outSize` | `SizeT` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `checkFinishBlock` | `int` | Параметр исходного C-объявления. |

```c
ELzma2ParseStatus Lzma2Dec_Parse ( CLzma2Dec * p , SizeT outSize , const Byte * src , SizeT * srcLen , int checkFinishBlock )
```

**Native result:** `ELzma2ParseStatus`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Dec_Parse(p := input_p; outSize := input_outSize; src := input_src; srcLen := input_srcLen; checkFinishBlock := input_checkFinishBlock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Dec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8abfc8ac2ef4898"></a>
## `Lzma2Decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `SizeT *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `prop` | `Byte` | Параметр исходного C-объявления. |
| `finishMode` | `ELzmaFinishMode` | Параметр исходного C-объявления. |
| `status` | `ELzmaStatus *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes Lzma2Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , Byte prop , ELzmaFinishMode finishMode , ELzmaStatus * status , ISzAllocPtr alloc )
```

finishMode: имеет смысл только в том случае, если декодирование достигает предела вывода (*destLen). LZMA_FINISH_ANY - используйте наименьшее количество входных byte LZMA_FINISH_END - читайте маркер EndOfStream после декодирования

**Результат:** SZ_OK
статус:
LZMA_STATUS_FINISHED_WITH_MARK
LZMA_STATUS_NOT_FINISHED
SZ_ERROR_DATA - Ошибка данных SZ_ERROR_MEM — Ошибка memory allocation SZ_ERROR_UNSUPPORTED — Неподдерживаемые свойства SZ_ERROR_INPUT_EOF — Требуется больше byte во input buffer (src).

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Decode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; prop := input_prop; finishMode := input_finishMode; status := input_status; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Dec.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L99) · [Lzma2Dec.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L116)


<a id="method-capi_e2b0589698563d9d"></a>
## `Lzma2EncProps_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2EncProps *` | Параметр исходного C-объявления. |

```c
void Lzma2EncProps_Init ( CLzma2EncProps * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2EncProps_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51f8e6813c822bd5"></a>
## `Lzma2EncProps_Normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2EncProps *` | Параметр исходного C-объявления. |

```c
void Lzma2EncProps_Normalize ( CLzma2EncProps * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2EncProps_Normalize(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_756b24afadc650b9"></a>
## `Lzma2Enc_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `allocBig` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
CLzma2EncHandle Lzma2Enc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

Z7_DECLARE_HANDLE(CLzma2EncHandle)

**Native result:** `CLzma2EncHandle`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Enc_Create(alloc := input_alloc; allocBig := input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L42) · [Lzma2Enc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L44)


<a id="method-capi_c0d11dec3f9aa958"></a>
## `Lzma2Enc_Destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Параметр исходного C-объявления. |

```c
void Lzma2Enc_Destroy ( CLzma2EncHandle p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Enc_Destroy(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bbff482c048867b0"></a>
## `Lzma2Enc_Encode2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Параметр исходного C-объявления. |
| `outStream` | `ISeqOutStreamPtr` | Параметр исходного C-объявления. |
| `outBuf` | `Byte *` | Параметр исходного C-объявления. |
| `outBufSize` | `size_t *` | Параметр исходного C-объявления. |
| `inStream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |
| `inData` | `const Byte *` | Параметр исходного C-объявления. |
| `inDataSize` | `size_t` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |

```c
SRes Lzma2Enc_Encode2 ( CLzma2EncHandle p , ISeqOutStreamPtr outStream , Byte * outBuf , size_t * outBufSize , ISeqInStreamPtr inStream , const Byte * inData , size_t inDataSize , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Enc_Encode2(p := input_p; outStream := input_outStream; outBuf := input_outBuf; outBufSize := input_outBufSize; inStream := input_inStream; inData := input_inData; inDataSize := input_inDataSize; progress := input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_151d319bdff3ecf1"></a>
## `Lzma2Enc_SetDataSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Параметр исходного C-объявления. |
| `expectedDataSiize` | `UInt64` | Параметр исходного C-объявления. |

```c
void Lzma2Enc_SetDataSize ( CLzma2EncHandle p , UInt64 expectedDataSiize )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Enc_SetDataSize(p := input_p; expectedDataSiize := input_expectedDataSiize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca29934f029a232d"></a>
## `Lzma2Enc_SetProps`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Параметр исходного C-объявления. |
| `props` | `const CLzma2EncProps *` | Параметр исходного C-объявления. |

```c
SRes Lzma2Enc_SetProps ( CLzma2EncHandle p , const CLzma2EncProps * props )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Enc_SetProps(p := input_p; props := input_props)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebd4f68894271d78"></a>
## `Lzma2Enc_WriteProperties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzma2EncHandle` | Параметр исходного C-объявления. |

```c
Byte Lzma2Enc_WriteProperties ( CLzma2EncHandle p )
```

**Native result:** `Byte`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma2Enc_WriteProperties(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma2Enc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Enc.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1342c6a681d7eaa"></a>
## `Lzma86_Decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `SizeT *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |

```c
SRes Lzma86_Decode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen )
```

Lzma86_Decode: In: dest — выходные данные destLen — размер выходных данных src — входные данные srcLen — размер входных данных Out: destLen — размер обработанных выходных данных srcLen — размер обработанных входных данных Код возврата: SZ_OK - OK SZ_ERROR_DATA - Ошибка данных SZ_ERROR_MEM — memory allocation ошибка SZ_ERROR_UNSUPPORTED - неподдерживаемый файл SZ_ERROR_INPUT_EOF - ему нужно больше byte во input buffer

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma86_Decode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma86.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L89) · [Lzma86.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L107)


<a id="method-capi_85de16af4b40dca2"></a>
## `Lzma86_Encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `size_t *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `size_t` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `dictSize` | `UInt32` | Параметр исходного C-объявления. |
| `filterMode` | `int` | Параметр исходного C-объявления. |

```c
SRes Lzma86_Encode ( Byte * dest , size_t * destLen , const Byte * src , size_t srcLen , int level , UInt32 dictSize , int filterMode )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma86_Encode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; level := input_level; dictSize := input_dictSize; filterMode := input_filterMode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma86.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41feba63899392cc"></a>
## `Lzma86_GetUnpackSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT` | Параметр исходного C-объявления. |
| `unpackSize` | `UInt64 *` | Параметр исходного C-объявления. |

```c
SRes Lzma86_GetUnpackSize ( const Byte * src , SizeT srcLen , UInt64 * unpackSize )
```

Lzma86_GetUnpackSize: In: src - входные данные srcLen - размер входных данных Out: unpackSize - размер несжатого stream Код возврата: SZ_OK - OK SZ_ERROR_INPUT_EOF - Ошибка в заголовках

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Lzma86_GetUnpackSize(src := input_src; srcLen := input_srcLen; unpackSize := input_unpackSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Lzma86.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L75) · [Lzma86.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L87)


<a id="method-capi_dbb5fe3d0f1a2708"></a>
## `LzmaCompress`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `unsigned char *` | Параметр исходного C-объявления. |
| `destLen` | `size_t *` | Параметр исходного C-объявления. |
| `src` | `const unsigned char *` | Параметр исходного C-объявления. |
| `srcLen` | `size_t` | Параметр исходного C-объявления. |
| `outProps` | `unsigned char *` | Параметр исходного C-объявления. |
| `outPropsSize` | `size_t *` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `dictSize` | `unsigned` | Параметр исходного C-объявления. |
| `lc` | `int` | Параметр исходного C-объявления. |
| `lp` | `int` | Параметр исходного C-объявления. |
| `pb` | `int` | Параметр исходного C-объявления. |
| `fb` | `int` | Параметр исходного C-объявления. |
| `numThreads` | `int` | Параметр исходного C-объявления. |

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

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaCompress(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; outProps := input_outProps; outPropsSize := input_outPropsSize; level := input_level; dictSize := input_dictSize; lc := input_lc; lp := input_lp; pb := input_pb; fb := input_fb; numThreads := input_numThreads)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaLib.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L28) · [LzmaLib.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L103)


<a id="method-capi_38050a1c80788e0f"></a>
## `LzmaDec_Allocate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaDec *` | Параметр исходного C-объявления. |
| `props` | `const Byte *` | Параметр исходного C-объявления. |
| `propsSize` | `unsigned` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes LzmaDec_Allocate ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaDec_Allocate(p := input_p; props := input_props; propsSize := input_propsSize; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaDec.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfa5133ef6dbb568"></a>
## `LzmaDec_AllocateProbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaDec *` | Параметр исходного C-объявления. |
| `props` | `const Byte *` | Параметр исходного C-объявления. |
| `propsSize` | `unsigned` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes LzmaDec_AllocateProbs ( CLzmaDec * p , const Byte * props , unsigned propsSize , ISzAllocPtr alloc )
```

Существует два варианта выделения состояния для интерфейса словаря: 1) LzmaDec_Allocate / LzmaDec_Free 2) LzmaDec_AllocateProbs / LzmaDec_FreeProbs . Вы можете использовать вариант 2, если вы устанавливаете buffer словаря вручную. Для буферного интерфейса всегда необходимо использовать вариант 1.

LzmaDec_Allocate* может вернуть:
SZ_OK
SZ_ERROR_MEM         - Ошибка memory allocation SZ_ERROR_UNSUPPORTED — неподдерживаемые свойства

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaDec_AllocateProbs(p := input_p; props := input_props; propsSize := input_propsSize; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaDec.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L128) · [LzmaDec.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L140)


<a id="method-capi_ee6c3eba5faf4fa7"></a>
## `LzmaDec_DecodeToBuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaDec *` | Параметр исходного C-объявления. |
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `SizeT *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `finishMode` | `ELzmaFinishMode` | Параметр исходного C-объявления. |
| `status` | `ELzmaStatus *` | Параметр исходного C-объявления. |

```c
SRes LzmaDec_DecodeToBuf ( CLzmaDec * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ELzmaFinishMode finishMode , ELzmaStatus * status )
```

Это zlib-подобный интерфейс. См. описание LzmaDec_DecodeToDic для получения информации о STEPS и возвращаемых результатах, но вы должны использовать LzmaDec_DecodeToBuf вместо LzmaDec_DecodeToDic, и вам не нужно работать с переменными CLzmaDec вручную.

finishMode:
Имеет значение только при достижении output limit (*destLen) во время декодирования.
LZMA_FINISH_ANY - Декодировать только destLen bytes.
LZMA_FINISH_END - Stream должен завершиться после (*destLen).

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToBuf(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaDec.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L194) · [LzmaDec.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L205)


<a id="method-capi_ab84a067825a1aa5"></a>
## `LzmaDec_DecodeToDic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaDec *` | Параметр исходного C-объявления. |
| `dicLimit` | `SizeT` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `finishMode` | `ELzmaFinishMode` | Параметр исходного C-объявления. |
| `status` | `ELzmaStatus *` | Параметр исходного C-объявления. |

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

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaDec_DecodeToDic(p := input_p; dicLimit := input_dicLimit; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaDec.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L167) · [LzmaDec.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L188)


<a id="method-capi_5a1efea6cb596ca7"></a>
## `LzmaDec_Free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaDec *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void LzmaDec_Free ( CLzmaDec * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaDec_Free(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaDec.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d7cab883232dacf"></a>
## `LzmaDec_FreeProbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaDec *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void LzmaDec_FreeProbs ( CLzmaDec * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaDec_FreeProbs(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaDec.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0a58eb6bf2125ca"></a>
## `LzmaDec_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaDec *` | Параметр исходного C-объявления. |

```c
void LzmaDec_Init ( CLzmaDec * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaDec_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaDec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10053ab7084b6456"></a>
## `LzmaDecode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `SizeT *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `propData` | `const Byte *` | Параметр исходного C-объявления. |
| `propSize` | `unsigned` | Параметр исходного C-объявления. |
| `finishMode` | `ELzmaFinishMode` | Параметр исходного C-объявления. |
| `status` | `ELzmaStatus *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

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

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaDecode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; propData := input_propData; propSize := input_propSize; finishMode := input_finishMode; status := input_status; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaDec.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L211) · [LzmaDec.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L231)


<a id="method-capi_aa6ea01878db3f15"></a>
## `LzmaEncProps_GetDictSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `props2` | `const CLzmaEncProps *` | Параметр исходного C-объявления. |

```c
UInt32 LzmaEncProps_GetDictSize ( const CLzmaEncProps * props2 )
```

**Native result:** `UInt32`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEncProps_GetDictSize(props2 := input_props2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34172ad2da898484"></a>
## `LzmaEncProps_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaEncProps *` | Параметр исходного C-объявления. |

```c
void LzmaEncProps_Init ( CLzmaEncProps * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEncProps_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d33cd1e66e3ff8dd"></a>
## `LzmaEncProps_Normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaEncProps *` | Параметр исходного C-объявления. |

```c
void LzmaEncProps_Normalize ( CLzmaEncProps * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEncProps_Normalize(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94339ddec32d49c6"></a>
## `LzmaEnc_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
CLzmaEncHandle LzmaEnc_Create ( ISzAllocPtr alloc )
```

Z7_DECLARE_HANDLE(CLzmaEncHandle)

**Native result:** `CLzmaEncHandle`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEnc_Create(alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L61) · [LzmaEnc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L63)


<a id="method-capi_932e9d642a4e8b86"></a>
## `LzmaEnc_Destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `allocBig` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void LzmaEnc_Destroy ( CLzmaEncHandle p , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEnc_Destroy(p := input_p; alloc := input_alloc; allocBig := input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c868520d8d317e5"></a>
## `LzmaEnc_Encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Параметр исходного C-объявления. |
| `outStream` | `ISeqOutStreamPtr` | Параметр исходного C-объявления. |
| `inStream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `allocBig` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes LzmaEnc_Encode ( CLzmaEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEnc_Encode(p := input_p; outStream := input_outStream; inStream := input_inStream; progress := input_progress; alloc := input_alloc; allocBig := input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b51c9756c01df2e8"></a>
## `LzmaEnc_IsWriteEndMark`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Параметр исходного C-объявления. |

```c
unsigned LzmaEnc_IsWriteEndMark ( CLzmaEncHandle p )
```

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEnc_IsWriteEndMark(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20ac83f2ab6dd867"></a>
## `LzmaEnc_MemEncode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Параметр исходного C-объявления. |
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `SizeT *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT` | Параметр исходного C-объявления. |
| `writeEndMark` | `int` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `allocBig` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes LzmaEnc_MemEncode ( CLzmaEncHandle p , Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEnc_MemEncode(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; writeEndMark := input_writeEndMark; progress := input_progress; alloc := input_alloc; allocBig := input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00806b834bf773df"></a>
## `LzmaEnc_SetDataSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Параметр исходного C-объявления. |
| `expectedDataSiize` | `UInt64` | Параметр исходного C-объявления. |

```c
void LzmaEnc_SetDataSize ( CLzmaEncHandle p , UInt64 expectedDataSiize )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEnc_SetDataSize(p := input_p; expectedDataSiize := input_expectedDataSiize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_edbef6ce52337374"></a>
## `LzmaEnc_SetProps`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Параметр исходного C-объявления. |
| `props` | `const CLzmaEncProps *` | Параметр исходного C-объявления. |

```c
SRes LzmaEnc_SetProps ( CLzmaEncHandle p , const CLzmaEncProps * props )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEnc_SetProps(p := input_p; props := input_props)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e44bc8909a8ba438"></a>
## `LzmaEnc_WriteProperties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaEncHandle` | Параметр исходного C-объявления. |
| `properties` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT *` | Параметр исходного C-объявления. |

```c
SRes LzmaEnc_WriteProperties ( CLzmaEncHandle p , Byte * properties , SizeT * size )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEnc_WriteProperties(p := input_p; properties := input_properties; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93b2bea978caf310"></a>
## `LzmaEncode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `SizeT *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT` | Параметр исходного C-объявления. |
| `props` | `const CLzmaEncProps *` | Параметр исходного C-объявления. |
| `propsEncoded` | `Byte *` | Параметр исходного C-объявления. |
| `propsSize` | `SizeT *` | Параметр исходного C-объявления. |
| `writeEndMark` | `int` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `allocBig` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes LzmaEncode ( Byte * dest , SizeT * destLen , const Byte * src , SizeT srcLen , const CLzmaEncProps * props , Byte * propsEncoded , SizeT * propsSize , int writeEndMark , ICompressProgressPtr progress , ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaEncode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; props := input_props; propsEncoded := input_propsEncoded; propsSize := input_propsSize; writeEndMark := input_writeEndMark; progress := input_progress; alloc := input_alloc; allocBig := input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaEnc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaEnc.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cba760168e78c782"></a>
## `LzmaProps_Decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CLzmaProps *` | Параметр исходного C-объявления. |
| `data` | `const Byte *` | Параметр исходного C-объявления. |
| `size` | `unsigned` | Параметр исходного C-объявления. |

```c
SRes LzmaProps_Decode ( CLzmaProps * p , const Byte * data , unsigned size )
```

LzmaProps_Decode — декодирует свойства

**Результат:** SZ_OK
SZ_ERROR_UNSUPPORTED - Неподдерживаемые свойства

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaProps_Decode(p := input_p; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L37) · [LzmaDec.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L43)


<a id="method-capi_2c17b07ecf284df4"></a>
## `LzmaUncompress`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `unsigned char *` | Параметр исходного C-объявления. |
| `destLen` | `size_t *` | Параметр исходного C-объявления. |
| `src` | `const unsigned char *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `props` | `const unsigned char *` | Параметр исходного C-объявления. |
| `propsSize` | `size_t` | Параметр исходного C-объявления. |

```c
Z7_STDAPI LzmaUncompress ( unsigned char * dest , size_t * destLen , const unsigned char * src , SizeT * srcLen , const unsigned char * props , size_t propsSize )
```

LzmaUncompress -------------- In: dest - buffer выходных данных destLen - размер buffer выходных данных src - входные данные srcLen - размер входных данных Out: destLen - размер обработанных выходных данных srcLen - размер обработанных входных данных

**Результат:** SZ_OK                - OK
SZ_ERROR_DATA        - Ошибка данных SZ_ERROR_MEM — ошибка memory allocation SZ_ERROR_UNSUPPORTED — неподдерживаемые свойства SZ_ERROR_INPUT_EOF — требуется больше byte во input buffer (src)

**Форма вызова:**

```lm2
archive\lzma_sdk\LzmaUncompress(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; props := input_props; propsSize := input_propsSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzmaLib.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L114) · [LzmaLib.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L133)


<a id="method-capi_fc64aeac41e0f916"></a>
## `ManualResetEvent_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CManualResetEvent *` | Параметр исходного C-объявления. |
| `signaled` | `int` | Параметр исходного C-объявления. |

```c
WRes ManualResetEvent_Create ( CManualResetEvent * p , int signaled )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\ManualResetEvent_Create(p := input_p; signaled := input_signaled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d3679c85b996b1f"></a>
## `ManualResetEvent_CreateNotSignaled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CManualResetEvent *` | Параметр исходного C-объявления. |

```c
WRes ManualResetEvent_CreateNotSignaled ( CManualResetEvent * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L172)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2decd468b05e047f"></a>
## `MatchFinderMt_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinderMt *` | Параметр исходного C-объявления. |

```c
void MatchFinderMt_Construct ( CMatchFinderMt * p )
```

только для части горы

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinderMt_Construct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L100) · [LzFindMt.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L101)


<a id="method-capi_15551a859b7b8309"></a>
## `MatchFinderMt_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinderMt *` | Параметр исходного C-объявления. |
| `historySize` | `UInt32` | Параметр исходного C-объявления. |
| `keepAddBufferBefore` | `UInt32` | Параметр исходного C-объявления. |
| `matchMaxLen` | `UInt32` | Параметр исходного C-объявления. |
| `keepAddBufferAfter` | `UInt32` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes MatchFinderMt_Create ( CMatchFinderMt * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinderMt_Create(p := input_p; historySize := input_historySize; keepAddBufferBefore := input_keepAddBufferBefore; matchMaxLen := input_matchMaxLen; keepAddBufferAfter := input_keepAddBufferAfter; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02ae59eb95277dff"></a>
## `MatchFinderMt_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinderMt *` | Параметр исходного C-объявления. |
| `vTable` | `IMatchFinder2 *` | Параметр исходного C-объявления. |

```c
void MatchFinderMt_CreateVTable ( CMatchFinderMt * p , IMatchFinder2 * vTable )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinderMt_CreateVTable(p := input_p; vTable := input_vTable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f85d5c0243dc442b"></a>
## `MatchFinderMt_Destruct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinderMt *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void MatchFinderMt_Destruct ( CMatchFinderMt * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinderMt_Destruct(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_653465804516f13d"></a>
## `MatchFinderMt_InitMt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinderMt *` | Параметр исходного C-объявления. |

```c
SRes MatchFinderMt_InitMt ( CMatchFinderMt * p )
```

вызовите MatchFinderMt_InitMt() перед IMatchFinder::Init()

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinderMt_InitMt(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L108) · [LzFindMt.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L109)


<a id="method-capi_3f477c10165e161d"></a>
## `MatchFinderMt_ReleaseStream`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinderMt *` | Параметр исходного C-объявления. |

```c
void MatchFinderMt_ReleaseStream ( CMatchFinderMt * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinderMt_ReleaseStream(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFindMt.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9386629ab08056eb"></a>
## `MatchFinder_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |

```c
void MatchFinder_Construct ( CMatchFinder * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_Construct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec1d568e1489a8eb"></a>
## `MatchFinder_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |
| `historySize` | `UInt32` | Параметр исходного C-объявления. |
| `keepAddBufferBefore` | `UInt32` | Параметр исходного C-объявления. |
| `matchMaxLen` | `UInt32` | Параметр исходного C-объявления. |
| `keepAddBufferAfter` | `UInt32` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
int MatchFinder_Create ( CMatchFinder * p , UInt32 historySize , UInt32 keepAddBufferBefore , UInt32 matchMaxLen , UInt32 keepAddBufferAfter , ISzAllocPtr alloc )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_Create(p := input_p; historySize := input_historySize; keepAddBufferBefore := input_keepAddBufferBefore; matchMaxLen := input_matchMaxLen; keepAddBufferAfter := input_keepAddBufferAfter; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9aee373ca7867b61"></a>
## `MatchFinder_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |
| `vTable` | `IMatchFinder2 *` | Параметр исходного C-объявления. |

```c
void MatchFinder_CreateVTable ( CMatchFinder * p , IMatchFinder2 * vTable )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_CreateVTable(p := input_p; vTable := input_vTable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2cdd034a93dcdfa"></a>
## `MatchFinder_Free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void MatchFinder_Free ( CMatchFinder * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_Free(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4a4fe4a12ab3a91"></a>
## `MatchFinder_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `void *` | Параметр исходного C-объявления. |

```c
void MatchFinder_Init ( void * p )
```

void MatchFinder_Init(CMatchFinder *p);

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L147) · [LzFind.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L148)


<a id="method-capi_7c5847136ffb4713"></a>
## `MatchFinder_Init_4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |

```c
void MatchFinder_Init_4 ( CMatchFinder * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_Init_4(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a85fa87d89593bbb"></a>
## `MatchFinder_Init_HighHash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |

```c
void MatchFinder_Init_HighHash ( CMatchFinder * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_Init_HighHash(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4d3981d8c654952"></a>
## `MatchFinder_Init_LowHash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |

```c
void MatchFinder_Init_LowHash ( CMatchFinder * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_Init_LowHash(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f61eaf6328d196d"></a>
## `MatchFinder_MoveBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |

```c
void MatchFinder_MoveBlock ( CMatchFinder * p )
```

byte *MatchFinder_GetPointerToCurrentPos(CMatchFinder *p);

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_MoveBlock(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L68) · [LzFind.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L69)


<a id="method-capi_5101770240f841b1"></a>
## `MatchFinder_NeedMove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |

```c
int MatchFinder_NeedMove ( CMatchFinder * p )
```

#define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_NeedMove(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L60) · [LzFind.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L67)


<a id="method-capi_04364e121ba41e3d"></a>
## `MatchFinder_Normalize3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `subValue` | `UInt32` | Параметр исходного C-объявления. |
| `items` | `CLzRef *` | Параметр исходного C-объявления. |
| `numItems` | `size_t` | Параметр исходного C-объявления. |

```c
void MatchFinder_Normalize3 ( UInt32 subValue , CLzRef * items , size_t numItems )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_Normalize3(subValue := input_subValue; items := input_items; numItems := input_numItems)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89f4e0a903af3406"></a>
## `MatchFinder_ReadIfRequired`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMatchFinder *` | Параметр исходного C-объявления. |

```c
void MatchFinder_ReadIfRequired ( CMatchFinder * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MatchFinder_ReadIfRequired(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [LzFind.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35ec9d373ef14646"></a>
## `MidAlloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * MidAlloc ( size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MidAlloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dca5f3800472f9b"></a>
## `MidFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `address` | `void *` | Параметр исходного C-объявления. |

```c
void MidFree ( void * address )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MidFree(address := input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1e196b2e7279b82"></a>
## `MtCoder_Code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtCoder *` | Параметр исходного C-объявления. |

```c
SRes MtCoder_Code ( CMtCoder * p )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtCoder_Code(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtCoder.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_996a3b21e3253d90"></a>
## `MtCoder_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtCoder *` | Параметр исходного C-объявления. |

```c
void MtCoder_Construct ( CMtCoder * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtCoder_Construct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtCoder.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24b6c73f3d88ef09"></a>
## `MtCoder_Destruct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtCoder *` | Параметр исходного C-объявления. |

```c
void MtCoder_Destruct ( CMtCoder * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtCoder_Destruct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtCoder.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1105c1c6b05ecb5"></a>
## `MtDecThread_FreeInBufs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `CMtDecThread *` | Параметр исходного C-объявления. |

```c
void MtDecThread_FreeInBufs ( CMtDecThread * t )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtDecThread_FreeInBufs(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53230e60128dc070"></a>
## `MtDec_Code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtDec *` | Параметр исходного C-объявления. |

```c
SRes MtDec_Code ( CMtDec * p )
```

MtDec_Code() возвращает: SZ_OK - в большинстве случаев MY_SRes_HRESULT_FROM_WRes(WRes_error) - в случае неожиданной ошибки в function обработки потоков.

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtDec_Code(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L186) · [MtDec.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L192)


<a id="method-capi_721336b99185d769"></a>
## `MtDec_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtDec *` | Параметр исходного C-объявления. |

```c
void MtDec_Construct ( CMtDec * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtDec_Construct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75ecb90ac962c66b"></a>
## `MtDec_Destruct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtDec *` | Параметр исходного C-объявления. |

```c
void MtDec_Destruct ( CMtDec * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtDec_Destruct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L184)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_756fca6f956a5b3c"></a>
## `MtDec_GetCrossBuff`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtDec *` | Параметр исходного C-объявления. |

```c
Byte * MtDec_GetCrossBuff ( CMtDec * p )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtDec_GetCrossBuff(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L193)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf4c6e3472bfa8b7"></a>
## `MtDec_PrepareRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtDec *` | Параметр исходного C-объявления. |

```c
int MtDec_PrepareRead ( CMtDec * p )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtDec_PrepareRead(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_288615ba6cf109fe"></a>
## `MtDec_Read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtDec *` | Параметр исходного C-объявления. |
| `inLim` | `size_t *` | Параметр исходного C-объявления. |

```c
const Byte * MtDec_Read ( CMtDec * p , size_t * inLim )
```

**Native result:** `const Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtDec_Read(p := input_p; inLim := input_inLim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f871b498a7b2046"></a>
## `MtProgressThunk_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtProgressThunk *` | Параметр исходного C-объявления. |

```c
void MtProgressThunk_CreateVTable ( CMtProgressThunk * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtProgressThunk_CreateVTable(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtCoder.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0572204ee180fa13"></a>
## `MtProgress_GetError`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtProgress *` | Параметр исходного C-объявления. |

```c
SRes MtProgress_GetError ( CMtProgress * p )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtProgress_GetError(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_378cd2be3c74be7f"></a>
## `MtProgress_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtProgress *` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |

```c
void MtProgress_Init ( CMtProgress * p , ICompressProgressPtr progress )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtProgress_Init(p := input_p; progress := input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_700ad6e3c0bcadef"></a>
## `MtProgress_ProgressAdd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtProgress *` | Параметр исходного C-объявления. |
| `inSize` | `UInt64` | Параметр исходного C-объявления. |
| `outSize` | `UInt64` | Параметр исходного C-объявления. |

```c
SRes MtProgress_ProgressAdd ( CMtProgress * p , UInt64 inSize , UInt64 outSize )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtProgress_ProgressAdd(p := input_p; inSize := input_inSize; outSize := input_outSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d634784551208bb4"></a>
## `MtProgress_Progress_ST`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtProgress *` | Параметр исходного C-объявления. |

```c
SRes MtProgress_Progress_ST ( CMtProgress * p )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtProgress_Progress_ST(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c7a3683e020d9ab"></a>
## `MtProgress_SetError`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CMtProgress *` | Параметр исходного C-объявления. |
| `res` | `SRes` | Параметр исходного C-объявления. |

```c
void MtProgress_SetError ( CMtProgress * p , SRes res )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MtProgress_SetError(p := input_p; res := input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [MtDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fdaaec6546c064eb"></a>
## `MyAlloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
EXTERN_C_BEGIN void * MyAlloc ( size_t size )
```

разрешено, так как free(NULL) MyAlloc(0) : возвращает NULL : но malloc(0) разрешено возвращать NULL или non_NULL MyRealloc(NULL, 0) : returns NULL : но realloc(NULL, 0) может возвращать NULL или non_NULL. MyRealloc() аналогичен realloc() в следующих случаях: MyRealloc(non_NULL, 0) :  возвращает NULL и всегда вызывает MyFree(ptr) MyRealloc(NULL, non_ZERO) :  возвращает NULL, если выделение не удалось. MyRealloc(non_NULL, non_ZERO) :  возвращает NULL, если не удалось перераспределение.

**Native result:** `EXTERN_C_BEGIN void *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MyAlloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L11) · [Alloc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L21)


<a id="method-capi_50edf92c04c9fa3d"></a>
## `MyFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `address` | `void *` | Параметр исходного C-объявления. |

```c
void MyFree ( void * address )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MyFree(address := input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_995b18af81b1d421"></a>
## `MyRealloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `address` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * MyRealloc ( void * address , size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\MyRealloc(address := input_address; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9065355e35f6e3e"></a>
## `My_SetDefaultDllDirectories`

### Аргументы

Без аргументов.

```c
EXTERN_C_BEGIN void My_SetDefaultDllDirectories ( void )
```

DllSecur.h -- DLL загрузка для безопасности 2023-03-03 : Игорь Павлов : Public Domain

**Native result:** `EXTERN_C_BEGIN void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\My_SetDefaultDllDirectories()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [DllSecur.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L1) · [DllSecur.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L13)


<a id="method-capi_bb3fcdeabc8cc937"></a>
## `OutFile_Open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
WRes OutFile_Open ( CSzFile * p , const char * name )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\OutFile_Open(p := input_p; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28118bd0c223b982"></a>
## `OutFile_OpenW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzFile *` | Параметр исходного C-объявления. |
| `name` | `const WCHAR *` | Параметр исходного C-объявления. |

```c
WRes OutFile_OpenW ( CSzFile * p , const WCHAR * name )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\OutFile_OpenW(p := input_p; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zFile.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zFile.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4393a2a7c06427f"></a>
## `Ppmd7_Alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |
| `size` | `UInt32` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
BoolInt Ppmd7_Alloc ( CPpmd7 * p , UInt32 size , ISzAllocPtr alloc )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7_Alloc(p := input_p; size := input_size; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ad7b33260f1f11d"></a>
## `Ppmd7_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |

```c
void Ppmd7_Construct ( CPpmd7 * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7_Construct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_66ee8b34b2b5e9a7"></a>
## `Ppmd7_Free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void Ppmd7_Free ( CPpmd7 * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7_Free(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_463e36d7276ad98c"></a>
## `Ppmd7_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |
| `maxOrder` | `unsigned` | Параметр исходного C-объявления. |

```c
void Ppmd7_Init ( CPpmd7 * p , unsigned maxOrder )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7_Init(p := input_p; maxOrder := input_maxOrder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_268116de36e5df14"></a>
## `Ppmd7_MakeEscFreq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |
| `numMasked` | `unsigned` | Параметр исходного C-объявления. |
| `scale` | `UInt32 *` | Параметр исходного C-объявления. |

```c
CPpmd_See * Ppmd7_MakeEscFreq ( CPpmd7 * p , unsigned numMasked , UInt32 * scale )
```

**Native result:** `CPpmd_See *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7_MakeEscFreq(p := input_p; numMasked := input_numMasked; scale := input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a420dc2b9529c3e"></a>
## `Ppmd7_Update1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |

```c
void Ppmd7_Update1 ( CPpmd7 * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7_Update1(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67008ba256df9164"></a>
## `Ppmd7_Update1_0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |

```c
void Ppmd7_Update1_0 ( CPpmd7 * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7_Update1_0(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4cfc7d0816c0c7f"></a>
## `Ppmd7_Update2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |

```c
void Ppmd7_Update2 ( CPpmd7 * p )
```

void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7_Update2(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.c#L1005) · [Ppmd7.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L121)


<a id="method-capi_245f2256db21757c"></a>
## `Ppmd7a_DecodeSymbol`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |

```c
int Ppmd7a_DecodeSymbol ( CPpmd7 * p )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7a_DecodeSymbol(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8db2325d20765e99"></a>
## `Ppmd7a_RangeDec_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7_RangeDec *` | Параметр исходного C-объявления. |

```c
BoolInt Ppmd7a_RangeDec_Init ( CPpmd7_RangeDec * p )
```

Ppmd7a_* : исходный PPMdH

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7a_RangeDec_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L160) · [Ppmd7.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L161)


<a id="method-capi_85c270961063ece7"></a>
## `Ppmd7z_DecodeSymbol`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |

```c
int Ppmd7z_DecodeSymbol ( CPpmd7 * p )
```

Z7_FORCE_INLINE статический

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7z_DecodeSymbol(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7Dec.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L62) · [Ppmd7.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L168)


<a id="method-capi_cffad1c5bc3d1803"></a>
## `Ppmd7z_EncodeSymbols`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |
| `buf` | `const Byte *` | Параметр исходного C-объявления. |
| `lim` | `const Byte *` | Параметр исходного C-объявления. |

```c
void Ppmd7z_EncodeSymbols ( CPpmd7 * p , const Byte * buf , const Byte * lim )
```

void Ppmd7z_EncodeSymbol(CPpmd7 *p, int symbol);

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7z_EncodeSymbols(p := input_p; buf := input_buf; lim := input_lim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L176) · [Ppmd7.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L177)


<a id="method-capi_7a7443e8c6e09c65"></a>
## `Ppmd7z_Flush_RangeEnc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |

```c
void Ppmd7z_Flush_RangeEnc ( CPpmd7 * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7z_Flush_RangeEnc(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc4661165c5a4a2b"></a>
## `Ppmd7z_Init_RangeEnc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7 *` | Параметр исходного C-объявления. |

```c
void Ppmd7z_Init_RangeEnc ( CPpmd7 * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7z_Init_RangeEnc(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L174)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_95482de3e29f1f83"></a>
## `Ppmd7z_RangeDec_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CPpmd7_RangeDec *` | Параметр исходного C-объявления. |

```c
BoolInt Ppmd7z_RangeDec_Init ( CPpmd7_RangeDec * p )
```

Ppmd7z_*: модифицированный PPMdH с кодером диапазона 7z.

Ppmd7Dec.c — Ppmd7z (PPMdH с кодером диапазона 7z) Декодер 2023-09-07 : Игорь Павлов: общественное достояние. Этот код основан на:
PPMd var.H (2001): Дмитрий Шкарин : Public Domain

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Ppmd7z_RangeDec_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Ppmd7Dec.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L1) · [Ppmd7.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L165) · [Ppmd7.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L166)


<a id="method-capi_c83bc8c5436dd03e"></a>
## `SecToLook_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSecToLook *` | Параметр исходного C-объявления. |

```c
void SecToLook_CreateVTable ( CSecToLook * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SecToLook_CreateVTable(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zTypes.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L434)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c3761bb2a237aab"></a>
## `SecToRead_CreateVTable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSecToRead *` | Параметр исходного C-объявления. |

```c
void SecToRead_CreateVTable ( CSecToRead * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SecToRead_CreateVTable(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zTypes.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L444)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cbbac3ae80ea81f9"></a>
## `Semaphore_Close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSemaphore *` | Параметр исходного C-объявления. |

```c
WRes Semaphore_Close ( CSemaphore * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Semaphore_Close(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L238)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50f6fe8945c11884"></a>
## `Semaphore_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSemaphore *` | Параметр исходного C-объявления. |
| `initCount` | `UInt32` | Параметр исходного C-объявления. |
| `maxCount` | `UInt32` | Параметр исходного C-объявления. |

```c
WRes Semaphore_Create ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Semaphore_Create(p := input_p; initCount := input_initCount; maxCount := input_maxCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L181)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_643fd9fea1b0664d"></a>
## `Semaphore_OptCreateInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSemaphore *` | Параметр исходного C-объявления. |
| `initCount` | `UInt32` | Параметр исходного C-объявления. |
| `maxCount` | `UInt32` | Параметр исходного C-объявления. |

```c
WRes Semaphore_OptCreateInit ( CSemaphore * p , UInt32 initCount , UInt32 maxCount )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Semaphore_OptCreateInit(p := input_p; initCount := input_initCount; maxCount := input_maxCount)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L182)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5066e7d365b195a9"></a>
## `Semaphore_Release1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSemaphore *` | Параметр исходного C-объявления. |

```c
WRes Semaphore_Release1 ( CSemaphore * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Semaphore_Release1(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L184)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2db4164d6bc8d494"></a>
## `Semaphore_ReleaseN`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSemaphore *` | Параметр исходного C-объявления. |
| `num` | `UInt32` | Параметр исходного C-объявления. |

```c
WRes Semaphore_ReleaseN ( CSemaphore * p , UInt32 num )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Semaphore_ReleaseN(p := input_p; num := input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2112f2f32071215"></a>
## `Semaphore_Wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSemaphore *` | Параметр исходного C-объявления. |

```c
WRes Semaphore_Wait ( CSemaphore * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Semaphore_Wait(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L237)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3af223889aafd1b0"></a>
## `SeqInStream_ReadByte`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |
| `buf` | `Byte *` | Параметр исходного C-объявления. |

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

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SeqInStream_ReadByte(stream := input_stream; buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zStream.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L30) · [7zTypes.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L353) · [7zTypes.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L355)


<a id="method-capi_e604efaf8baf89a2"></a>
## `SeqInStream_ReadMax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `processedSize` | `size_t *` | Параметр исходного C-объявления. |

```c
SRes SeqInStream_ReadMax ( ISeqInStreamPtr stream , void * buf , size_t * processedSize )
```

попробуйте прочитать столько, сколько доступно в stream и ограничено (*processedSize)

7zStream.c -- 7z Потоковые function 2023-04-02 : Игорь Павлов : Общественное достояние

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SeqInStream_ReadMax(stream := input_stream; buf := input_buf; processedSize := input_processedSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zStream.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zStream.c#L1) · [7zTypes.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L350) · [7zTypes.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zTypes.h#L351)


<a id="method-capi_6058ff26ea4d79ba"></a>
## `Sha256Prepare`

### Аргументы

Без аргументов.

```c
void Sha256Prepare ( void )
```

вызовите Sha256Prepare() один раз при запуске программы. Он подготавливает все поддерживаемые реализации и определяет самую быструю реализацию.

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Sha256Prepare()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [Sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L77) · [Sha256.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82)


<a id="method-capi_1bf0462f6e2bb8cd"></a>
## `Sha256_Final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSha256 *` | Параметр исходного C-объявления. |
| `digest` | `Byte *` | Параметр исходного C-объявления. |

```c
void Sha256_Final ( CSha256 * p , Byte * digest )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Sha256_Final(p := input_p; digest := input_digest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cac6b8088009928a"></a>
## `Sha256_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSha256 *` | Параметр исходного C-объявления. |

```c
void Sha256_Init ( CSha256 * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Sha256_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_417b3d3b006effd9"></a>
## `Sha256_InitState`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSha256 *` | Параметр исходного C-объявления. |

```c
void Sha256_InitState ( CSha256 * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Sha256_InitState(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff5051eb8ecbf20d"></a>
## `Sha256_SetFunction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSha256 *` | Параметр исходного C-объявления. |
| `algo` | `unsigned` | Параметр исходного C-объявления. |

```c
BoolInt Sha256_SetFunction ( CSha256 * p , unsigned algo )
```

Sha256_SetFunction()

**Результат:** 0 - значение (алгоритм) не поддерживается, и func_UpdateBlocks не менялось. 1 - func_UpdateBlocks  был установлен в соответствии со значением (алгоритм).

**Форма вызова:**

```lm2
archive\lzma_sdk\Sha256_SetFunction(p := input_p; algo := input_algo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L58) · [Sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65)


<a id="method-capi_1847108accd55c54"></a>
## `Sha256_Update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSha256 *` | Параметр исходного C-объявления. |
| `data` | `const Byte *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void Sha256_Update ( CSha256 * p , const Byte * data , size_t size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Sha256_Update(p := input_p; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46dd6a691edb7b39"></a>
## `SzAlloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
EXTERN_C_BEGIN void * SzAlloc ( ISzAllocPtr p , size_t size )
```

7zAlloc.h -- function распределения 2023-03-04 : Игорь Павлов : Общественное достояние

**Native result:** `EXTERN_C_BEGIN void *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzAlloc(p := input_p; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zAlloc.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L1) · [7zAlloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L11)


<a id="method-capi_a8513a999a59f4c9"></a>
## `SzAllocTemp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * SzAllocTemp ( ISzAllocPtr p , size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzAllocTemp(p := input_p; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zAlloc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_129fb708ed963e15"></a>
## `SzArEx_Extract`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `const CSzArEx *` | Параметр исходного C-объявления. |
| `inStream` | `ILookInStreamPtr` | Параметр исходного C-объявления. |
| `fileIndex` | `UInt32` | Параметр исходного C-объявления. |
| `blockIndex` | `UInt32 *` | Параметр исходного C-объявления. |
| `outBuffer` | `Byte * *` | Параметр исходного C-объявления. |
| `outBufferSize` | `size_t *` | Параметр исходного C-объявления. |
| `offset` | `size_t *` | Параметр исходного C-объявления. |
| `outSizeProcessed` | `size_t *` | Параметр исходного C-объявления. |
| `allocMain` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `allocTemp` | `ISzAllocPtr` | Параметр исходного C-объявления. |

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

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzArEx_Extract(db := input_db; inStream := input_inStream; fileIndex := input_fileIndex; blockIndex := input_blockIndex; outBuffer := input_outBuffer; outBufferSize := input_outBufferSize; offset := input_offset; outSizeProcessed := input_outSizeProcessed; allocMain := input_allocMain; allocTemp := input_allocTemp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L155) · [7z.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L175)


<a id="method-capi_045ea1790a6ee0bc"></a>
## `SzArEx_Free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzArEx *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void SzArEx_Free ( CSzArEx * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzArEx_Free(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7915902e2274ebd4"></a>
## `SzArEx_GetFileNameUtf16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CSzArEx *` | Параметр исходного C-объявления. |
| `fileIndex` | `size_t` | Параметр исходного C-объявления. |
| `dest` | `UInt16 *` | Параметр исходного C-объявления. |

```c
size_t SzArEx_GetFileNameUtf16 ( const CSzArEx * p , size_t fileIndex , UInt16 * dest )
```

если dest == NULL, return value указывает требуемый размер buffer в битовых символах 16, включая символ, завершающийся нулем. если dest != NULL, return value определяет количество битовых символов 16, записываемых в dest, включая символ, заканчивающийся нулем.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzArEx_GetFileNameUtf16(p := input_p; fileIndex := input_fileIndex; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L140) · [7z.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L146)


<a id="method-capi_891e9f66a39807ee"></a>
## `SzArEx_GetFolderFullPackSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CSzArEx *` | Параметр исходного C-объявления. |
| `folderIndex` | `UInt32` | Параметр исходного C-объявления. |
| `resSize` | `UInt64 *` | Параметр исходного C-объявления. |

```c
int SzArEx_GetFolderFullPackSize ( const CSzArEx * p , UInt32 folderIndex , UInt64 * resSize )
```

**Native result:** `int`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [7z.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_402528a16b0f02bc"></a>
## `SzArEx_GetFolderStreamPos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CSzArEx *` | Параметр исходного C-объявления. |
| `folderIndex` | `UInt32` | Параметр исходного C-объявления. |
| `indexInFolder` | `UInt32` | Параметр исходного C-объявления. |

```c
UInt64 SzArEx_GetFolderStreamPos ( const CSzArEx * p , UInt32 folderIndex , UInt32 indexInFolder )
```

**Native result:** `UInt64`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [7z.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e593529153a14804"></a>
## `SzArEx_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzArEx *` | Параметр исходного C-объявления. |

```c
void SzArEx_Init ( CSzArEx * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzArEx_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_095cda4e784a1bfd"></a>
## `SzArEx_Open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CSzArEx *` | Параметр исходного C-объявления. |
| `inStream` | `ILookInStreamPtr` | Параметр исходного C-объявления. |
| `allocMain` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `allocTemp` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes SzArEx_Open ( CSzArEx * p , ILookInStreamPtr inStream , ISzAllocPtr allocMain , ISzAllocPtr allocTemp )
```

SzArEx_Open Ошибки: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzArEx_Open(p := input_p; inStream := input_inStream; allocMain := input_allocMain; allocTemp := input_allocTemp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L188) · [7z.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L199)


<a id="method-capi_370a7833effae010"></a>
## `SzAr_DecodeFolder`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CSzAr *` | Параметр исходного C-объявления. |
| `folderIndex` | `UInt32` | Параметр исходного C-объявления. |
| `stream` | `ILookInStreamPtr` | Параметр исходного C-объявления. |
| `startPos` | `UInt64` | Параметр исходного C-объявления. |
| `outBuffer` | `Byte *` | Параметр исходного C-объявления. |
| `outSize` | `size_t` | Параметр исходного C-объявления. |
| `allocMain` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes SzAr_DecodeFolder ( const CSzAr * p , UInt32 folderIndex , ILookInStreamPtr stream , UInt64 startPos , Byte * outBuffer , size_t outSize , ISzAllocPtr allocMain )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzAr_DecodeFolder(p := input_p; folderIndex := input_folderIndex; stream := input_stream; startPos := input_startPos; outBuffer := input_outBuffer; outSize := input_outSize; allocMain := input_allocMain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67e42cf1bc4e0005"></a>
## `SzAr_GetFolderUnpackSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CSzAr *` | Параметр исходного C-объявления. |
| `folderIndex` | `UInt32` | Параметр исходного C-объявления. |

```c
UInt64 SzAr_GetFolderUnpackSize ( const CSzAr * p , UInt32 folderIndex )
```

**Native result:** `UInt64`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzAr_GetFolderUnpackSize(p := input_p; folderIndex := input_folderIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0fde5807fe2e6492"></a>
## `SzFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `address` | `void *` | Параметр исходного C-объявления. |

```c
void SzFree ( ISzAllocPtr p , void * address )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzFree(p := input_p; address := input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zAlloc.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6380116b057a9c7a"></a>
## `SzFreeTemp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `address` | `void *` | Параметр исходного C-объявления. |

```c
void SzFreeTemp ( ISzAllocPtr p , void * address )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzFreeTemp(p := input_p; address := input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zAlloc.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zAlloc.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7c78653b4b87f51"></a>
## `SzGetNextFolderItem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `CSzFolder *` | Параметр исходного C-объявления. |
| `sd` | `CSzData *` | Параметр исходного C-объявления. |

```c
SRes SzGetNextFolderItem ( CSzFolder * f , CSzData * sd )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\SzGetNextFolderItem(f := input_f; sd := input_sd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7z.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e78321a45061d3f5"></a>
## `ThreadNextGroup_GetNext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CThreadNextGroup *` | Параметр исходного C-объявления. |

```c
unsigned ThreadNextGroup_GetNext ( CThreadNextGroup * p )
```

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\lzma_sdk\ThreadNextGroup_GetNext(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a024fae4902e247a"></a>
## `ThreadNextGroup_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CThreadNextGroup *` | Параметр исходного C-объявления. |
| `numGroups` | `unsigned` | Параметр исходного C-объявления. |
| `startGroup` | `unsigned` | Параметр исходного C-объявления. |

```c
void ThreadNextGroup_Init ( CThreadNextGroup * p , unsigned numGroups , unsigned startGroup )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\ThreadNextGroup_Init(p := input_p; numGroups := input_numGroups; startGroup := input_startGroup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_256df3f9057a57c2"></a>
## `Thread_Close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CThread *` | Параметр исходного C-объявления. |

```c
WRes Thread_Close ( CThread * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Thread_Close(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_001f7fa8d8478dc0"></a>
## `Thread_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CThread *` | Параметр исходного C-объявления. |
| `func` | `THREAD_FUNC_TYPE` | Параметр исходного C-объявления. |
| `param` | `LPVOID` | Параметр исходного C-объявления. |

```c
WRes Thread_Create ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Thread_Create(p := input_p; func := input_func; param := input_param)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2724a75ee394086"></a>
## `Thread_Create_With_Affinity`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CThread *` | Параметр исходного C-объявления. |
| `func` | `THREAD_FUNC_TYPE` | Параметр исходного C-объявления. |
| `param` | `LPVOID` | Параметр исходного C-объявления. |
| `affinity` | `CAffinityMask` | Параметр исходного C-объявления. |

```c
WRes Thread_Create_With_Affinity ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , CAffinityMask affinity )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Thread_Create_With_Affinity(p := input_p; func := input_func; param := input_param; affinity := input_affinity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f33c35acd21637f"></a>
## `Thread_Create_With_CpuSet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CThread *` | Параметр исходного C-объявления. |
| `func` | `THREAD_FUNC_TYPE` | Параметр исходного C-объявления. |
| `param` | `LPVOID` | Параметр исходного C-объявления. |
| `cpuSet` | `const CCpuSet *` | Параметр исходного C-объявления. |

```c
WRes Thread_Create_With_CpuSet ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , const CCpuSet * cpuSet )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Thread_Create_With_CpuSet(p := input_p; func := input_func; param := input_param; cpuSet := input_cpuSet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9ee5d4d4e242871"></a>
## `Thread_Create_With_Group`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CThread *` | Параметр исходного C-объявления. |
| `func` | `THREAD_FUNC_TYPE` | Параметр исходного C-объявления. |
| `param` | `LPVOID` | Параметр исходного C-объявления. |
| `group` | `unsigned` | Параметр исходного C-объявления. |
| `affinityMask` | `CAffinityMask` | Параметр исходного C-объявления. |

```c
WRes Thread_Create_With_Group ( CThread * p , THREAD_FUNC_TYPE func , LPVOID param , unsigned group , CAffinityMask affinityMask )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Thread_Create_With_Group(p := input_p; func := input_func; param := input_param; group := input_group; affinityMask := input_affinityMask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2264742d1be4ffc3"></a>
## `Thread_Wait_Close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CThread *` | Параметр исходного C-объявления. |

```c
WRes Thread_Wait_Close ( CThread * p )
```

**Native result:** `WRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Thread_Wait_Close(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Threads.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_384306a894335c5d"></a>
## `XzBlock_Parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzBlock *` | Параметр исходного C-объявления. |
| `header` | `const Byte *` | Параметр исходного C-объявления. |

```c
SRes XzBlock_Parse ( CXzBlock * p , const Byte * header )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzBlock_Parse(p := input_p; header := input_header)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5a103ed4d363a4a"></a>
## `XzBlock_ReadHeader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzBlock *` | Параметр исходного C-объявления. |
| `inStream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |
| `isIndex` | `BoolInt *` | Параметр исходного C-объявления. |
| `headerSizeRes` | `UInt32 *` | Параметр исходного C-объявления. |

```c
SRes XzBlock_ReadHeader ( CXzBlock * p , ISeqInStreamPtr inStream , BoolInt * isIndex , UInt32 * headerSizeRes )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzBlock_ReadHeader(p := input_p; inStream := input_inStream; isIndex := input_isIndex; headerSizeRes := input_headerSizeRes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87cb8e97d322f752"></a>
## `XzCheck_Final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzCheck *` | Параметр исходного C-объявления. |
| `digest` | `Byte *` | Параметр исходного C-объявления. |

```c
int XzCheck_Final ( CXzCheck * p , Byte * digest )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzCheck_Final(p := input_p; digest := input_digest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_722b45497f850207"></a>
## `XzCheck_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzCheck *` | Параметр исходного C-объявления. |
| `mode` | `unsigned` | Параметр исходного C-объявления. |

```c
void XzCheck_Init ( CXzCheck * p , unsigned mode )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzCheck_Init(p := input_p; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49f8f083c267fd22"></a>
## `XzCheck_Update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzCheck *` | Параметр исходного C-объявления. |
| `data` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void XzCheck_Update ( CXzCheck * p , const void * data , size_t size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzCheck_Update(p := input_p; data := input_data; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71aa1a68b1dac5df"></a>
## `XzDecMtProps_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzDecMtProps *` | Параметр исходного C-объявления. |

```c
void XzDecMtProps_Init ( CXzDecMtProps * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzDecMtProps_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L457)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7670cfae59085ab3"></a>
## `XzDecMt_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | XzDecMt использует CAlignOffsetAlloc для address, выделенных с помощью (alloc). |
| `allocMid` | `ISzAllocPtr` | для больших выделений лучше использовать выровненное распределение |

```c
CXzDecMtHandle XzDecMt_Create ( ISzAllocPtr alloc , ISzAllocPtr allocMid )
```

**Native result:** `CXzDecMtHandle`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzDecMt_Create(alloc := input_alloc; allocMid := input_allocMid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L463) · [Xz.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L468)


<a id="method-capi_299ee1d125f40022"></a>
## `XzDecMt_Decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzDecMtHandle` | Параметр исходного C-объявления. |
| `props` | `const CXzDecMtProps *` | Параметр исходного C-объявления. |
| `outDataSize` | `const UInt64 *` | Параметр исходного C-объявления. |
| `finishMode` | `int` | Параметр исходного C-объявления. |
| `outStream` | `ISeqOutStreamPtr` | Параметр исходного C-объявления. |
| `inStream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |
| `stat` | `CXzStatInfo *` | Параметр исходного C-объявления. |
| `isMT` | `int *` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |

```c
SRes XzDecMt_Decode ( CXzDecMtHandle p , const CXzDecMtProps * props , const UInt64 * outDataSize , int finishMode , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , CXzStatInfo * stat , int * isMT , ICompressProgressPtr progress )
```

XzDecMt_Decode() SRes: это комбинированный результат декодирования. Он также равен stat->CombinedRes.

SZ_OK — проверка отсутствия ошибок также выводит значение в (stat->DataAfterEnd), которое может отображать дополнительные возможные ошибки.

SZ_ERROR_MEM — ошибка memory allocation SZ_ERROR_NO_ARCHIVE — это не архив xz SZ_ERROR_ARCHIVE — ошибка заголовков SZ_ERROR_DATA — ошибка данных SZ_ERROR_UNSUPPORTED — неподдерживаемый method или свойства method SZ_ERROR_CRC        - CRC Error SZ_ERROR_INPUT_EOF — требуется больше входных данных SZ_ERROR_WRITE - ошибка ISeqOutStream (SZ_ERROR_READ) - ошибки ISeqInStream (SZ_ERROR_PROGRESS) - ошибки ICompressProgress SZ_ERROR_THREAD - ошибка в многопоточных function MY_SRes_HRESULT_FROM_WRes(WRes_error) - ошибка в многопоточной function

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzDecMt_Decode(p := input_p; props := input_props; outDataSize := input_outDataSize; finishMode := input_finishMode; outStream := input_outStream; inStream := input_inStream; stat := input_stat; isMT := input_isMT; progress := input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L504) · [Xz.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L527)


<a id="method-capi_a231f06416bea8dc"></a>
## `XzDecMt_Destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzDecMtHandle` | Параметр исходного C-объявления. |

```c
void XzDecMt_Destroy ( CXzDecMtHandle p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzDecMt_Destroy(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L469)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4e67b2a14f85836"></a>
## `XzEnc_Create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |
| `allocBig` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
CXzEncHandle XzEnc_Create ( ISzAllocPtr alloc , ISzAllocPtr allocBig )
```

Z7_DECLARE_HANDLE(CXzEncHandle)

**Native result:** `CXzEncHandle`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzEnc_Create(alloc := input_alloc; allocBig := input_allocBig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L47) · [XzEnc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L49)


<a id="method-capi_838816b18ad119c8"></a>
## `XzEnc_Destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzEncHandle` | Параметр исходного C-объявления. |

```c
void XzEnc_Destroy ( CXzEncHandle p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzEnc_Destroy(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_180a177dbb38e2f1"></a>
## `XzEnc_Encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzEncHandle` | Параметр исходного C-объявления. |
| `outStream` | `ISeqOutStreamPtr` | Параметр исходного C-объявления. |
| `inStream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |

```c
SRes XzEnc_Encode ( CXzEncHandle p , ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzEnc_Encode(p := input_p; outStream := input_outStream; inStream := input_inStream; progress := input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5eae06bea828ca52"></a>
## `XzEnc_SetDataSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzEncHandle` | Параметр исходного C-объявления. |
| `expectedDataSiize` | `UInt64` | Параметр исходного C-объявления. |

```c
void XzEnc_SetDataSize ( CXzEncHandle p , UInt64 expectedDataSiize )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzEnc_SetDataSize(p := input_p; expectedDataSiize := input_expectedDataSiize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0a72de0f62d9f8f"></a>
## `XzEnc_SetProps`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzEncHandle` | Параметр исходного C-объявления. |
| `props` | `const CXzProps *` | Параметр исходного C-объявления. |

```c
SRes XzEnc_SetProps ( CXzEncHandle p , const CXzProps * props )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzEnc_SetProps(p := input_p; props := input_props)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96735bd0cda0115f"></a>
## `XzFilterProps_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzFilterProps *` | Параметр исходного C-объявления. |

```c
void XzFilterProps_Init ( CXzFilterProps * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzFilterProps_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35830e5254859224"></a>
## `XzFlags_GetCheckSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `CXzStreamFlags` | Параметр исходного C-объявления. |

```c
unsigned XzFlags_GetCheckSize ( CXzStreamFlags f )
```

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzFlags_GetCheckSize(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a35956fddf606937"></a>
## `XzProps_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzProps *` | Параметр исходного C-объявления. |

```c
void XzProps_Init ( CXzProps * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzProps_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50f69c9e8bc1bf20"></a>
## `XzStatInfo_Clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzStatInfo *` | Параметр исходного C-объявления. |

```c
void XzStatInfo_Clear ( CXzStatInfo * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzStatInfo_Clear(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac9a919122bc76ea"></a>
## `XzUnpacker_Code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzUnpacker *` | Параметр исходного C-объявления. |
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `SizeT *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `srcFinished` | `int` | Параметр исходного C-объявления. |
| `finishMode` | `ECoderFinishMode` | Параметр исходного C-объявления. |
| `status` | `ECoderStatus *` | Параметр исходного C-объявления. |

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

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_Code(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; srcFinished := input_srcFinished; finishMode := input_finishMode; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L333) · [Xz.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L365)


<a id="method-capi_9ed6eba5267164cc"></a>
## `XzUnpacker_CodeFull`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzUnpacker *` | Параметр исходного C-объявления. |
| `dest` | `Byte *` | Параметр исходного C-объявления. |
| `destLen` | `SizeT *` | Параметр исходного C-объявления. |
| `src` | `const Byte *` | Параметр исходного C-объявления. |
| `srcLen` | `SizeT *` | Параметр исходного C-объявления. |
| `finishMode` | `ECoderFinishMode` | Параметр исходного C-объявления. |
| `status` | `ECoderStatus *` | Параметр исходного C-объявления. |

```c
SRes XzUnpacker_CodeFull ( CXzUnpacker * p , Byte * dest , SizeT * destLen , const Byte * src , SizeT * srcLen , ECoderFinishMode finishMode , ECoderStatus * status )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_CodeFull(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L369)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_adaa4ce9b72ea487"></a>
## `XzUnpacker_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzUnpacker *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | лучше выровнено для распределения строк cache |

```c
void XzUnpacker_Construct ( CXzUnpacker * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_Construct(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L281) · [Xz.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L282)


<a id="method-capi_98d916c80bdb3d6b"></a>
## `XzUnpacker_Free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzUnpacker *` | Параметр исходного C-объявления. |

```c
void XzUnpacker_Free ( CXzUnpacker * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_Free(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L285)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb841abc19aaeba2"></a>
## `XzUnpacker_GetExtraSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CXzUnpacker *` | Параметр исходного C-объявления. |

```c
UInt64 XzUnpacker_GetExtraSize ( const CXzUnpacker * p )
```

XzUnpacker_GetExtraSize() возвращает количество неподтвержденных byte, если он находится в состоянии (XZ_STATE_STREAM_HEADER) или в состоянии (XZ_STATE_STREAM_PADDING). Эти byte могут быть какими-то данными после архива xz или началом нового stream xz.

Вызовите XzUnpacker_GetExtraSize() после function XzUnpacker_Code(), чтобы определить реальный размер stream xz в двух случаях, если XzUnpacker_Code() возвращает:
res == SZ_OK && status == CODER_STATUS_NEEDS_MORE_INPUT res == SZ_ERROR_NO_ARCHIVE

**Native result:** `UInt64`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_GetExtraSize(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L380) · [Xz.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L392)


<a id="method-capi_6571961d03f23f20"></a>
## `XzUnpacker_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzUnpacker *` | Параметр исходного C-объявления. |

```c
void XzUnpacker_Init ( CXzUnpacker * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_Init(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d2bb4d4b69f56ca"></a>
## `XzUnpacker_IsBlockFinished`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CXzUnpacker *` | Параметр исходного C-объявления. |

```c
BoolInt XzUnpacker_IsBlockFinished ( const CXzUnpacker * p )
```

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_IsBlockFinished(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L408)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_623bf777b5095345"></a>
## `XzUnpacker_IsStreamWasFinished`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CXzUnpacker *` | Параметр исходного C-объявления. |

```c
BoolInt XzUnpacker_IsStreamWasFinished ( const CXzUnpacker * p )
```

Если вы декодируете полный stream(и) xz, то вы можете вызвать XzUnpacker_IsStreamWasFinished() после успешного XzUnpacker_CodeFull() или после последнего вызова XzUnpacker_Code().

**Native result:** `BoolInt`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_IsStreamWasFinished(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L373) · [Xz.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L378)


<a id="method-capi_d97732b5346d8643"></a>
## `XzUnpacker_PrepareToRandomBlockDecoding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzUnpacker *` | Параметр исходного C-объявления. |

```c
void XzUnpacker_PrepareToRandomBlockDecoding ( CXzUnpacker * p )
```

для случайного декодирования блоков: XzUnpacker_Init(); установите CXzUnpacker::streamFlags XzUnpacker_PrepareToRandomBlockDecoding() loop { XzUnpacker_Code() XzUnpacker_IsBlockFinished() }

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_PrepareToRandomBlockDecoding(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L395) · [Xz.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L407)


<a id="method-capi_36030e45b47d0a6a"></a>
## `XzUnpacker_SetOutBuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzUnpacker *` | Параметр исходного C-объявления. |
| `outBuf` | `Byte *` | Параметр исходного C-объявления. |
| `outBufSize` | `size_t` | Параметр исходного C-объявления. |

```c
void XzUnpacker_SetOutBuf ( CXzUnpacker * p , Byte * outBuf , size_t outBufSize )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\XzUnpacker_SetOutBuf(p := input_p; outBuf := input_outBuf; outBufSize := input_outBufSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L284)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fcdd9923d1554325"></a>
## `Xz_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzStream *` | Параметр исходного C-объявления. |

```c
void Xz_Construct ( CXzStream * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_Construct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31b9667a45821fde"></a>
## `Xz_Encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `outStream` | `ISeqOutStreamPtr` | Параметр исходного C-объявления. |
| `inStream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |
| `props` | `const CXzProps *` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |

```c
SRes Xz_Encode ( ISeqOutStreamPtr outStream , ISeqInStreamPtr inStream , const CXzProps * props , ICompressProgressPtr progress )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_Encode(outStream := input_outStream; inStream := input_inStream; props := input_props; progress := input_progress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c69014159b831da0"></a>
## `Xz_EncodeEmpty`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `outStream` | `ISeqOutStreamPtr` | Параметр исходного C-объявления. |

```c
SRes Xz_EncodeEmpty ( ISeqOutStreamPtr outStream )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_EncodeEmpty(outStream := input_outStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [XzEnc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzEnc.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63e63a3775cbcf5b"></a>
## `Xz_Free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzStream *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void Xz_Free ( CXzStream * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_Free(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b39f2d9f97fe21f0"></a>
## `Xz_GetPackSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CXzStream *` | Параметр исходного C-объявления. |

```c
UInt64 Xz_GetPackSize ( const CXzStream * p )
```

**Native result:** `UInt64`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_GetPackSize(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c9a3171f7884100"></a>
## `Xz_GetUnpackSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CXzStream *` | Параметр исходного C-объявления. |

```c
UInt64 Xz_GetUnpackSize ( const CXzStream * p )
```

**Native result:** `UInt64`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_GetUnpackSize(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_204286e8e6b2c457"></a>
## `Xz_ParseHeader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzStreamFlags *` | Параметр исходного C-объявления. |
| `buf` | `const Byte *` | Параметр исходного C-объявления. |

```c
SRes Xz_ParseHeader ( CXzStreamFlags * p , const Byte * buf )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_ParseHeader(p := input_p; buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_208413b13a59d0cf"></a>
## `Xz_ReadHeader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzStreamFlags *` | Параметр исходного C-объявления. |
| `inStream` | `ISeqInStreamPtr` | Параметр исходного C-объявления. |

```c
SRes Xz_ReadHeader ( CXzStreamFlags * p , ISeqInStreamPtr inStream )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_ReadHeader(p := input_p; inStream := input_inStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee478932fdf30738"></a>
## `Xz_ReadVarInt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const Byte *` | Параметр исходного C-объявления. |
| `maxSize` | `size_t` | Параметр исходного C-объявления. |
| `value` | `UInt64 *` | Параметр исходного C-объявления. |

```c
EXTERN_C_BEGIN unsigned Xz_ReadVarInt ( const Byte * p , size_t maxSize , UInt64 * value )
```

Xz.h - Интерфейс Xz Игорь Павлов : Общественное достояние

**Native result:** `EXTERN_C_BEGIN unsigned`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_ReadVarInt(p := input_p; maxSize := input_maxSize; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L1) · [Xz.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L24)


<a id="method-capi_fc3533fc3bb7331a"></a>
## `Xz_StateCoder_Bc_SetFromMethod_Func`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `IStateCoder *` | Параметр исходного C-объявления. |
| `id` | `UInt64` | Параметр исходного C-объявления. |
| `func` | `Xz_Func_BcFilterStateBase_Filter` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes Xz_StateCoder_Bc_SetFromMethod_Func ( IStateCoder * p , UInt64 id , Xz_Func_BcFilterStateBase_Filter func , ISzAllocPtr alloc )
```

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(p := input_p; id := input_id; func := input_func; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L198)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e35c24a860241f74"></a>
## `Xz_WriteVarInt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `Byte *` | Параметр исходного C-объявления. |
| `v` | `UInt64` | Параметр исходного C-объявления. |

```c
unsigned Xz_WriteVarInt ( Byte * buf , UInt64 v )
```

**Native result:** `unsigned`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xz_WriteVarInt(buf := input_buf; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5abc4ae0f7388288"></a>
## `Xzs_Construct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzs *` | Параметр исходного C-объявления. |

```c
void Xzs_Construct ( CXzs * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xzs_Construct(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f42c4c91a787cc2"></a>
## `Xzs_Free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzs *` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
void Xzs_Free ( CXzs * p , ISzAllocPtr alloc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xzs_Free(p := input_p; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4022215fd42b336"></a>
## `Xzs_GetNumBlocks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CXzs *` | Параметр исходного C-объявления. |

```c
UInt64 Xzs_GetNumBlocks ( const CXzs * p )
```

**Native result:** `UInt64`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xzs_GetNumBlocks(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4f6d97e7e1ed5b9"></a>
## `Xzs_GetUnpackSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const CXzs *` | Параметр исходного C-объявления. |

```c
UInt64 Xzs_GetUnpackSize ( const CXzs * p )
```

**Native result:** `UInt64`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xzs_GetUnpackSize(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d5563a82d6a5a9c"></a>
## `Xzs_ReadBackward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `CXzs *` | Параметр исходного C-объявления. |
| `inStream` | `ILookInStreamPtr` | Параметр исходного C-объявления. |
| `startOffset` | `Int64 *` | Параметр исходного C-объявления. |
| `progress` | `ICompressProgressPtr` | Параметр исходного C-объявления. |
| `alloc` | `ISzAllocPtr` | Параметр исходного C-объявления. |

```c
SRes Xzs_ReadBackward ( CXzs * p , ILookInStreamPtr inStream , Int64 * startOffset , ICompressProgressPtr progress , ISzAllocPtr alloc )
```

Xzs_ReadBackward() необходимо вызывать для пустого object CXzs. Xzs_ReadBackward() может возвращать непустой object с (p->num != 0) даже в случае ошибки.

**Native result:** `SRes`.

**Форма вызова:**

```lm2
archive\lzma_sdk\Xzs_ReadBackward(p := input_p; inStream := input_inStream; startOffset := input_startOffset; progress := input_progress; alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Xz.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L143) · [Xz.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L147)


<a id="method-capi_f1defc5b6872b893"></a>
## `z7_AlignedAlloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * z7_AlignedAlloc ( size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_AlignedAlloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bbdda0adf6b5f3a9"></a>
## `z7_AlignedFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `void *` | Параметр исходного C-объявления. |

```c
void z7_AlignedFree ( void * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_AlignedFree(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff151bc923abdc1f"></a>
## `z7_BranchConvSt_X86_Dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |
| `state` | `UInt32 *` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConvSt_X86_Dec ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Dec(data := input_data; size := input_size; pc := input_pc; state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3f194cd65c394fe"></a>
## `z7_BranchConvSt_X86_Enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |
| `state` | `UInt32 *` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConvSt_X86_Enc ( Byte * data , SizeT size , UInt32 pc , UInt32 * state )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConvSt_X86_Enc(data := input_data; size := input_size; pc := input_pc; state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c9ce546919d813e"></a>
## `z7_BranchConv_ARM64_Dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_ARM64_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Dec(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2cf273a70493174"></a>
## `z7_BranchConv_ARM64_Enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_ARM64_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM64_Enc(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35bfc5d3cd7c5b31"></a>
## `z7_BranchConv_ARMT_Dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_ARMT_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Dec(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e5db40db9c4326a"></a>
## `z7_BranchConv_ARMT_Enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_ARMT_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARMT_Enc(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eef83e40d737c30b"></a>
## `z7_BranchConv_ARM_Dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_ARM_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Dec(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6af1ada2d827e494"></a>
## `z7_BranchConv_ARM_Enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_ARM_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_ARM_Enc(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83b03597fad83491"></a>
## `z7_BranchConv_IA64_Dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_IA64_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Dec(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5f45196498a6485"></a>
## `z7_BranchConv_IA64_Enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_IA64_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_IA64_Enc(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18ed28288f3866e2"></a>
## `z7_BranchConv_PPC_Dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_PPC_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Dec(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28c433a141d7c620"></a>
## `z7_BranchConv_PPC_Enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_PPC_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_PPC_Enc(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc33850622dff097"></a>
## `z7_BranchConv_RISCV_Dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_RISCV_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Dec(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10658db91cc58661"></a>
## `z7_BranchConv_RISCV_Enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_RISCV_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_RISCV_Enc(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_faec3c867d44ea03"></a>
## `z7_BranchConv_SPARC_Dec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_SPARC_Dec ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Dec(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eaa9173fe6d60cde"></a>
## `z7_BranchConv_SPARC_Enc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `Byte *` | Параметр исходного C-объявления. |
| `size` | `SizeT` | Параметр исходного C-объявления. |
| `pc` | `UInt32` | Параметр исходного C-объявления. |

```c
Byte * z7_BranchConv_SPARC_Enc ( Byte * data , SizeT size , UInt32 pc )
```

**Native result:** `Byte *`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_BranchConv_SPARC_Enc(data := input_data; size := input_size; pc := input_pc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7286ebdd682fea0"></a>
## `z7_GetFunc_CrcUpdate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `algo` | `unsigned` | Параметр исходного C-объявления. |

```c
Z7_CRC_UPDATE_FUNC z7_GetFunc_CrcUpdate ( unsigned algo )
```

**Native result:** `Z7_CRC_UPDATE_FUNC`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_GetFunc_CrcUpdate(algo := input_algo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [7zCrc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c062609fa27ee2a7"></a>
## `z7_LargePage_Set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flags` | `UInt32` | Параметр исходного C-объявления. |
| `pageSize` | `size_t` | Параметр исходного C-объявления. |
| `threshold` | `size_t` | Параметр исходного C-объявления. |

```c
void z7_LargePage_Set ( UInt32 flags , size_t pageSize , size_t threshold )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_LargePage_Set(flags := input_flags; pageSize := input_pageSize; threshold := input_threshold)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [Alloc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af4a9199a63fb5ff"></a>
## `z7_SwapBytes2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `UInt16 *` | Параметр исходного C-объявления. |
| `numItems` | `size_t` | Параметр исходного C-объявления. |

```c
EXTERN_C_BEGIN void z7_SwapBytes2 ( UInt16 * data , size_t numItems )
```

SwapBytes.h — фильтр преобразования байтового обмена 2023-04-02 : Игорь Павлов: Public Domain

**Native result:** `EXTERN_C_BEGIN void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_SwapBytes2(data := input_data; numItems := input_numItems)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [SwapBytes.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L1) · [SwapBytes.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L11)


<a id="method-capi_5458b0869ad0b376"></a>
## `z7_SwapBytes4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `UInt32 *` | Параметр исходного C-объявления. |
| `numItems` | `size_t` | Параметр исходного C-объявления. |

```c
void z7_SwapBytes4 ( UInt32 * data , size_t numItems )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_SwapBytes4(data := input_data; numItems := input_numItems)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [SwapBytes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a9b04cfcbe9285d"></a>
## `z7_SwapBytesPrepare`

### Аргументы

Без аргументов.

```c
void z7_SwapBytesPrepare ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_SwapBytesPrepare()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [SwapBytes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19e9ddf857a22d2f"></a>
## `z7_sysctlbyname_Get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `bufSize` | `size_t *` | Параметр исходного C-объявления. |

```c
int z7_sysctlbyname_Get ( const char * name , void * buf , size_t * bufSize )
```

MY_HWCAP_CHECK_FUNC (SHA3)

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get(name := input_name; buf := input_buf; bufSize := input_bufSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [CpuArch.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L942) · [CpuArch.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L713)


<a id="method-capi_3108367a2ce8d9cc"></a>
## `z7_sysctlbyname_Get_UInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |
| `val` | `UInt32 *` | Параметр исходного C-объявления. |

```c
int z7_sysctlbyname_Get_UInt32 ( const char * name , UInt32 * val )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(name := input_name; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [CpuArch.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L714)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63c63ab0931369dd"></a>
## `z7_x86_cpuid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `UInt32 [ 4 ]` | Параметр исходного C-объявления. |
| `function` | `UInt32` | Параметр исходного C-объявления. |

```c
EXTERN_C_BEGIN void Z7_FASTCALL z7_x86_cpuid ( UInt32 a [ 4 ] , UInt32 function )
```

**Native result:** `EXTERN_C_BEGIN void Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_x86_cpuid(a := input_a; function := input_function)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [CpuArch.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L671)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca4d8666c20ba872"></a>
## `z7_x86_cpuid_GetMaxFunc`

### Аргументы

Без аргументов.

```c
UInt32 Z7_FASTCALL z7_x86_cpuid_GetMaxFunc ( void )
```

**Native result:** `UInt32 Z7_FASTCALL`.

**Форма вызова:**

```lm2
archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [CpuArch.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L672)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
