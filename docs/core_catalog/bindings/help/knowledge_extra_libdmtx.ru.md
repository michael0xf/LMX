# knowledge_extra:libdmtx — справка по методам

Закреплённая версия исходников: `0.7.9 snapshot`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_b9ab17455496c1f0"></a>
## `dmtxByteListBuild`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `storage` | `DmtxByte *` | Параметр исходного C-объявления. |
| `capacity` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxByteList dmtxByteListBuild ( DmtxByte * storage , int capacity )
```

dmtxbytelist.c

**Native result:** `DmtxByteList`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxByteListBuild(storage := input_storage; capacity := input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:647](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L647) · [dmtx.h:648](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L648)


<a id="method-capi_3e15c70ff2d76e68"></a>
## `dmtxByteListClear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `DmtxByteList *` | Параметр исходного C-объявления. |

```c
extern void dmtxByteListClear ( DmtxByteList * list )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxByteListClear(list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:650](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L650)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ed4ffd5c707fce5"></a>
## `dmtxByteListCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dst` | `DmtxByteList *` | Параметр исходного C-объявления. |
| `src` | `const DmtxByteList *` | Параметр исходного C-объявления. |
| `passFail` | `DmtxPassFail *` | Параметр исходного C-объявления. |

```c
extern void dmtxByteListCopy ( DmtxByteList * dst , const DmtxByteList * src , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxByteListCopy(dst := input_dst; src := input_src; passFail := input_passFail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:652](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L652)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be0ed761f58da80f"></a>
## `dmtxByteListHasCapacity`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `DmtxByteList *` | Параметр исходного C-объявления. |

```c
extern DmtxBoolean dmtxByteListHasCapacity ( DmtxByteList * list )
```

**Native result:** `DmtxBoolean`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxByteListHasCapacity(list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:651](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L651)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e7ebe8bdf05fd6e"></a>
## `dmtxByteListInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `DmtxByteList *` | Параметр исходного C-объявления. |
| `length` | `int` | Параметр исходного C-объявления. |
| `value` | `DmtxByte` | Параметр исходного C-объявления. |
| `passFail` | `DmtxPassFail *` | Параметр исходного C-объявления. |

```c
extern void dmtxByteListInit ( DmtxByteList * list , int length , DmtxByte value , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxByteListInit(list := input_list; length := input_length; value := input_value; passFail := input_passFail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:649](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L649)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6566c49f31763b6"></a>
## `dmtxByteListPop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `DmtxByteList *` | Параметр исходного C-объявления. |
| `passFail` | `DmtxPassFail *` | Параметр исходного C-объявления. |

```c
extern DmtxByte dmtxByteListPop ( DmtxByteList * list , DmtxPassFail * passFail )
```

**Native result:** `DmtxByte`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxByteListPop(list := input_list; passFail := input_passFail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:654](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L654)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae9ccc1d5c893b30"></a>
## `dmtxByteListPrint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `DmtxByteList *` | Параметр исходного C-объявления. |
| `prefix` | `char *` | Параметр исходного C-объявления. |

```c
extern void dmtxByteListPrint ( DmtxByteList * list , char * prefix )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxByteListPrint(list := input_list; prefix := input_prefix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:655](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L655)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92b20e13cda773b7"></a>
## `dmtxByteListPush`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `DmtxByteList *` | Параметр исходного C-объявления. |
| `value` | `DmtxByte` | Параметр исходного C-объявления. |
| `passFail` | `DmtxPassFail *` | Параметр исходного C-объявления. |

```c
extern void dmtxByteListPush ( DmtxByteList * list , DmtxByte value , DmtxPassFail * passFail )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxByteListPush(list := input_list; value := input_value; passFail := input_passFail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:653](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L653)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7225e271e8875c8"></a>
## `dmtxDecodeCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage *` | Параметр исходного C-объявления. |
| `scale` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxDecode * dmtxDecodeCreate ( DmtxImage * img , int scale )
```

dmtxdecode.c

Инициализировать структуру декодирования со значениями по умолчанию

**Результат:** Инициализированная структура DmtxDecode

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodeCreate(img := input_img; scale := input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxdecode.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L19) · [dmtx.h:570](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L570) · [dmtx.h:571](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L571)


<a id="method-capi_237c9a7a3cd8cfe4"></a>
## `dmtxDecodeCreateDiagnostic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | Параметр исходного C-объявления. |
| `totalBytes` | `int *` | Параметр исходного C-объявления. |
| `headerBytes` | `int *` | Параметр исходного C-объявления. |
| `style` | `int` | Параметр исходного C-объявления. |

```c
extern unsigned char * dmtxDecodeCreateDiagnostic ( DmtxDecode * dec , int * totalBytes , int * headerBytes , int style )
```

**Native result:** `unsigned char *`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(dec := input_dec; totalBytes := input_totalBytes; headerBytes := input_headerBytes; style := input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:580](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L580)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1c1dbd849b3b6ff"></a>
## `dmtxDecodeDestroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode * *` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxDecodeDestroy ( DmtxDecode * * dec )
```

Деинициализация структуры декодирования

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodeDestroy(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxdecode.c:67](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L67) · [dmtx.h:572](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L572)


<a id="method-capi_34ad71dea0863802"></a>
## `dmtxDecodeGetCache`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |

```c
extern unsigned char * dmtxDecodeGetCache ( DmtxDecode * dec , int x , int y )
```

Возвращает ххх

**Результат:** Масштабированное offset пикселей

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodeGetCache(dec := input_dec; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxdecode.c:197](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L197) · [dmtx.h:575](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L575)


<a id="method-capi_68c8e11bf2195c81"></a>
## `dmtxDecodeGetPixelValue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `value` | `int *` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxDecodeGetPixelValue ( DmtxDecode * dec , int x , int y , int channel , int * value )
```

**Native result:** `DmtxPassFail`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodeGetPixelValue(dec := input_dec; x := input_x; y := input_y; channel := input_channel; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:576](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L576)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13f85e5700306751"></a>
## `dmtxDecodeGetProp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | Параметр исходного C-объявления. |
| `prop` | `int` | Параметр исходного C-объявления. |

```c
extern int dmtxDecodeGetProp ( DmtxDecode * dec , int prop )
```

Получить свойство поведения декодирования

**Результат:** ценность

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodeGetProp(dec := input_dec; prop := input_prop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxdecode.c:152](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L152) · [dmtx.h:574](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L574)


<a id="method-capi_eda68b000bd64755"></a>
## `dmtxDecodeMatrixRegion`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | Параметр исходного C-объявления. |
| `reg` | `DmtxRegion *` | Параметр исходного C-объявления. |
| `fix` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxMessage * dmtxDecodeMatrixRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )
```

Преобразование подходящей области Data Matrix в декодированное сообщение.

**Результат:** Раскодированное сообщение

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodeMatrixRegion(dec := input_dec; reg := input_reg; fix := input_fix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxdecode.c:323](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L323) · [dmtx.h:577](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L577)


<a id="method-capi_1773d0f0bb1828b5"></a>
## `dmtxDecodeMosaicRegion`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | Параметр исходного C-объявления. |
| `reg` | `DmtxRegion *` | Параметр исходного C-объявления. |
| `fix` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxMessage * dmtxDecodeMosaicRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )
```

Преобразование подходящей области мозаики данных в декодированное сообщение.

**Результат:** Раскодированное сообщение

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodeMosaicRegion(dec := input_dec; reg := input_reg; fix := input_fix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxdecode.c:420](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L420) · [dmtx.h:579](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L579)


<a id="method-capi_50075891edf00b90"></a>
## `dmtxDecodePopulatedArray`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sizeIdx` | `int` | Параметр исходного C-объявления. |
| `msg` | `DmtxMessage *` | Параметр исходного C-объявления. |
| `fix` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxMessage * dmtxDecodePopulatedArray ( int sizeIdx , DmtxMessage * msg , int fix )
```

Удалена часть function dmtxDecodeMatrixRegion для анализа собственного array.

**Результат:** Декодированное сообщение (pointer msg) или NULL в случае сбоя.

Примечание. Вам следует повторно воздействовать на сообщение с результатом этого вызова, поскольку результат NULL означает, что сообщение освобождается и больше не должно использоваться.
пример: сообщение = dmtxDecodePopulatedArray (sizeidx, сообщение, исправление);

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodePopulatedArray(sizeIdx := input_sizeIdx; msg := input_msg; fix := input_fix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxdecode.c:371](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L371) · [dmtx.h:578](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L578)


<a id="method-capi_4f66f7892ad1395e"></a>
## `dmtxDecodeSetProp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | Параметр исходного C-объявления. |
| `prop` | `int` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxDecodeSetProp ( DmtxDecode * dec , int prop , int value )
```

Установить свойство поведения декодирования

**Результат:** DmtxPass | DmtxFail

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDecodeSetProp(dec := input_dec; prop := input_prop; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxdecode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxdecode.c#L88) · [dmtx.h:573](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L573)


<a id="method-capi_61cb6c7fffd4bddf"></a>
## `dmtxDistanceAlongRay2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `const DmtxRay2 *` | Параметр исходного C-объявления. |
| `q` | `const DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern double dmtxDistanceAlongRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDistanceAlongRay2(r := input_r; q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:620](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L620)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bf6be919f125d2d"></a>
## `dmtxDistanceFromRay2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `const DmtxRay2 *` | Параметр исходного C-объявления. |
| `q` | `const DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern double dmtxDistanceFromRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxDistanceFromRay2(r := input_r; q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:619](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L619)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_45263ec6cfa2e18e"></a>
## `dmtxEncodeCreate`

### Аргументы

Без аргументов.

```c
extern DmtxEncode * dmtxEncodeCreate ( void )
```

dmtxencode.c

Инициализировать структуру кодирования со значениями по умолчанию

**Результат:** Инициализированная структура DmtxEncode

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxEncodeCreate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dmtxencode.c:24](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L24) · [dmtx.h:558](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L558) · [dmtx.h:559](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L559)


<a id="method-capi_15a8f4fbedf8fb5c"></a>
## `dmtxEncodeDataMatrix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `DmtxEncode *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `s` | `unsigned char *` | Параметр исходного C-объявления. |
| `bReaderProgramming` | `DmtxBoolean` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxEncodeDataMatrix ( DmtxEncode * enc , int n , unsigned char * s , DmtxBoolean bReaderProgramming )
```

**Native result:** `DmtxPassFail`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMatrix(enc := input_enc; n := input_n; s := input_s; bReaderProgramming := input_bReaderProgramming)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:564](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L564)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_01b5a759f523a2c6"></a>
## `dmtxEncodeDataMosaic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `DmtxEncode *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `s` | `unsigned char *` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxEncodeDataMosaic ( DmtxEncode * enc , int n , unsigned char * s )
```

Преобразование сообщения в изображение мозаики данных

1) подсчитайте, сколько кодовых слов потребуется для кодирования всего этого 2) возьмите максимальное количество N количества кодовых слов, разделенное на 3
3) , используя минимальный размер символа, который может вместить N кодовых слов:
4) создайте несколько штрих-кодов с итерациями увеличения количества входных кодовых слов, пока не зайдете слишком далеко. 5) если кодовые слова остаются после заполнения штрих-кодов R, G и B, вернитесь к 3 и попробуйте использовать следующий больший размер 6) возьмите 3 разные созданные вами изображения и запишите новый штрих-код

**Результат:** DmtxPass | DmtxFail

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxEncodeDataMosaic(enc := input_enc; n := input_n; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxencode.c:263](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L263) · [dmtx.h:568](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L568)


<a id="method-capi_4aa440bacc989740"></a>
## `dmtxEncodeDestroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `DmtxEncode * *` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxEncodeDestroy ( DmtxEncode * * enc )
```

Деинициализация структуры кодирования

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxEncodeDestroy(enc := input_enc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxencode.c:61](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L61) · [dmtx.h:560](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L560)


<a id="method-capi_95e595b61076b3d5"></a>
## `dmtxEncodeGetProp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `DmtxEncode *` | Параметр исходного C-объявления. |
| `prop` | `int` | Параметр исходного C-объявления. |

```c
extern int dmtxEncodeGetProp ( DmtxEncode * enc , int prop )
```

Получить свойство поведения кодирования

**Результат:** ценность

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxEncodeGetProp(enc := input_enc; prop := input_prop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxencode.c:137](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L137) · [dmtx.h:562](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L562)


<a id="method-capi_488b76f6bd9ac52d"></a>
## `dmtxEncodeSetProp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `enc` | `DmtxEncode *` | Параметр исходного C-объявления. |
| `prop` | `int` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxEncodeSetProp ( DmtxEncode * enc , int prop , int value )
```

Установить свойство поведения кодирования

**Результат:** DmtxPass | DmtxFail

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxEncodeSetProp(enc := input_enc; prop := input_prop; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxencode.c:88](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxencode.c#L88) · [dmtx.h:561](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L561)


<a id="method-capi_1ae0e69ff7a5d2c0"></a>
## `dmtxGetBlockDataSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sizeIdx` | `int` | Параметр исходного C-объявления. |
| `blockIdx` | `int` | Параметр исходного C-объявления. |

```c
extern int dmtxGetBlockDataSize ( int sizeIdx , int blockIdx )
```

Получить размер данных для определенного размера символа и номера блока

**Результат:** Значение атрибута

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxGetBlockDataSize(sizeIdx := input_sizeIdx; blockIdx := input_blockIdx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxsymbol.c:141](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L141) · [dmtx.h:644](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L644)


<a id="method-capi_331e3a548b20198f"></a>
## `dmtxGetSymbolAttribute`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attribute` | `int` | Параметр исходного C-объявления. |
| `sizeIdx` | `int` | Параметр исходного C-объявления. |

```c
extern int dmtxGetSymbolAttribute ( int attribute , int sizeIdx )
```

Получить свойство на основе размера символа

**Результат:** Значение атрибута

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxGetSymbolAttribute(attribute := input_attribute; sizeIdx := input_sizeIdx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxsymbol.c:40](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L40) · [dmtx.h:643](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L643)


<a id="method-capi_42365e4ea50f203a"></a>
## `dmtxHasReaderProgramming`

### Аргументы

Без аргументов.

```c
extern DmtxBoolean dmtxHasReaderProgramming ( void )
```

**Native result:** `DmtxBoolean`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxHasReaderProgramming()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dmtx.h:658](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L658)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4f56e7c95ae3a32"></a>
## `dmtxImageContainsFloat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage *` | Параметр исходного C-объявления. |
| `x` | `double` | координировать |
| `y` | `double` | координировать |

```c
extern DmtxBoolean dmtxImageContainsFloat ( DmtxImage * img , double x , double y )
```

Проверьте, содержит ли изображение координату, выраженную в числах с плавающей запятой.

**Результат:** DmtxTrue | DmtxFalse

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageContainsFloat(img := input_img; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtximage.c:379](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L379) · [dmtx.h:606](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L606)


<a id="method-capi_d4821525b82c4228"></a>
## `dmtxImageContainsInt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage *` | Параметр исходного C-объявления. |
| `margin` | `int` | ширина |
| `x` | `int` | координировать |
| `y` | `int` | координировать |

```c
extern DmtxBoolean dmtxImageContainsInt ( DmtxImage * img , int margin , int x , int y )
```

Проверьте, содержит ли изображение координату, выраженную в integer.

**Результат:** DmtxTrue | DmtxFalse

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageContainsInt(img := input_img; margin := input_margin; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtximage.c:359](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L359) · [dmtx.h:605](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L605)


<a id="method-capi_947bfe090bc035c0"></a>
## `dmtxImageCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pxl` | `unsigned char *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `pack` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxImage * dmtxImageCreate ( unsigned char * pxl , int width , int height , int pack )
```

dmtximage.c

XXX

**Результат:** XXX

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageCreate(pxl := input_pxl; width := input_width; height := input_height; pack := input_pack)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtximage.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L57) · [dmtx.h:596](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L596) · [dmtx.h:597](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L597)


<a id="method-capi_b4b66f24e900201d"></a>
## `dmtxImageDestroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage * *` | pointer на местоположение изображения |

```c
extern DmtxPassFail dmtxImageDestroy ( DmtxImage * * img )
```

Бесплатная memory изображений libdmtx

**Результат:** DmtxFail | DmtxPass

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageDestroy(img := input_img)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtximage.c:145](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L145) · [dmtx.h:598](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L598)


<a id="method-capi_a5d2a99909236144"></a>
## `dmtxImageGetByteOffset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage *` | Параметр исходного C-объявления. |
| `x` | `int` | координировать |
| `y` | `int` | координировать |

```c
extern int dmtxImageGetByteOffset ( DmtxImage * img , int x , int y )
```

Возвращает offset пикселей для изображения

**Результат:** offset пикселей в byte

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageGetByteOffset(img := input_img; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtximage.c:247](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L247) · [dmtx.h:602](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L602)


<a id="method-capi_d9b8083b7747732c"></a>
## `dmtxImageGetPixelValue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `value` | `int *` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxImageGetPixelValue ( DmtxImage * img , int x , int y , int channel , int * value )
```

**Native result:** `DmtxPassFail`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageGetPixelValue(img := input_img; x := input_x; y := input_y; channel := input_channel; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:603](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L603)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dbf5a3fce9eee00e"></a>
## `dmtxImageGetProp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage *` | pointer на изображение |
| `prop` | `int` | Параметр исходного C-объявления. |

```c
extern int dmtxImageGetProp ( DmtxImage * img , int prop )
```

Получить ширину изображения

**Результат:** ширина изображения

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageGetProp(img := input_img; prop := input_prop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtximage.c:210](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L210) · [dmtx.h:601](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L601)


<a id="method-capi_9bc446ebcad97666"></a>
## `dmtxImageSetChannel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage *` | Параметр исходного C-объявления. |
| `channelStart` | `int` | Параметр исходного C-объявления. |
| `bitsPerChannel` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxImageSetChannel ( DmtxImage * img , int channelStart , int bitsPerChannel )
```

**Native result:** `DmtxPassFail`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageSetChannel(img := input_img; channelStart := input_channelStart; bitsPerChannel := input_bitsPerChannel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:599](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L599)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f573d7f515c0e254"></a>
## `dmtxImageSetPixelValue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `channel` | `int` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxImageSetPixelValue ( DmtxImage * img , int x , int y , int channel , int value )
```

**Native result:** `DmtxPassFail`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageSetPixelValue(img := input_img; x := input_x; y := input_y; channel := input_channel; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:604](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L604)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ca0dafc5897e3fe"></a>
## `dmtxImageSetProp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `img` | `DmtxImage *` | pointer на изображение |
| `prop` | `int` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxImageSetProp ( DmtxImage * img , int prop , int value )
```

Установить свойство изображения

**Результат:** ширина изображения

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxImageSetProp(img := input_img; prop := input_prop; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtximage.c:184](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtximage.c#L184) · [dmtx.h:600](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L600)


<a id="method-capi_c03cec2705390606"></a>
## `dmtxMatrix3Copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m0` | `DmtxMatrix3` | Копировать цель |
| `m1` | `DmtxMatrix3` | Копировать источник |

```c
extern void dmtxMatrix3Copy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

dmtxmatrix3.c

Копировать содержимое матрицы

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Copy(m0 := input_m0; m1 := input_m1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L17) · [dmtx.h:624](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L624) · [dmtx.h:625](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L625)


<a id="method-capi_63649bda649e8012"></a>
## `dmtxMatrix3Identity`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |

```c
extern void dmtxMatrix3Identity ( DmtxMatrix3 m )
```

Сгенерируйте матрицу преобразования идентичности

**Результат:** void

| 1  0  0 |
m = | 0  1  0 |
| 0  0  1 |

Transform "m" (ничего не меняет)
|\ (0,1)  x----o +--+ \ (0,1)  x----o
|    |     |     \ |    |
|    |     |     / |    |
+----* +--+ / +----* (0,0)     (1,0)      |/     (0,0)     (1,0)

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Identity(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:29](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L29) · [dmtx.h:626](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L626)


<a id="method-capi_15ca52e08d9342b7"></a>
## `dmtxMatrix3LineSkewSide`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Параметр исходного C-объявления. |
| `b0` | `double` | Параметр исходного C-объявления. |
| `b1` | `double` | Параметр исходного C-объявления. |
| `sz` | `double` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3LineSkewSide ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Создать преобразование перекоса боковой линии

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSide(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:223](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L223) · [dmtx.h:633](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L633)


<a id="method-capi_f0facdc64d9636b2"></a>
## `dmtxMatrix3LineSkewSideInv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Параметр исходного C-объявления. |
| `b0` | `double` | Параметр исходного C-объявления. |
| `b1` | `double` | Параметр исходного C-объявления. |
| `sz` | `double` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3LineSkewSideInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Создать преобразование перекоса боковой линии (обратное)

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:242](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L242) · [dmtx.h:634](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L634)


<a id="method-capi_d513c255d4a820c9"></a>
## `dmtxMatrix3LineSkewTop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Параметр исходного C-объявления. |
| `b0` | `double` | Параметр исходного C-объявления. |
| `b1` | `double` | Параметр исходного C-объявления. |
| `sz` | `double` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3LineSkewTop ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Создать преобразование перекоса верхней линии

**Результат:** void

| b1/b0 0 (b1-b0)/(sz*b0) |
м = |   0 sz/b0 0        |
|   0      0           1        |

(sz,b1) o /|    Преобразование "m"
/ |
/  |        +--+
/   |        |  |
(0,b0) x |        |  |
|    |      +-+ +-+ (0,sz) +----+ \ / (0,sz) x----o
|    |        \ / |    |
|    |         \/ |    |
+----+ +----+ (0,0)    (sz,0)                (0,0)    (sz,0)

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTop(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:167](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L167) · [dmtx.h:631](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L631)


<a id="method-capi_dfe68026b2ed4295"></a>
## `dmtxMatrix3LineSkewTopInv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Параметр исходного C-объявления. |
| `b0` | `double` | Параметр исходного C-объявления. |
| `b1` | `double` | Параметр исходного C-объявления. |
| `sz` | `double` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3LineSkewTopInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )
```

Создать преобразование перекоса верхней строки (обратное)

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(m := input_m; b0 := input_b0; b1 := input_b1; sz := input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:204](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L204) · [dmtx.h:632](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L632)


<a id="method-capi_3af9503dcb229e93"></a>
## `dmtxMatrix3Multiply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mOut` | `DmtxMatrix3` | Параметр исходного C-объявления. |
| `m0` | `DmtxMatrix3` | Параметр исходного C-объявления. |
| `m1` | `DmtxMatrix3` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3Multiply ( DmtxMatrix3 mOut , DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

Умножьте две матрицы, чтобы создать третью

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Multiply(mOut := input_mOut; m0 := input_m0; m1 := input_m1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:261](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L261) · [dmtx.h:635](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L635)


<a id="method-capi_ee11bca1f4f5cc1b"></a>
## `dmtxMatrix3MultiplyBy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m0` | `DmtxMatrix3` | Параметр исходного C-объявления. |
| `m1` | `DmtxMatrix3` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3MultiplyBy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )
```

Умножьте две матрицы на месте

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3MultiplyBy(m0 := input_m0; m1 := input_m1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:285](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L285) · [dmtx.h:636](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L636)


<a id="method-capi_a127f70923637aac"></a>
## `dmtxMatrix3Print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3Print ( DmtxMatrix3 m )
```

Распечатать содержимое матрицы в STDOUT

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Print(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:343](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L343) · [dmtx.h:639](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L639)


<a id="method-capi_75bcf077e25771d9"></a>
## `dmtxMatrix3Rotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `angle` | `double` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3Rotate ( DmtxMatrix3 m , double angle )
```

Создать преобразование поворота

**Результат:** void

|  потому что(а) грех(а) 0 |
м = | -sin(a) cos(a) 0 |
|  0       0       1 |
o Преобразование "m" / ` ___ / ` (0,1)  x----o |/ \ x * (cos(a),sin(a))
|    |      '-- |       ` /
|    |        ___/ ` / a +----* `+ - - - - - - (0,0)     (1,0)                     (0,0)

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Rotate(m := input_m; angle := input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:85](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L85) · [dmtx.h:628](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L628)


<a id="method-capi_43c2b81dd4cc312e"></a>
## `dmtxMatrix3Scale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `sx` | `double` | Параметр исходного C-объявления. |
| `sy` | `double` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3Scale ( DmtxMatrix3 m , double sx , double sy )
```

Сгенерируйте матрицу преобразования масштаба

**Результат:** void

| сх 0  0 |
m = | 0 sy 0 |
| 0  0  1 |

Transform "m"
_____     (0,sy) x-------o (sx,sy) \ |             |       |
(0,1)  x----o / | (0,1)  +----+  |
|    |      /  /\| | | |
|    |      \ / |    |  |
+----* ` +----+--* (0,0)     (1,0)                (0,0)            (sx,0)

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Scale(m := input_m; sx := input_sx; sy := input_sy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:119](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L119) · [dmtx.h:629](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L629)


<a id="method-capi_68ed74521f21ea13"></a>
## `dmtxMatrix3Shear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `shx` | `double` | Параметр исходного C-объявления. |
| `shy` | `double` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3Shear ( DmtxMatrix3 m , double shx , double shy )
```

Сгенерируйте матрицу преобразования сдвига

**Результат:** void

| 0    застенчивый 0 |
м = | шх 0    0 |
| 0    0    1 |

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Shear(m := input_m; shx := input_shx; shy := input_shy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:148](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L148) · [dmtx.h:630](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L630)


<a id="method-capi_36d1c3c63166b090"></a>
## `dmtxMatrix3Translate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `DmtxMatrix3` | Сгенерированная матрица |
| `tx` | `double` | Параметр исходного C-объявления. |
| `ty` | `double` | Параметр исходного C-объявления. |

```c
extern void dmtxMatrix3Translate ( DmtxMatrix3 m , double tx , double ty )
```

Сгенерируйте матрицу преобразования перевода

**Результат:** void

| 1  0  0 |
m = | 0  1  0 |
| tx ty 1 |

Преобразование "m"
_____    (tx,1+ty) x----o (1+tx,1+ty) \ |               |    |
(0,1)  x----o / | (0,1)  +-|--+ |
|    |      /  /\| | +----* (1+tx,ty)
|    |      \ / |    |
+----* ` +----+ (0,0)     (1,0)                (0,0)     (1,0)

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3Translate(m := input_m; tx := input_tx; ty := input_ty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L57) · [dmtx.h:627](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L627)


<a id="method-capi_74bde690f89d3b5b"></a>
## `dmtxMatrix3VMultiply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vOut` | `DmtxVector2 *` | Вектор (выход) |
| `vIn` | `DmtxVector2 *` | Вектор (вход) |
| `m` | `DmtxMatrix3` | Матрица, которую нужно умножить |

```c
extern int dmtxMatrix3VMultiply ( DmtxVector2 * vOut , DmtxVector2 * vIn , DmtxMatrix3 m )
```

Умножьте вектор и матрицу

**Результат:** DmtxPass | DmtxFail

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiply(vOut := input_vOut; vIn := input_vIn; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:300](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L300) · [dmtx.h:637](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L637)


<a id="method-capi_f8603487c9610a5b"></a>
## `dmtxMatrix3VMultiplyBy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `DmtxVector2 *` | Вектор (вход и выход) |
| `m` | `DmtxMatrix3` | Матрица, которую нужно умножить |

```c
extern int dmtxMatrix3VMultiplyBy ( DmtxVector2 * v , DmtxMatrix3 m )
```

Умножьте вектор и матрицу на месте

**Результат:** DmtxPass | DmtxFail

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(v := input_v; m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmatrix3.c:325](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmatrix3.c#L325) · [dmtx.h:638](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L638)


<a id="method-capi_c93e7f2e99869a44"></a>
## `dmtxMessageCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sizeIdx` | `int` | Параметр исходного C-объявления. |
| `symbolFormat` | `int` | DmtxFormatMatrix \| DmtxFormatMosaic |

```c
extern DmtxMessage * dmtxMessageCreate ( int sizeIdx , int symbolFormat )
```

dmtxmessage.c

Выделить memory для сообщения

**Результат:** Адрес выделенной memory

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMessageCreate(sizeIdx := input_sizeIdx; symbolFormat := input_symbolFormat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmessage.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L17) · [dmtx.h:592](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L592) · [dmtx.h:593](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L593)


<a id="method-capi_927a26ee470651e3"></a>
## `dmtxMessageDestroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `msg` | `DmtxMessage * *` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxMessageDestroy ( DmtxMessage * * msg )
```

Свободная memory, ранее выделенная для сообщения

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxMessageDestroy(msg := input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxmessage.c:75](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxmessage.c#L75) · [dmtx.h:594](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L594)


<a id="method-capi_9606d7e6aba6cb83"></a>
## `dmtxPointAlongRay2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `point` | `DmtxVector2 *` | Параметр исходного C-объявления. |
| `r` | `const DmtxRay2 *` | Параметр исходного C-объявления. |
| `t` | `double` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxPointAlongRay2 ( DmtxVector2 * point , const DmtxRay2 * r , double t )
```

**Native result:** `DmtxPassFail`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxPointAlongRay2(point := input_point; r := input_r; t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:622](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L622)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4a228293a0a310b"></a>
## `dmtxRay2Intersect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `point` | `DmtxVector2 *` | Параметр исходного C-объявления. |
| `p0` | `const DmtxRay2 *` | Параметр исходного C-объявления. |
| `p1` | `const DmtxRay2 *` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxRay2Intersect ( DmtxVector2 * point , const DmtxRay2 * p0 , const DmtxRay2 * p1 )
```

**Native result:** `DmtxPassFail`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxRay2Intersect(point := input_point; p0 := input_p0; p1 := input_p1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:621](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L621)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4855e518f2adc86"></a>
## `dmtxRegionCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reg` | `DmtxRegion *` | Параметр исходного C-объявления. |

```c
extern DmtxRegion * dmtxRegionCreate ( DmtxRegion * reg )
```

dmtxregion.c

Создать копию существующей структуры региона

**Результат:** Инициализированная структура DmtxRegion

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxRegionCreate(reg := input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxregion.c:20](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L20) · [dmtx.h:582](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L582) · [dmtx.h:583](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L583)


<a id="method-capi_447baded7695bb22"></a>
## `dmtxRegionDestroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reg` | `DmtxRegion * *` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxRegionDestroy ( DmtxRegion * * reg )
```

Уничтожить структуру региона

**Результат:** void

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxRegionDestroy(reg := input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxregion.c:39](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L39) · [dmtx.h:584](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L584)


<a id="method-capi_ef01c140b85f1eb8"></a>
## `dmtxRegionFindNext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | pointer на информационную структуру DmtxDecode |
| `timeout` | `DmtxTime *` | pointer на время timeout (NULL, если нет) |

```c
extern DmtxRegion * dmtxRegionFindNext ( DmtxDecode * dec , DmtxTime * timeout )
```

Найти следующий регион штрих-кода

**Результат:** Обнаруженный регион (если найден)

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxRegionFindNext(dec := input_dec; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxregion.c:57](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L57) · [dmtx.h:585](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L585)


<a id="method-capi_259cd10453e5291b"></a>
## `dmtxRegionFindNextDeterministic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | pointer на информационную структуру DmtxDecode |
| `constraint` | `DmtxScanConstraint *` | pointer на ограничение (NULL, если ограничений нет). Ограничение — это structure ввода/вывода. Лимиты будут рассматриваться самостоятельно. Установите значение ноль/ноль, чтобы указать отсутствие ограничений. Фактическое время выполнения и итерации, а также причина завершения будут заполнены при возврате, если ограничение не равно нулю. |

```c
extern DmtxRegion * dmtxRegionFindNextDeterministic ( DmtxDecode * dec , DmtxScanConstraint * constraint )
```

Найти следующий регион штрих-кода

**Результат:** Обнаруженный регион (если найден)

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxRegionFindNextDeterministic(dec := input_dec; constraint := input_constraint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxregion.c:81](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L81) · [dmtx.h:586](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L586)


<a id="method-capi_a9b465d6566b0973"></a>
## `dmtxRegionScanPixel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | pointer на информационную структуру DmtxDecode |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |

```c
extern DmtxRegion * dmtxRegionScanPixel ( DmtxDecode * dec , int x , int y )
```

Сканируйте отдельный пиксель на наличие края штрих-кода

**Результат:** Обнаруженный регион (если есть)

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxRegionScanPixel(dec := input_dec; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxregion.c:140](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxregion.c#L140) · [dmtx.h:587](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L587)


<a id="method-capi_a703e3047da0d579"></a>
## `dmtxRegionUpdateCorners`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | Параметр исходного C-объявления. |
| `reg` | `DmtxRegion *` | Параметр исходного C-объявления. |
| `p00` | `DmtxVector2` | Параметр исходного C-объявления. |
| `p10` | `DmtxVector2` | Параметр исходного C-объявления. |
| `p11` | `DmtxVector2` | Параметр исходного C-объявления. |
| `p01` | `DmtxVector2` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxRegionUpdateCorners ( DmtxDecode * dec , DmtxRegion * reg , DmtxVector2 p00 , DmtxVector2 p10 , DmtxVector2 p11 , DmtxVector2 p01 )
```

**Native result:** `DmtxPassFail`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateCorners(dec := input_dec; reg := input_reg; p00 := input_p00; p10 := input_p10; p11 := input_p11; p01 := input_p01)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:588](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L588)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e00a28cafb3bb6ef"></a>
## `dmtxRegionUpdateXfrms`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `DmtxDecode *` | Параметр исходного C-объявления. |
| `reg` | `DmtxRegion *` | Параметр исходного C-объявления. |

```c
extern DmtxPassFail dmtxRegionUpdateXfrms ( DmtxDecode * dec , DmtxRegion * reg )
```

**Native result:** `DmtxPassFail`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxRegionUpdateXfrms(dec := input_dec; reg := input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:590](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L590)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c04bec1efa55465d"></a>
## `dmtxSymbolModuleStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mapping` | `DmtxMessage *` | Параметр исходного C-объявления. |
| `sizeIdx` | `int` | Параметр исходного C-объявления. |
| `row` | `int` | Параметр исходного C-объявления. |
| `col` | `int` | Параметр исходного C-объявления. |

```c
extern int dmtxSymbolModuleStatus ( DmtxMessage * mapping , int sizeIdx , int row , int col )
```

dmtxsymbol.c

получает строку символа и столбец и возвращает статус. DmtxModuleOn / !DmtxModuleOn (DmtxModuleOff) DmtxModuleAssigned DmtxModuleVisited DmtxModuleData / !DmtxModuleData (DmtxModuleAlignment) строка и столбец выражаются в координатах символа, поэтому (0,0)  — пересечение "L"

**Native result:** `int`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxSymbolModuleStatus(mapping := input_mapping; sizeIdx := input_sizeIdx; row := input_row; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxplacemod.c:17](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxplacemod.c#L17) · [dmtx.h:641](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L641) · [dmtx.h:642](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L642)


<a id="method-capi_47222952ff8675e3"></a>
## `dmtxTimeAdd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `DmtxTime` | Параметр исходного C-объявления. |
| `msec` | `long` | Параметр исходного C-объявления. |

```c
extern DmtxTime dmtxTimeAdd ( DmtxTime t , long msec )
```

Добавьте миллисекунды ко времени t

**Результат:** Скорректированное время

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxTimeAdd(t := input_t; msec := input_msec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxtime.c:102](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L102) · [dmtx.h:555](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L555)


<a id="method-capi_349fde8f40c73756"></a>
## `dmtxTimeExceeded`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `timeout` | `DmtxTime` | Параметр исходного C-объявления. |

```c
extern int dmtxTimeExceeded ( DmtxTime timeout )
```

Определить, превышен ли полученный timeout

**Результат:** 1 (правда) | 0 (ложь)

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxTimeExceeded(timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxtime.c:132](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxtime.c#L132) · [dmtx.h:556](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L556)


<a id="method-capi_df5e28a86cfddacc"></a>
## `dmtxTimeNow`

### Аргументы

Без аргументов.

```c
extern DmtxTime dmtxTimeNow ( void )
```

dmtxtime.c

**Native result:** `DmtxTime`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxTimeNow()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dmtx.h:553](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L553) · [dmtx.h:554](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L554)


<a id="method-capi_452f2bfc5acdc409"></a>
## `dmtxVector2Add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vOut` | `DmtxVector2 *` | Параметр исходного C-объявления. |
| `v1` | `const DmtxVector2 *` | Параметр исходного C-объявления. |
| `v2` | `const DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern DmtxVector2 * dmtxVector2Add ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2Add(vOut := input_vOut; v1 := input_v1; v2 := input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:610](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L610)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91c7ef2a7ef6cfcf"></a>
## `dmtxVector2AddTo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v1` | `DmtxVector2 *` | Параметр исходного C-объявления. |
| `v2` | `const DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern DmtxVector2 * dmtxVector2AddTo ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

dmtxvector2.c

**Native result:** `DmtxVector2 *`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2AddTo(v1 := input_v1; v2 := input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:608](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L608) · [dmtx.h:609](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L609)


<a id="method-capi_c7c79190f6c24956"></a>
## `dmtxVector2Cross`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v1` | `const DmtxVector2 *` | Параметр исходного C-объявления. |
| `v2` | `const DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern double dmtxVector2Cross ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2Cross(v1 := input_v1; v2 := input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:615](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L615)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bf5c967c78049b2"></a>
## `dmtxVector2Dot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v1` | `const DmtxVector2 *` | Параметр исходного C-объявления. |
| `v2` | `const DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern double dmtxVector2Dot ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2Dot(v1 := input_v1; v2 := input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:617](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L617)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ce0865f63ab68ef"></a>
## `dmtxVector2Mag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `const DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern double dmtxVector2Mag ( const DmtxVector2 * v )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2Mag(v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:618](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L618)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9dba7c51be2d0216"></a>
## `dmtxVector2Norm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern double dmtxVector2Norm ( DmtxVector2 * v )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2Norm(v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:616](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L616)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_665ebd17ac428e67"></a>
## `dmtxVector2Scale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vOut` | `DmtxVector2 *` | Параметр исходного C-объявления. |
| `v` | `const DmtxVector2 *` | Параметр исходного C-объявления. |
| `s` | `double` | Параметр исходного C-объявления. |

```c
extern DmtxVector2 * dmtxVector2Scale ( DmtxVector2 * vOut , const DmtxVector2 * v , double s )
```

**Native result:** `DmtxVector2 *`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2Scale(vOut := input_vOut; v := input_v; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:614](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L614)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11042d47fc00b341"></a>
## `dmtxVector2ScaleBy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v` | `DmtxVector2 *` | Параметр исходного C-объявления. |
| `s` | `double` | Параметр исходного C-объявления. |

```c
extern DmtxVector2 * dmtxVector2ScaleBy ( DmtxVector2 * v , double s )
```

**Native result:** `DmtxVector2 *`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2ScaleBy(v := input_v; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:613](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L613)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_695b6186a4d543bb"></a>
## `dmtxVector2Sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vOut` | `DmtxVector2 *` | Параметр исходного C-объявления. |
| `v1` | `const DmtxVector2 *` | Параметр исходного C-объявления. |
| `v2` | `const DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern DmtxVector2 * dmtxVector2Sub ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2Sub(vOut := input_vOut; v1 := input_v1; v2 := input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:612](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L612)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f50f96545e23eaa0"></a>
## `dmtxVector2SubFrom`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `v1` | `DmtxVector2 *` | Параметр исходного C-объявления. |
| `v2` | `const DmtxVector2 *` | Параметр исходного C-объявления. |

```c
extern DmtxVector2 * dmtxVector2SubFrom ( DmtxVector2 * v1 , const DmtxVector2 * v2 )
```

**Native result:** `DmtxVector2 *`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVector2SubFrom(v1 := input_v1; v2 := input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtx.h:611](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L611)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55b1ffb777e83f32"></a>
## `dmtxVersion`

### Аргументы

Без аргументов.

```c
extern char * dmtxVersion ( void )
```

Используйте #include, чтобы объединить отдельные исходные файлы .c в один объединенный файл во время предварительной обработки. Это позволяет организовать проект в файлах с одинаковой функциональностью, сохраняя при этом чистое namespace. В частности, внутренние function могут быть статическими без потери возможности доступа к ним "externally" из других исходных файлов в этом списке.

**Native result:** `char *`.

**Форма вызова:**

```lm2
image\barcode\libdmtx\dmtxVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dmtx.c:55](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.c#L55) · [dmtx.h:657](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L657)


<a id="method-capi_b51ca44463021d88"></a>
## `getSizeIdxFromSymbolDimension`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rows` | `int` | Параметр исходного C-объявления. |
| `cols` | `int` | Параметр исходного C-объявления. |

```c
extern int getSizeIdxFromSymbolDimension ( int rows , int cols )
```

Получить index символа из строк и столбцов

**Результат:** Значение sizeIdx

**Форма вызова:**

```lm2
image\barcode\libdmtx\getSizeIdxFromSymbolDimension(rows := input_rows; cols := input_cols)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dmtxsymbol.c:19](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtxsymbol.c#L19) · [dmtx.h:645](https://github.com/dmtx/libdmtx/blob/55720382c55ebe0f6d5a2dacb31ab0faa94c1acc/dmtx.h#L645)
