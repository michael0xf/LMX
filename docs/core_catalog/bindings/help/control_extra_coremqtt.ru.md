# control_extra:coremqtt — справка по методам

Закреплённая версия исходников: `5.0.2`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_9590823e0c0b715a"></a>
## `MQTTPropAdd_AuthData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `authData` | `const_char_ptr` | [in] Pointer на authentication data. |
| `authDataLength` | `size_t` | [in] Длина authentication data; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_AuthData ( MQTTPropBuilder_t * pPropertyBuilder , const char * authData , size_t authDataLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_authdata]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_AuthData`](../net.lm2#L28033):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthData(input_pPropertyBuilder input_authData input_authDataLength input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-941)

Источник: [core_mqtt_serializer.h:2274](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2274) · [core_mqtt_serializer.h:2275](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2275) · [core_mqtt_serializer.h:2263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2263) · [core_mqtt_serializer.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2264) · [core_mqtt_serializer.h:2265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2265) · [core_mqtt_serializer.h:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2262)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_AuthData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2275)


<a id="method-capi_d36690a449e2d66d"></a>
## `MQTTPropAdd_AuthMethod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `authMethod` | `const_char_ptr` | [in] Pointer на authentication method string. |
| `authMethodLength` | `size_t` | [in] Длина authentication method string; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_AuthMethod ( MQTTPropBuilder_t * pPropertyBuilder , const char * authMethod , size_t authMethodLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_authmethod]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_AuthMethod`](../net.lm2#L28050):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthMethod(input_pPropertyBuilder input_authMethod input_authMethodLength input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-913)

Источник: [core_mqtt_serializer.h:2250](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2250) · [core_mqtt_serializer.h:2251](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2251) · [core_mqtt_serializer.h:2239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2239) · [core_mqtt_serializer.h:2240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2240) · [core_mqtt_serializer.h:2241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2241) · [core_mqtt_serializer.h:2238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2238)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_AuthMethod](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2251)


<a id="method-capi_2a3ca48202837f0b"></a>
## `MQTTPropAdd_ContentType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `contentType` | `const_char_ptr` | [in] Pointer на content type string. |
| `contentTypeLength` | `size_t` | [in] Длина content type string; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ContentType ( MQTTPropBuilder_t * pPropertyBuilder , const char * contentType , size_t contentTypeLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_contenttype]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_ContentType`](../net.lm2#L28067):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ContentType(input_pPropertyBuilder input_contentType input_contentTypeLength input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1126)

Источник: [core_mqtt_serializer.h:2433](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2433) · [core_mqtt_serializer.h:2434](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2434) · [core_mqtt_serializer.h:2422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2422) · [core_mqtt_serializer.h:2423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2423) · [core_mqtt_serializer.h:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2424) · [core_mqtt_serializer.h:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_ContentType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2434)


<a id="method-capi_d743d891e5e74115"></a>
## `MQTTPropAdd_CorrelationData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `pCorrelationData` | `const_void_ptr` | [in] Pointer на correlation data. |
| `correlationLength` | `size_t` | [in] Длина correlation data; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_CorrelationData ( MQTTPropBuilder_t * pPropertyBuilder , const void * pCorrelationData , size_t correlationLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_correlationdata]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_CorrelationData`](../net.lm2#L28119):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_CorrelationData(input_pPropertyBuilder input_pCorrelationData input_correlationLength input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1098)

Источник: [core_mqtt_serializer.h:2409](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2409) · [core_mqtt_serializer.h:2410](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2410) · [core_mqtt_serializer.h:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2399) · [core_mqtt_serializer.h:2398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2398) · [core_mqtt_serializer.h:2400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2400) · [core_mqtt_serializer.h:2397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2397)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_CorrelationData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2410)


<a id="method-capi_8ff26d4df14604b6"></a>
## `MQTTPropAdd_MaxPacketSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, принимаемый client. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_MaxPacketSize ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t maxPacketSize , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_maxpacketsize]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_MaxPacketSize`](../net.lm2#L28260):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(input_pPropertyBuilder input_maxPacketSize input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-844)

Источник: [core_mqtt_serializer.h:2161](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2161) · [core_mqtt_serializer.h:2162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2162) · [core_mqtt_serializer.h:2151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2151) · [core_mqtt_serializer.h:2152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2152) · [core_mqtt_serializer.h:2150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_MaxPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2162)


<a id="method-capi_2c930bdfdfc96837"></a>
## `MQTTPropAdd_MessageExpiry`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `messageExpiry` | `uint32_t` | [in] Message Expiry Interval, в секундах. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_MessageExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t messageExpiry , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_messageexpiry]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_MessageExpiry`](../net.lm2#L28275):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MessageExpiry(input_pPropertyBuilder input_messageExpiry input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1004)

Источник: [core_mqtt_serializer.h:2319](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2319) · [core_mqtt_serializer.h:2320](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2320) · [core_mqtt_serializer.h:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2309) · [core_mqtt_serializer.h:2310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2310) · [core_mqtt_serializer.h:2308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2308)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_MessageExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2320)


<a id="method-capi_b7dfa846bf6e3535"></a>
## `MQTTPropAdd_PayloadFormat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `payloadFormat` | `native_bool` | [in] Boolean, задающий payload format (true для UTF-8, false для bytes без указанного format). |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_PayloadFormat ( MQTTPropBuilder_t * pPropertyBuilder , bool payloadFormat , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_payloadformat]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_PayloadFormat`](../net.lm2#L28136):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_PayloadFormat(input_pPropertyBuilder input_payloadFormat input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-989)

Источник: [core_mqtt_serializer.h:2297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2297) · [core_mqtt_serializer.h:2298](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2298) · [core_mqtt_serializer.h:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2288) · [core_mqtt_serializer.h:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2286) · [core_mqtt_serializer.h:2287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2287)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_PayloadFormat](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2298)


<a id="method-capi_a6358408d2ebaee5"></a>
## `MQTTPropAdd_ReasonString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `pReasonString` | `const_char_ptr` | [in] Pointer на reason string. |
| `reasonStringLength` | `size_t` | [in] Длина reason string; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ReasonString ( MQTTPropBuilder_t * pPropertyBuilder , const char * pReasonString , size_t reasonStringLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_reasonstring]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_ReasonString`](../net.lm2#L28084):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReasonString(input_pPropertyBuilder input_pReasonString input_reasonStringLength input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1154)

Источник: [core_mqtt_serializer.h:2457](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2457) · [core_mqtt_serializer.h:2458](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2458) · [core_mqtt_serializer.h:2448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2448) · [core_mqtt_serializer.h:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2445) · [core_mqtt_serializer.h:2446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2446) · [core_mqtt_serializer.h:2447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2447)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_ReasonString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2458)


<a id="method-capi_2f2fc5cf39ceddfb"></a>
## `MQTTPropAdd_ReceiveMax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `receiveMax` | `uint16_t` | [in] Максимальное число QoS 1 и QoS 2 messages, допускаемых к одновременному приёму. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ReceiveMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t receiveMax , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_receivemax]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_ReceiveMax`](../net.lm2#L28214):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReceiveMax(input_pPropertyBuilder input_receiveMax input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-819)

Источник: [core_mqtt_serializer.h:2139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2139) · [core_mqtt_serializer.h:2140](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2140) · [core_mqtt_serializer.h:2130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2130) · [core_mqtt_serializer.h:2127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2127) · [core_mqtt_serializer.h:2128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2128)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_ReceiveMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2140)


<a id="method-capi_b537bf9daa59358a"></a>
## `MQTTPropAdd_RequestProbInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `requestProblemInfo` | `native_bool` | [in] Boolean, указывающий, запрашивается ли problem information. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_RequestProbInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestProblemInfo , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_requestprobinfo]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_RequestProbInfo`](../net.lm2#L28151):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestProbInfo(input_pPropertyBuilder input_requestProblemInfo input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-898)

Источник: [core_mqtt_serializer.h:2227](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2227) · [core_mqtt_serializer.h:2228](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2228) · [core_mqtt_serializer.h:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2218) · [core_mqtt_serializer.h:2216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2216) · [core_mqtt_serializer.h:2217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2217)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_RequestProbInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2228)


<a id="method-capi_0e6d8357c5b44597"></a>
## `MQTTPropAdd_RequestRespInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `requestResponseInfo` | `native_bool` | [in] Boolean, указывающий, запрашивается ли response information. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_RequestRespInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestResponseInfo , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_requestrespinfo]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_RequestRespInfo`](../net.lm2#L28166):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestRespInfo(input_pPropertyBuilder input_requestResponseInfo input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-883)

Источник: [core_mqtt_serializer.h:2205](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2205) · [core_mqtt_serializer.h:2206](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2206) · [core_mqtt_serializer.h:2196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2196) · [core_mqtt_serializer.h:2194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2194) · [core_mqtt_serializer.h:2195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2195)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_RequestRespInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2206)


<a id="method-capi_62aad1d266c3c4bf"></a>
## `MQTTPropAdd_ResponseTopic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `responseTopic` | `const_char_ptr` | [in] Pointer на response topic string. |
| `responseTopicLength` | `size_t` | [in] Длина response topic string; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ResponseTopic ( MQTTPropBuilder_t * pPropertyBuilder , const char * responseTopic , size_t responseTopicLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_responsetopic]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_ResponseTopic`](../net.lm2#L28101):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ResponseTopic(input_pPropertyBuilder input_responseTopic input_responseTopicLength input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1055)

Источник: [core_mqtt_serializer.h:2386](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2386) · [core_mqtt_serializer.h:2387](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2387) · [core_mqtt_serializer.h:2377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2377) · [core_mqtt_serializer.h:2374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2374) · [core_mqtt_serializer.h:2375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2375) · [core_mqtt_serializer.h:2376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2376)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_ResponseTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2387)


<a id="method-capi_020adaadf5d8cbec"></a>
## `MQTTPropAdd_SessionExpiry`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `sessionExpiry` | `uint32_t` | [in] Session Expiry Interval, в секундах. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type для проверки; NULL отключает проверку packet type. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_SessionExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t sessionExpiry , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_sessionexpiry]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_SessionExpiry`](../net.lm2#L28290):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SessionExpiry(input_pPropertyBuilder input_sessionExpiry input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-805)

Источник: [core_mqtt_serializer.h:2116](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2116) · [core_mqtt_serializer.h:2117](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2117) · [core_mqtt_serializer.h:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2108) · [core_mqtt_serializer.h:2106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2106) · [core_mqtt_serializer.h:2107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2107)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_SessionExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2117)


<a id="method-capi_f2eeb239943134d3"></a>
## `MQTTPropAdd_SubscriptionId`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на property builder, в который добавляется Subscription Identifier; NULL не допускается. |
| `subscriptionId` | `uint32_t` | [in] Добавляемое значение Subscription Identifier; должно быть больше 0. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_SubscriptionId ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t subscriptionId , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_subscriptionid]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_SubscriptionId`](../net.lm2#L28306):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SubscriptionId(input_pPropertyBuilder input_subscriptionId input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-615)

Источник: [core_mqtt_serializer.h:2073](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2073) · [core_mqtt_serializer.h:2074](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2074) · [core_mqtt_serializer.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2043) · [core_mqtt_serializer.h:2038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2038) · [core_mqtt_serializer.h:2041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2041)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_SubscriptionId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2074)


<a id="method-capi_ad3351b550a5c591"></a>
## `MQTTPropAdd_TopicAlias`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `topicAlias` | `uint16_t` | [in] Значение topic alias. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_TopicAlias ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAlias , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_topicalias]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_TopicAlias`](../net.lm2#L28244):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAlias(input_pPropertyBuilder input_topicAlias input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1030)

Источник: [core_mqtt_serializer.h:2363](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2363) · [core_mqtt_serializer.h:2364](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2364) · [core_mqtt_serializer.h:2354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2354) · [core_mqtt_serializer.h:2352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2352) · [core_mqtt_serializer.h:2353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_TopicAlias](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2364)


<a id="method-capi_c776ab01a844035e"></a>
## `MQTTPropAdd_TopicAliasMax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `topicAliasMax` | `uint16_t` | [in] Максимальное значение topic alias, принимаемое client. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_TopicAliasMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAliasMax , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_topicaliasmax]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_TopicAliasMax`](../net.lm2#L28229):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAliasMax(input_pPropertyBuilder input_topicAliasMax input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-869)

Источник: [core_mqtt_serializer.h:2183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2183) · [core_mqtt_serializer.h:2184](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2184) · [core_mqtt_serializer.h:2174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2174) · [core_mqtt_serializer.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2172) · [core_mqtt_serializer.h:2173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2173)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_TopicAliasMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2184)


<a id="method-capi_30ec8b5e42c644d0"></a>
## `MQTTPropAdd_UserProp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `userProperty` | `@const_MQTTUserProperty_t` | [in] User Property, которое требуется добавить. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_UserProp ( MQTTPropBuilder_t * pPropertyBuilder , const MQTTUserProperty_t * userProperty , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_userprop]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_UserProp`](../net.lm2#L28182):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_UserProp(input_pPropertyBuilder input_userProperty input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-694)

Источник: [core_mqtt_serializer.h:2095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2095) · [core_mqtt_serializer.h:2096](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2096) · [core_mqtt_serializer.h:2086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2086) · [core_mqtt_serializer.h:2084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2084) · [core_mqtt_serializer.h:2085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2085)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_UserProp](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2096)


<a id="method-capi_5d34096de6257af0"></a>
## `MQTTPropAdd_WillDelayInterval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `willDelayInterval` | `uint32_t` | [in] Will Delay Interval, в секундах. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_WillDelayInterval ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t willDelayInterval , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_willdelayinterval]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_WillDelayInterval`](../net.lm2#L28321):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_WillDelayInterval(input_pPropertyBuilder input_willDelayInterval input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_serializer.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1017)

Источник: [core_mqtt_serializer.h:2341](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2341) · [core_mqtt_serializer.h:2342](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2342) · [core_mqtt_serializer.h:2332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2332) · [core_mqtt_serializer.h:2330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2330) · [core_mqtt_serializer.h:2331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2331)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_WillDelayInterval](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2342)


<a id="method-capi_4df13b8cc858d3dd"></a>
## `MQTTPropGet_AssignedClientId`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pClientId` | `const_char_ptr_ptr` | [out] Место записи назначенного client identifier string. |
| `pClientIdLength` | `@size_t` | [out] Место записи длины client identifier. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AssignedClientId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pClientId , size_t * pClientIdLength )
```

@[declare_mqttpropget_assignedclientid]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_AssignedClientId`](../net.lm2#L28740):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AssignedClientId(input_pPropertyBuilder input_currentIndex input_pClientId input_pClientIdLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-668)

Источник: [core_mqtt_serializer.h:2721](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2721) · [core_mqtt_serializer.h:2722](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2722) · [core_mqtt_serializer.h:2714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2714) · [core_mqtt_serializer.h:2715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2715) · [core_mqtt_serializer.h:2716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2716) · [core_mqtt_serializer.h:2713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2713)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_AssignedClientId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2722)


<a id="method-capi_f5d4a3ead5ec06ac"></a>
## `MQTTPropGet_AuthData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pAuthData` | `const_char_ptr_ptr` | [out] Место записи authentication data. |
| `pAuthDataLen` | `@size_t` | [out] Место записи длины authentication data. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AuthData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthData , size_t * pAuthDataLen )
```

@[declare_mqttpropget_authdata]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_AuthData`](../net.lm2#L28706):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthData(input_pPropertyBuilder input_currentIndex input_pAuthData input_pAuthDataLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-763)

Источник: [core_mqtt_serializer.h:2891](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2891) · [core_mqtt_serializer.h:2892](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2892) · [core_mqtt_serializer.h:2884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2884) · [core_mqtt_serializer.h:2885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2885) · [core_mqtt_serializer.h:2886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2886) · [core_mqtt_serializer.h:2883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2883)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_AuthData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2892)


<a id="method-capi_66dfc5b4549f9771"></a>
## `MQTTPropGet_AuthMethod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pAuthMethod` | `const_char_ptr_ptr` | [out] Место записи authentication method string. |
| `pAuthMethodLen` | `@size_t` | [out] Место записи длины authentication method. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AuthMethod ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthMethod , size_t * pAuthMethodLen )
```

@[declare_mqttpropget_authmethod]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_AuthMethod`](../net.lm2#L28723):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthMethod(input_pPropertyBuilder input_currentIndex input_pAuthMethod input_pAuthMethodLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-753)

Источник: [core_mqtt_serializer.h:2873](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2873) · [core_mqtt_serializer.h:2874](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2874) · [core_mqtt_serializer.h:2866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2866) · [core_mqtt_serializer.h:2867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2867) · [core_mqtt_serializer.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2868) · [core_mqtt_serializer.h:2865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2865)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_AuthMethod](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2874)


<a id="method-capi_1bce9e276fbf2c61"></a>
## `MQTTPropGet_ContentType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer на property builder, содержащий properties. |
| `currentIndex` | `@size_t` | [in,out] Pointer на текущий index в property buffer; при успехе сдвигается за property. |
| `pContentType` | `const_char_ptr_ptr` | [out] Место записи извлечённой Content Type string. |
| `pContentTypeLength` | `@size_t` | [out] Место записи длины Content Type string. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ContentType ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pContentType , size_t * pContentTypeLength )
```

@[declare_mqttpropget_contenttype]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ContentType`](../net.lm2#L28757):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ContentType(input_pPropertyBuilder input_currentIndex input_pContentType input_pContentTypeLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-872)

Источник: [core_mqtt_serializer.h:3014](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3014) · [core_mqtt_serializer.h:3015](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3015) · [core_mqtt_serializer.h:3006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3006) · [core_mqtt_serializer.h:3008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3008) · [core_mqtt_serializer.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3009) · [core_mqtt_serializer.h:3005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3005)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ContentType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3015)


<a id="method-capi_994fcabe5bca3fc0"></a>
## `MQTTPropGet_CorrelationData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pCorrelationData` | `const_char_ptr_ptr` | [out] Место записи correlation data. |
| `pCorrelationDataLength` | `@size_t` | [out] Место записи длины correlation data. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_CorrelationData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pCorrelationData , size_t * pCorrelationDataLength )
```

@[declare_mqttpropget_correlationdata]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_CorrelationData`](../net.lm2#L28774):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_CorrelationData(input_pPropertyBuilder input_currentIndex input_pCorrelationData input_pCorrelationDataLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-810)

Источник: [core_mqtt_serializer.h:2975](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2975) · [core_mqtt_serializer.h:2976](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2976) · [core_mqtt_serializer.h:2968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2968) · [core_mqtt_serializer.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2969) · [core_mqtt_serializer.h:2970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2970) · [core_mqtt_serializer.h:2967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2967)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_CorrelationData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2976)


<a id="method-capi_313dd111494ea9cf"></a>
## `MQTTPropGet_MaxPacketSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pMaxPacketSize` | `@uint32_t` | [out] Место записи максимального размера packet, в байтах. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MaxPacketSize ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMaxPacketSize )
```

@[declare_mqttpropget_maxpacketsize]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_MaxPacketSize`](../net.lm2#L28935):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxPacketSize(input_pPropertyBuilder input_currentIndex input_pMaxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-659)

Источник: [core_mqtt_serializer.h:2704](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2704) · [core_mqtt_serializer.h:2705](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2705) · [core_mqtt_serializer.h:2698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2698) · [core_mqtt_serializer.h:2699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2699) · [core_mqtt_serializer.h:2697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2697)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_MaxPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2705)


<a id="method-capi_afeb82016f0cac8d"></a>
## `MQTTPropGet_MaxQos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pMaxQos` | `@uint8_t` | [out] Место записи максимального уровня QoS: 0, 1 или 2. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MaxQos ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pMaxQos )
```

@[declare_mqttpropget_maxqos]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_MaxQos`](../net.lm2#L28996):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxQos(input_pPropertyBuilder input_currentIndex input_pMaxQos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-641)

Источник: [core_mqtt_serializer.h:2672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2672) · [core_mqtt_serializer.h:2673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2673) · [core_mqtt_serializer.h:2666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2666) · [core_mqtt_serializer.h:2667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2667) · [core_mqtt_serializer.h:2665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2665)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_MaxQos](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2673)


<a id="method-capi_6c4768da95a75b52"></a>
## `MQTTPropGet_MessageExpiryInterval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pMessageExpiry` | `@uint32_t` | [out] Место записи message expiry interval, в секундах. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MessageExpiryInterval ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMessageExpiry )
```

@[declare_mqttpropget_messageexpiryinterval]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_MessageExpiryInterval`](../net.lm2#L28950):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MessageExpiryInterval(input_pPropertyBuilder input_currentIndex input_pMessageExpiry)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-782)

Источник: [core_mqtt_serializer.h:2924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2924) · [core_mqtt_serializer.h:2925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2925) · [core_mqtt_serializer.h:2918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2918) · [core_mqtt_serializer.h:2919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2919) · [core_mqtt_serializer.h:2917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2917)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_MessageExpiryInterval](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2925)


<a id="method-capi_8b36683648f32e7d"></a>
## `MQTTPropGet_PayloadFormatIndicator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pPayloadFormat` | `@uint8_t` | [out] Место записи payload format indicator: 0 — unspecified, 1 — UTF-8. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_PayloadFormatIndicator ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pPayloadFormat )
```

@[declare_mqttpropget_payloadformatindicator]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_PayloadFormatIndicator`](../net.lm2#L29011):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_PayloadFormatIndicator(input_pPropertyBuilder input_currentIndex input_pPayloadFormat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-773)

Источник: [core_mqtt_serializer.h:2908](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2908) · [core_mqtt_serializer.h:2909](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2909) · [core_mqtt_serializer.h:2902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2902) · [core_mqtt_serializer.h:2903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2903) · [core_mqtt_serializer.h:2901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2901)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_PayloadFormatIndicator](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2909)


<a id="method-capi_af2ceab6c9c14cd1"></a>
## `MQTTPropGet_ReasonString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pReasonString` | `const_char_ptr_ptr` | [out] Место записи reason string. |
| `pReasonStringLength` | `@size_t` | [out] Место записи длины reason string. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ReasonString ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pReasonString , size_t * pReasonStringLength )
```

@[declare_mqttpropget_reasonstring]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ReasonString`](../net.lm2#L28791):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReasonString(input_pPropertyBuilder input_currentIndex input_pReasonString input_pReasonStringLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-687)

Источник: [core_mqtt_serializer.h:2755](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2755) · [core_mqtt_serializer.h:2756](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2756) · [core_mqtt_serializer.h:2748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2748) · [core_mqtt_serializer.h:2747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2747) · [core_mqtt_serializer.h:2749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2749) · [core_mqtt_serializer.h:2750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2750)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ReasonString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2756)


<a id="method-capi_ceb36551d122890d"></a>
## `MQTTPropGet_ReceiveMax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pReceiveMax` | `@uint16_t` | [out] Место записи Receive Maximum. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ReceiveMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pReceiveMax )
```

@[declare_mqttpropget_receivemax]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ReceiveMax`](../net.lm2#L28874):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReceiveMax(input_pPropertyBuilder input_currentIndex input_pReceiveMax)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-632)

Источник: [core_mqtt_serializer.h:2656](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2656) · [core_mqtt_serializer.h:2657](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2657) · [core_mqtt_serializer.h:2650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2650) · [core_mqtt_serializer.h:2649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2649) · [core_mqtt_serializer.h:2651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2651)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ReceiveMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2657)


<a id="method-capi_7085adc8c382cab7"></a>
## `MQTTPropGet_ResponseInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pResponseInfo` | `const_char_ptr_ptr` | [out] Место записи response information string. |
| `pResponseInfoLength` | `@size_t` | [out] Место записи длины response information. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ResponseInfo ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseInfo , size_t * pResponseInfoLength )
```

@[declare_mqttpropget_responseinfo]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ResponseInfo`](../net.lm2#L28808):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseInfo(input_pPropertyBuilder input_currentIndex input_pResponseInfo input_pResponseInfoLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-733)

Источник: [core_mqtt_serializer.h:2837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2837) · [core_mqtt_serializer.h:2838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2838) · [core_mqtt_serializer.h:2830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2830) · [core_mqtt_serializer.h:2829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2829) · [core_mqtt_serializer.h:2831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2831) · [core_mqtt_serializer.h:2832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2832)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ResponseInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2838)


<a id="method-capi_718501402e74148a"></a>
## `MQTTPropGet_ResponseTopic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pResponseTopic` | `const_char_ptr_ptr` | [out] Место записи response topic string. |
| `pResponseTopicLength` | `@size_t` | [out] Место записи длины response topic. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ResponseTopic ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseTopic , size_t * pResponseTopicLength )
```

@[declare_mqttpropget_responsetopic]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ResponseTopic`](../net.lm2#L28825):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseTopic(input_pPropertyBuilder input_currentIndex input_pResponseTopic input_pResponseTopicLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-800)

Источник: [core_mqtt_serializer.h:2957](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2957) · [core_mqtt_serializer.h:2958](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2958) · [core_mqtt_serializer.h:2950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2950) · [core_mqtt_serializer.h:2949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2949) · [core_mqtt_serializer.h:2951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2951) · [core_mqtt_serializer.h:2952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2952)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ResponseTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2958)


<a id="method-capi_4df11d3c4cb3970e"></a>
## `MQTTPropGet_RetainAvailable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pRetainAvailable` | `@uint8_t` | [out] Место записи Retain Available flag: 0 или 1. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_RetainAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pRetainAvailable )
```

@[declare_mqttpropget_retainavailable]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_RetainAvailable`](../net.lm2#L29026):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_RetainAvailable(input_pPropertyBuilder input_currentIndex input_pRetainAvailable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-650)

Источник: [core_mqtt_serializer.h:2688](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2688) · [core_mqtt_serializer.h:2689](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2689) · [core_mqtt_serializer.h:2682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2682) · [core_mqtt_serializer.h:2681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2681) · [core_mqtt_serializer.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2683)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_RetainAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2689)


<a id="method-capi_de796e6810948947"></a>
## `MQTTPropGet_ServerKeepAlive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pServerKeepAlive` | `@uint16_t` | [out] Место записи server keep alive interval, в секундах. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ServerKeepAlive ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pServerKeepAlive )
```

@[declare_mqttpropget_serverkeepalive]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ServerKeepAlive`](../net.lm2#L28889):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerKeepAlive(input_pPropertyBuilder input_currentIndex input_pServerKeepAlive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-724)

Источник: [core_mqtt_serializer.h:2820](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2820) · [core_mqtt_serializer.h:2821](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2821) · [core_mqtt_serializer.h:2814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2814) · [core_mqtt_serializer.h:2813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2813) · [core_mqtt_serializer.h:2815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2815)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ServerKeepAlive](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2821)


<a id="method-capi_fa824fe3a138a975"></a>
## `MQTTPropGet_ServerRef`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pServerRef` | `const_char_ptr_ptr` | [out] Место записи server reference string. |
| `pServerRefLength` | `@size_t` | [out] Место записи длины server reference. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ServerRef ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pServerRef , size_t * pServerRefLength )
```

@[declare_mqttpropget_serverref]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ServerRef`](../net.lm2#L28842):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerRef(input_pPropertyBuilder input_currentIndex input_pServerRef input_pServerRefLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-743)

Источник: [core_mqtt_serializer.h:2855](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2855) · [core_mqtt_serializer.h:2856](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2856) · [core_mqtt_serializer.h:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2848) · [core_mqtt_serializer.h:2847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2847) · [core_mqtt_serializer.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2849) · [core_mqtt_serializer.h:2850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2850)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ServerRef](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2856)


<a id="method-capi_37af41d7ad40d16b"></a>
## `MQTTPropGet_SessionExpiry`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pSessionExpiry` | `@uint32_t` | [out] Место записи session expiry interval, в секундах. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SessionExpiry ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSessionExpiry )
```

@[declare_mqttpropget_sessionexpiry]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_SessionExpiry`](../net.lm2#L28965):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SessionExpiry(input_pPropertyBuilder input_currentIndex input_pSessionExpiry)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-623)

Источник: [core_mqtt_serializer.h:2640](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2640) · [core_mqtt_serializer.h:2641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2641) · [core_mqtt_serializer.h:2634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2634) · [core_mqtt_serializer.h:2633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2633) · [core_mqtt_serializer.h:2635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2635)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_SessionExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2641)


<a id="method-capi_223da0a4e30d4087"></a>
## `MQTTPropGet_SharedSubAvailable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pSharedSubAvailable` | `@uint8_t` | [out] Место записи Shared Subscription Available flag: 0 или 1. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SharedSubAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSharedSubAvailable )
```

@[declare_mqttpropget_sharedsubavailable]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_SharedSubAvailable`](../net.lm2#L29041):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SharedSubAvailable(input_pPropertyBuilder input_currentIndex input_pSharedSubAvailable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-715)

Источник: [core_mqtt_serializer.h:2804](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2804) · [core_mqtt_serializer.h:2805](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2805) · [core_mqtt_serializer.h:2798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2798) · [core_mqtt_serializer.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2797) · [core_mqtt_serializer.h:2799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2799)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_SharedSubAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2805)


<a id="method-capi_aa57318c129bd9f3"></a>
## `MQTTPropGet_SubsIdAvailable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pSubsIdAvailable` | `@uint8_t` | [out] Место записи Subscription Identifier Available flag: 0 или 1. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SubsIdAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSubsIdAvailable )
```

@[declare_mqttpropget_subsidavailable]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_SubsIdAvailable`](../net.lm2#L29056):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubsIdAvailable(input_pPropertyBuilder input_currentIndex input_pSubsIdAvailable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-706)

Источник: [core_mqtt_serializer.h:2788](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2788) · [core_mqtt_serializer.h:2789](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2789) · [core_mqtt_serializer.h:2782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2782) · [core_mqtt_serializer.h:2781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2781) · [core_mqtt_serializer.h:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2783)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_SubsIdAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2789)


<a id="method-capi_c647db9401085c99"></a>
## `MQTTPropGet_SubscriptionId`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pSubscriptionId` | `@uint32_t` | [out] Место записи subscription identifier в формате variable byte integer. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SubscriptionId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSubscriptionId )
```

@[declare_mqttpropget_subscriptionid]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_SubscriptionId`](../net.lm2#L28980):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubscriptionId(input_pPropertyBuilder input_currentIndex input_pSubscriptionId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-820)

Источник: [core_mqtt_serializer.h:2992](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2992) · [core_mqtt_serializer.h:2993](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2993) · [core_mqtt_serializer.h:2986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2986) · [core_mqtt_serializer.h:2985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2985) · [core_mqtt_serializer.h:2987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2987)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_SubscriptionId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2993)


<a id="method-capi_51b14ea12f0a4d41"></a>
## `MQTTPropGet_TopicAlias`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pTopicAlias` | `@uint16_t` | [out] Место записи topic alias. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_TopicAlias ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAlias )
```

@[declare_mqttpropget_topicalias]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_TopicAlias`](../net.lm2#L28919):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAlias(input_pPropertyBuilder input_currentIndex input_pTopicAlias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-791)

Источник: [core_mqtt_serializer.h:2940](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2940) · [core_mqtt_serializer.h:2941](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2941) · [core_mqtt_serializer.h:2934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2934) · [core_mqtt_serializer.h:2933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2933) · [core_mqtt_serializer.h:2935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2935)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_TopicAlias](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2941)


<a id="method-capi_50ab2678c1a342fa"></a>
## `MQTTPropGet_TopicAliasMax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pTopicAliasMax` | `@uint16_t` | [out] Место записи максимального значения topic alias. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_TopicAliasMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAliasMax )
```

@[declare_mqttpropget_topicaliasmax]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_TopicAliasMax`](../net.lm2#L28904):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAliasMax(input_pPropertyBuilder input_currentIndex input_pTopicAliasMax)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-678)

Источник: [core_mqtt_serializer.h:2738](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2738) · [core_mqtt_serializer.h:2739](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2739) · [core_mqtt_serializer.h:2732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2732) · [core_mqtt_serializer.h:2731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2731) · [core_mqtt_serializer.h:2733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2733)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_TopicAliasMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2739)


<a id="method-capi_49382cee898c331d"></a>
## `MQTTPropGet_UserProp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pUserProperty` | `@MQTTUserProperty_t` | [out] Место записи key-value pair из user property. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_UserProp ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , MQTTUserProperty_t * pUserProperty )
```

@[declare_mqttpropget_userprop]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_UserProp`](../net.lm2#L28858):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_UserProp(input_pPropertyBuilder input_currentIndex input_pUserProperty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-566)

Источник: [core_mqtt_serializer.h:2624](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2624) · [core_mqtt_serializer.h:2625](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2625) · [core_mqtt_serializer.h:2618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2618) · [core_mqtt_serializer.h:2617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2617) · [core_mqtt_serializer.h:2619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2619)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_UserProp](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2625)


<a id="method-capi_7bce458e30f97dc3"></a>
## `MQTTPropGet_WildcardId`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pWildcardAvailable` | `@uint8_t` | [out] Место записи Wildcard Subscription Available flag: 0 или 1. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_WildcardId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pWildcardAvailable )
```

@[declare_mqttpropget_wildcardid]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_WildcardId`](../net.lm2#L29071):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_WildcardId(input_pPropertyBuilder input_currentIndex input_pWildcardAvailable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-697)

Источник: [core_mqtt_serializer.h:2772](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2772) · [core_mqtt_serializer.h:2773](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2773) · [core_mqtt_serializer.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2766) · [core_mqtt_serializer.h:2765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2765) · [core_mqtt_serializer.h:2767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2767)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_WildcardId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2773)


<a id="method-capi_496dc9102fa575a2"></a>
## `MQTTPropertyBuilder_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Property builder, который требуется инициализировать. |
| `buffer` | `@uint8_t` | [in] Buffer для сохранения properties. |
| `length` | `size_t` | [in] Длина buffer. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropertyBuilder_Init ( MQTTPropBuilder_t * pPropertyBuilder , uint8_t * buffer , size_t length )
```

@[declare_mqttpropertybuilder_init]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropertyBuilder_Init`](../net.lm2#L28197):**

```lm2
net\mqtt\coremqtt\MQTTPropertyBuilder_Init(input_pPropertyBuilder input_buffer input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5044)

Источник: [core_mqtt_serializer.h:1996](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1996) · [core_mqtt_serializer.h:1997](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1997) · [core_mqtt_serializer.h:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1989) · [core_mqtt_serializer.h:1990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1990) · [core_mqtt_serializer.h:1988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1988)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropertyBuilder_Init](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1997)


<a id="method-capi_7c8d14d19559ee84"></a>
## `MQTT_CalculateStateAck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packetType` | `MQTTPubAckType_t` | [in] Тип ACK packet: PUBACK, PUBREC, PUBREL или PUBCOMP. |
| `opType` | `MQTTStateOperation_t` | [in] Направление: Send или Receive. |
| `qos` | `MQTTQoS_t` | [in] 1 или 2. |

**Тип результата LMX:** `MQTTPublishState_t`.

```c
MQTTPublishState_t MQTT_CalculateStateAck ( MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTQoS_t qos )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Нативный результат:** `MQTTPublishState_t`.

**Форма вызова [`MQTT_CalculateStateAck`](../net.lm2#L27774):**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStateAck(input_packetType input_opType input_qos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_state.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-654)

Источник: [core_mqtt_state.h:158](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L158) · [core_mqtt_state.h:162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L162) · [core_mqtt_state.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L152) · [core_mqtt_state.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L151) · [core_mqtt_state.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L153)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_CalculateStateAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L162)


<a id="method-capi_a4fb5bb74c01c85d"></a>
## `MQTT_CalculateStatePublish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opType` | `MQTTStateOperation_t` | [in] Направление: Send или Receive. |
| `qos` | `MQTTQoS_t` | [in] 0, 1 или 2. |

**Тип результата LMX:** `MQTTPublishState_t`.

```c
MQTTPublishState_t MQTT_CalculateStatePublish ( MQTTStateOperation_t opType , MQTTQoS_t qos )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Нативный результат:** `MQTTPublishState_t`.

**Форма вызова [`MQTT_CalculateStatePublish`](../net.lm2#L27787):**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStatePublish(input_opType input_qos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_state.c:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-851)

Источник: [core_mqtt_state.h:96](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L96) · [core_mqtt_state.h:100](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L100) · [core_mqtt_state.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L90) · [core_mqtt_state.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_CalculateStatePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L100)


<a id="method-capi_199a2d89cd1ea87e"></a>
## `MQTT_CancelCallback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@const_MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] Packet ID неподтверждённой публикации. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_CancelCallback ( const MQTTContext_t * pContext , uint16_t packetId )
```

@[declare_mqtt_cancelcallback]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_CancelCallback`](../net.lm2#L28404):**

```lm2
net\mqtt\coremqtt\MQTT_CancelCallback(input_pContext input_packetId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4353)

Источник: [core_mqtt.h:1076](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1076) · [core_mqtt.h:1077](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1077) · [core_mqtt.h:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1070) · [core_mqtt.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1071)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_CancelCallback](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1077)


<a id="method-capi_df2fdfdc9ff9f04e"></a>
## `MQTT_CheckConnectStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@const_MQTTContext_t` | [in] Инициализированный MQTT context. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_CheckConnectStatus ( const MQTTContext_t * pContext )
```

@[declare_mqtt_checkconnectstatus]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_CheckConnectStatus`](../net.lm2#L29420):**

```lm2
net\mqtt\coremqtt\MQTT_CheckConnectStatus(input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4385)

Источник: [core_mqtt.h:735](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L735) · [core_mqtt.h:736](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L736) · [core_mqtt.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L728)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_CheckConnectStatus](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L736)


<a id="method-capi_9c0abddd63d2f0e4"></a>
## `MQTT_Connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pConnectInfo` | `@const_MQTTConnectInfo_t` | [in] Сведения о MQTT CONNECT packet. |
| `pWillInfo` | `@const_MQTTPublishInfo_t` | [in] Last Will and Testament; NULL, если он не используется. |
| `timeoutMs` | `uint32_t` | [in] Максимальное время ожидания CONNACK, в миллисекундах. При 0 используются retries, заданные MQTT_MAX_CONNACK_RECEIVE_RETRY_COUNT. |
| `pSessionPresent` | `@native_bool` | [out] Место записи признака предыдущей session: true, если она существовала, иначе false. Значимо при установлении соединения без clean session. |
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |
| `pWillPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Will Properties, отправляемые в исходящем packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Connect ( MQTTContext_t * pContext , const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , uint32_t timeoutMs , bool * pSessionPresent , MQTTPropBuilder_t * pPropertyBuilder , const MQTTPropBuilder_t * pWillPropertyBuilder )
```

@[declare_mqtt_connect]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Connect`](../net.lm2#L27929):**

```lm2
net\mqtt\coremqtt\MQTT_Connect(input_pContext input_pConnectInfo input_pWillInfo input_timeoutMs input_pSessionPresent input_pPropertyBuilder input_pWillPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4426)

Источник: [core_mqtt.h:897](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L897) · [core_mqtt.h:898](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L898) · [core_mqtt.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L759) · [core_mqtt.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L758) · [core_mqtt.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L765) · [core_mqtt.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L767) · [core_mqtt.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L760) · [core_mqtt.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L766) · [core_mqtt.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L762)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Connect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L898)


<a id="method-capi_9364256606c4f124"></a>
## `MQTT_DeserializeAck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIncomingPacket` | `@const_MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t, содержащий buffer. |
| `pPacketId` | `@uint16_t` | [out] Packet ID, извлечённый из buffer. |
| `pReasonCode` | `@MQTTReasonCodeInfo_t` | [out] Структура для reason codes из ACK packet — status успеха или ошибки соответствующего request. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] Структура для deserialized acknowledgment properties; принимает MQTT v5.0 properties из ACK packet. |
| `pConnectProperties` | `@const_MQTTConnectionProperties_t` | [in] Структура для deserialized CONNECT/CONNACK properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeAck ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTReasonCodeInfo_t * pReasonCode , MQTTPropBuilder_t * pPropBuffer , const MQTTConnectionProperties_t * pConnectProperties )
```

@[declare_mqtt_deserializeack]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_DeserializeAck`](../net.lm2#L28583):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeAck(input_pIncomingPacket input_pPacketId input_pReasonCode input_pPropBuffer input_pConnectProperties)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4747)

Источник: [core_mqtt_serializer.h:1837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1837) · [core_mqtt_serializer.h:1838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1838) · [core_mqtt_serializer.h:1803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1803) · [core_mqtt_serializer.h:1797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1797) · [core_mqtt_serializer.h:1798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1798) · [core_mqtt_serializer.h:1801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1801) · [core_mqtt_serializer.h:1799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1799)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_DeserializeAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1838)


<a id="method-capi_c2e44f110d6ae810"></a>
## `MQTT_DeserializeConnAck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIncomingPacket` | `@const_MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t, содержащий buffer. |
| `pSessionPresent` | `@native_bool` | [out] Boolean flag из CONNACK, указывающий наличие session. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] Структура для deserialized acknowledgment properties; принимает MQTT v5.0 properties из ACK packet. |
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [in,out] Структура для deserialized CONNECT/CONNACK properties; NULL не допускается. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeConnAck ( const MQTTPacketInfo_t * pIncomingPacket , bool * pSessionPresent , MQTTPropBuilder_t * pPropBuffer , MQTTConnectionProperties_t * pConnectProperties )
```

@[declare_mqtt_deserializeconnack]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_DeserializeConnAck`](../net.lm2#L28507):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeConnAck(input_pIncomingPacket input_pSessionPresent input_pPropBuffer input_pConnectProperties)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4677)

Источник: [core_mqtt_serializer.h:1857](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1857) · [core_mqtt_serializer.h:1858](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1858) · [core_mqtt_serializer.h:1852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1852) · [core_mqtt_serializer.h:1848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1848) · [core_mqtt_serializer.h:1850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1850) · [core_mqtt_serializer.h:1849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1849)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_DeserializeConnAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1858)


<a id="method-capi_bd30f87c1b39ba8a"></a>
## `MQTT_DeserializeDisconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPacket` | `@const_MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t, содержащий buffer. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, допускаемый client. |
| `pDisconnectInfo` | `@MQTTReasonCodeInfo_t` | [out] Структура с DISCONNECT reason code. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] MQTTPropBuilder_t для записи deserialized properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeDisconnect ( const MQTTPacketInfo_t * pPacket , uint32_t maxPacketSize , MQTTReasonCodeInfo_t * pDisconnectInfo , MQTTPropBuilder_t * pPropBuffer )
```

@[declare_mqtt_deserializedisconnect]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_DeserializeDisconnect`](../net.lm2#L28600):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeDisconnect(input_pPacket input_maxPacketSize input_pDisconnectInfo input_pPropBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5952)

Источник: [core_mqtt_serializer.h:3208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3208) · [core_mqtt_serializer.h:3209](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3209) · [core_mqtt_serializer.h:3175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3175) · [core_mqtt_serializer.h:3176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3176) · [core_mqtt_serializer.h:3174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3174) · [core_mqtt_serializer.h:3177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3177)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_DeserializeDisconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3209)


<a id="method-capi_69ffa011f7f90bc5"></a>
## `MQTT_DeserializePublish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIncomingPacket` | `@const_MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t, содержащий buffer. |
| `pPacketId` | `@uint16_t` | [out] Packet ID, извлечённый из buffer. |
| `pPublishInfo` | `@MQTTPublishInfo_t` | [out] Структура со сведениями о publish. |
| `propBuffer` | `@MQTTPropBuilder_t` | [in] Buffer для хранения properties. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet. |
| `topicAliasMax` | `uint16_t` | [in] Максимальный topic alias из CONNECT packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializePublish ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTPublishInfo_t * pPublishInfo , MQTTPropBuilder_t * propBuffer , uint32_t maxPacketSize , uint16_t topicAliasMax )
```

@[declare_mqtt_deserializepublish]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_DeserializePublish`](../net.lm2#L28561):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializePublish(input_pIncomingPacket input_pPacketId input_pPublishInfo input_propBuffer input_maxPacketSize input_topicAliasMax)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4625)

Источник: [core_mqtt_serializer.h:1785](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1785) · [core_mqtt_serializer.h:1786](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1786) · [core_mqtt_serializer.h:1725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1725) · [core_mqtt_serializer.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1721) · [core_mqtt_serializer.h:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1722) · [core_mqtt_serializer.h:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1723) · [core_mqtt_serializer.h:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1724) · [core_mqtt_serializer.h:1726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1726)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_DeserializePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1786)


<a id="method-capi_8afa7f80f26697ca"></a>
## `MQTT_Disconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context с установленным соединением. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |
| `pReasonCode` | `@const_MQTTSuccessFailReasonCode_t` | [in] Необязательный reason code для DISCONNECT packet; при NULL reason code не отправляется. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Disconnect ( MQTTContext_t * pContext , const MQTTPropBuilder_t * pPropertyBuilder , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

@[declare_mqtt_disconnect]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Disconnect`](../net.lm2#L27945):**

```lm2
net\mqtt\coremqtt\MQTT_Disconnect(input_pContext input_pPropertyBuilder input_pReasonCode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5060)

Источник: [core_mqtt.h:1222](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1222) · [core_mqtt.h:1223](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1223) · [core_mqtt.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1179) · [core_mqtt.h:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1180) · [core_mqtt.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1181)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Disconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1223)


<a id="method-capi_9a52b004f97be573"></a>
## `MQTT_GetAckPacketSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pRemainingLength` | `@uint32_t` | [out] Remaining length packet, который требуется сериализовать. |
| `pPacketSize` | `@uint32_t` | [out] Размер packet, который требуется сериализовать. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, допускаемый server. |
| `ackPropertyLength` | `size_t` | [in] Длина properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetAckPacketSize ( uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , size_t ackPropertyLength )
```

@[declare_mqtt_getackpacketsize]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetAckPacketSize`](../net.lm2#L29308):**

```lm2
net\mqtt\coremqtt\MQTT_GetAckPacketSize(input_pRemainingLength input_pPacketSize input_maxPacketSize input_ackPropertyLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5808)

Источник: [core_mqtt_serializer.h:3147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3147) · [core_mqtt_serializer.h:3148](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3148) · [core_mqtt_serializer.h:3118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3118) · [core_mqtt_serializer.h:3117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3117) · [core_mqtt_serializer.h:3116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3116) · [core_mqtt_serializer.h:3115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3115)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetAckPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3148)


<a id="method-capi_268ae07e5f160dd7"></a>
## `MQTT_GetBytesInMQTTVec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pVec` | `@const_MQTTVec_t` | [in] MQTTVec pointer, переданный пользовательскому callback MQTTStorePacketForRetransmit; NULL не допускается. |
| `pOutput` | `@size_t` | [out] Число байтов в vector; значение valid только при status MQTTSuccess. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetBytesInMQTTVec ( const MQTTVec_t * pVec , size_t * pOutput )
```

@[declare_mqtt_getbytesinmqttvec]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetBytesInMQTTVec`](../net.lm2#L29291):**

```lm2
net\mqtt\coremqtt\MQTT_GetBytesInMQTTVec(input_pVec input_pOutput)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5551)

Источник: [core_mqtt.h:1650](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1650) · [core_mqtt.h:1651](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1651) · [core_mqtt.h:1643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1643) · [core_mqtt.h:1641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1641)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetBytesInMQTTVec](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1651)


<a id="method-capi_1c723857b704eeea"></a>
## `MQTT_GetConnectPacketSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pConnectInfo` | `@const_MQTTConnectInfo_t` | [in] Параметры MQTT CONNECT packet. |
| `pWillInfo` | `@const_MQTTPublishInfo_t` | [in] Last Will and Testament; NULL, если он не используется. |
| `pConnectProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT CONNECT properties builder; NULL, если он не используется. |
| `pWillProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT Will properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT CONNECT packet. |
| `pPacketSize` | `@uint32_t` | [out] Полный размер MQTT CONNECT packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetConnectPacketSize ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize )
```

@[declare_mqtt_getconnectpacketsize]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetConnectPacketSize`](../net.lm2#L28342):**

```lm2
net\mqtt\coremqtt\MQTT_GetConnectPacketSize(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_pRemainingLength input_pPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3124)

Источник: [core_mqtt_serializer.h:860](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L860) · [core_mqtt_serializer.h:861](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L861) · [core_mqtt_serializer.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L812) · [core_mqtt_serializer.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L814) · [core_mqtt_serializer.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L817) · [core_mqtt_serializer.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L816) · [core_mqtt_serializer.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L813) · [core_mqtt_serializer.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L815)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetConnectPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L861)


<a id="method-capi_1c3e6a9551739f29"></a>
## `MQTT_GetDisconnectPacketSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDisconnectProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT DISCONNECT properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT DISCONNECT packet. |
| `pPacketSize` | `@uint32_t` | [out] Размер MQTT DISCONNECT packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, допускаемый server. |
| `pReasonCode` | `@const_MQTTSuccessFailReasonCode_t` | [in] Reason code завершения соединения; NULL допустим, только если properties также NULL. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetDisconnectPacketSize ( const MQTTPropBuilder_t * pDisconnectProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

@[declare_mqtt_getdisconnectpacketsize]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetDisconnectPacketSize`](../net.lm2#L29092):**

```lm2
net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(input_pDisconnectProperties input_pRemainingLength input_pPacketSize input_maxPacketSize input_pReasonCode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4365)

Источник: [core_mqtt_serializer.h:1579](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1579) · [core_mqtt_serializer.h:1580](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1580) · [core_mqtt_serializer.h:1549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1549) · [core_mqtt_serializer.h:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1545) · [core_mqtt_serializer.h:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1548) · [core_mqtt_serializer.h:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1550) · [core_mqtt_serializer.h:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1547)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetDisconnectPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1580)


<a id="method-capi_507192d317d912c5"></a>
## `MQTT_GetIncomingPacketTypeAndLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `readFunc` | `TransportRecv_t` | [in] Pointer на функцию чтения transport layer. |
| `pNetworkContext` | `@NetworkContext_t` | [in] Network context pointer, предоставленный application. |
| `pIncomingPacket` | `@MQTTPacketInfo_t` | [out] Pointer на MQTTPacketInfo_t для type, remaining length и packet identifier. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetIncomingPacketTypeAndLength ( TransportRecv_t readFunc , NetworkContext_t * pNetworkContext , MQTTPacketInfo_t * pIncomingPacket )
```

@[declare_mqtt_getincomingpackettypeandlength]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetIncomingPacketTypeAndLength`](../net.lm2#L27803):**

```lm2
net\mqtt\coremqtt\MQTT_GetIncomingPacketTypeAndLength(input_readFunc input_pNetworkContext input_pIncomingPacket)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4859)

Источник: [core_mqtt_serializer.h:1924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1924) · [core_mqtt_serializer.h:1925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1925) · [core_mqtt_serializer.h:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1873) · [core_mqtt_serializer.h:1872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1872) · [core_mqtt_serializer.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1871)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetIncomingPacketTypeAndLength](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1925)


<a id="method-capi_b1fbea9814f0582d"></a>
## `MQTT_GetNextPropertyType`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Конструктор свойств, содержащий свойства. |
| `currentIndex` | `const_size_t_ptr` | [in] Текущий index в buffer построителя свойств. |
| `property` | `@uint8_t` | [out] pointer для хранения идентификатора type свойства. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetNextPropertyType ( const MQTTPropBuilder_t * pPropertyBuilder , const size_t * currentIndex , uint8_t * property )
```

Получите type свойства по текущему index в конструкторе свойств.

Эта function извлекает byte идентификатора свойства по указанному index и проверяет, что это распознанный type свойства MQTT v5. index не увеличивается с помощью этой function — используйте соответствующую function MQTTPropGet_* для получения значения свойства и продвижения index.

**Результат:** #MQTTSuccess, если type свойства получен и действителен;
#MQTTBadParameter, если переданы недопустимые parameter, index выходит за пределы или type свойства не распознан.

предупреждение: при переборе свойств в цикле каждое свойство, возвращаемое этой function, должно быть использовано путем вызова соответствующей function MQTTPropGet_* или #MQTT_SkipNextProperty. Если этого не сделать, index останется неизменным, что приведет к бесконечному циклу.

**Форма вызова [`MQTT_GetNextPropertyType`](../net.lm2#L28617):**

```lm2
net\mqtt\coremqtt\MQTT_GetNextPropertyType(input_pPropertyBuilder input_currentIndex input_property)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-386)

Источник: [core_mqtt_serializer.h:2520](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2520) · [core_mqtt_serializer.h:2541](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetNextPropertyType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2541)


<a id="method-capi_587391547ed397fb"></a>
## `MQTT_GetPacketId`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t MQTT_GetPacketId ( MQTTContext_t * pContext )
```

@[declare_mqtt_getpacketid]

**Нативный результат:** `uint16_t`.

**Форма вызова [`MQTT_GetPacketId`](../net.lm2#L29409):**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketId(input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5193)

Источник: [core_mqtt.h:1379](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1379) · [core_mqtt.h:1380](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1380) · [core_mqtt.h:1375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1375)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetPacketId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1380)


<a id="method-capi_7f8485c0a53372a9"></a>
## `MQTT_GetPacketTypeString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packetType` | `uint8_t` | [in] byte type packet MQTT для преобразования. |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * MQTT_GetPacketTypeString ( uint8_t packetType )
```

Получите удобочитаемое строковое представление type packet MQTT.

Эта function преобразует byte type packet MQTT в соответствующее строковое представление для целей отладки и регистрации.

**Результат:** pointer на константную string, содержащую имя type packet.
Возвращает "UNKNOWN", если type packet не распознан.

Примечание. Возвращаемая string распределяется статически и не должна освобождаться.
Примечание. Для packet PUBLISH function маскирует младшие bit 4 (flag) и возвращает "PUBLISH" независимо от значений flag QoS, DUP или RETAIN.

Пример

**Пример из документации:**

```c
uint8_t packetType = MQTT_PACKET_TYPE_PUBLISH;
const char * packetName = MQTT_GetPacketTypeString( packetType );
printf( "Received packet: %s\n", packetName ); // Prints "Received packet: PUBLISH"
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`MQTT_GetPacketTypeString`](../net.lm2#L29481):**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketTypeString(input_packetType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5610)

Источник: [core_mqtt.h:1669](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1669) · [core_mqtt.h:1691](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1691)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetPacketTypeString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1691)


<a id="method-capi_f145150c079a04d4"></a>
## `MQTT_GetPingreqPacketSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPacketSize` | `@uint32_t` | [out] Размер MQTT PINGREQ packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetPingreqPacketSize ( uint32_t * pPacketSize )
```

@[declare_mqtt_getpingreqpacketsize]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetPingreqPacketSize`](../net.lm2#L29468):**

```lm2
net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(input_pPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4562)

Источник: [core_mqtt_serializer.h:1672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1672) · [core_mqtt_serializer.h:1673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1673) · [core_mqtt_serializer.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1651)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetPingreqPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1673)


<a id="method-capi_61316868c9086e7e"></a>
## `MQTT_GetPublishPacketSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `pPublishProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT PUBLISH properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT PUBLISH packet. |
| `pPacketSize` | `@uint32_t` | [out] Полный размер MQTT PUBLISH packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, допускаемый server. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetPublishPacketSize ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

@[declare_mqtt_getpublishpacketsize]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetPublishPacketSize`](../net.lm2#L29111):**

```lm2
net\mqtt\coremqtt\MQTT_GetPublishPacketSize(input_pPublishInfo input_pPublishProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3921)

Источник: [core_mqtt_serializer.h:1299](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1299) · [core_mqtt_serializer.h:1300](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1300) · [core_mqtt_serializer.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1254) · [core_mqtt_serializer.h:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1253) · [core_mqtt_serializer.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1250) · [core_mqtt_serializer.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1251) · [core_mqtt_serializer.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1252)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetPublishPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1300)


<a id="method-capi_3871823bbc064420"></a>
## `MQTT_GetSubAckStatusCodes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubackPacket` | `@const_MQTTPacketInfo_t` | [in] SUBACK packet, payload которого требуется разобрать. |
| `pPayloadStart` | `@@uint8_t` | [out] Место записи начального адреса SUBACK payload с return codes для topic filters. |
| `pPayloadSize` | `@size_t` | [out] Место записи размера SUBACK payload — числа topic filters, status которых присутствует в packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetSubAckStatusCodes ( const MQTTPacketInfo_t * pSubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

@[declare_mqtt_getsubackstatuscodes]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetSubAckStatusCodes`](../net.lm2#L28524):**

```lm2
net\mqtt\coremqtt\MQTT_GetSubAckStatusCodes(input_pSubackPacket input_pPayloadStart input_pPayloadSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5301)

Источник: [core_mqtt.h:1544](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1544) · [core_mqtt.h:1545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1545) · [core_mqtt.h:1467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1467) · [core_mqtt.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1465) · [core_mqtt.h:1464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1464)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetSubAckStatusCodes](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1545)


<a id="method-capi_9a79bd3e8d2cd692"></a>
## `MQTT_GetSubscribePacketSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] Список сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `pSubscribeProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT SUBSCRIBE properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT SUBSCRIBE packet. |
| `pPacketSize` | `@uint32_t` | [out] Полный размер MQTT SUBSCRIBE packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetSubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

@[declare_mqtt_getsubscribepacketsize]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetSubscribePacketSize`](../net.lm2#L29255):**

```lm2
net\mqtt\coremqtt\MQTT_GetSubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3537)

Источник: [core_mqtt_serializer.h:1006](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1006) · [core_mqtt_serializer.h:1007](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1007) · [core_mqtt_serializer.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L958) · [core_mqtt_serializer.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L957) · [core_mqtt_serializer.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L956) · [core_mqtt_serializer.h:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L955) · [core_mqtt_serializer.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L953) · [core_mqtt_serializer.h:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L954)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetSubscribePacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1007)


<a id="method-capi_f53d371c4c9ebf5d"></a>
## `MQTT_GetUnsubAckStatusCodes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUnsubackPacket` | `@const_MQTTPacketInfo_t` | [in] UNSUBACK packet, payload которого требуется разобрать. |
| `pPayloadStart` | `@@uint8_t` | [out] Место записи начального адреса UNSUBACK payload с reason codes для topic filters. |
| `pPayloadSize` | `@size_t` | [out] Место записи размера UNSUBACK payload — числа topic filters, status которых присутствует в packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetUnsubAckStatusCodes ( const MQTTPacketInfo_t * pUnsubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

@[declare_mqtt_getunsubackstatuscodes]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetUnsubAckStatusCodes`](../net.lm2#L28540):**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubAckStatusCodes(input_pUnsubackPacket input_pPayloadStart input_pPayloadSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5392)

Источник: [core_mqtt.h:1620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1620) · [core_mqtt.h:1621](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1621) · [core_mqtt.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1575) · [core_mqtt.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1573) · [core_mqtt.h:1572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1572)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetUnsubAckStatusCodes](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1621)


<a id="method-capi_a7215df37926e9d2"></a>
## `MQTT_GetUnsubscribePacketSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] Список сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `pUnsubscribeProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT UNSUBSCRIBE properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT UNSUBSCRIBE packet. |
| `pPacketSize` | `@uint32_t` | [out] Полный размер MQTT UNSUBSCRIBE packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetUnsubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

@[declare_mqtt_getunsubscribepacketsize]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetUnsubscribePacketSize`](../net.lm2#L29276):**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3728)

Источник: [core_mqtt_serializer.h:1146](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1146) · [core_mqtt_serializer.h:1147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1147) · [core_mqtt_serializer.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1107) · [core_mqtt_serializer.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1106) · [core_mqtt_serializer.h:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1105) · [core_mqtt_serializer.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1102) · [core_mqtt_serializer.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1104) · [core_mqtt_serializer.h:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetUnsubscribePacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1147)


<a id="method-capi_9490d2c3e51fdb36"></a>
## `MQTT_Init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Context, который требуется инициализировать. |
| `pTransportInterface` | `@const_TransportInterface_t` | [in] Transport interface, используемый context. |
| `getTimeFunction` | `MQTTGetCurrentTimeFunc_t` | [in] Функция времени: возвращает миллисекунды с заданной epoch и используется для API timeouts и своевременной отправки keep-alive messages. |
| `userCallback` | `MQTTEventCallback_t` | [in] Пользовательский callback context для уведомлений о входящих packet events. |
| `pNetworkBuffer` | `@const_MQTTFixedBuffer_t` | [in] Network buffer context для входящих messages broker. Должен оставаться valid всё время жизни pContext; другой context или application не должен его использовать. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Init ( MQTTContext_t * pContext , const TransportInterface_t * pTransportInterface , MQTTGetCurrentTimeFunc_t getTimeFunction , MQTTEventCallback_t userCallback , const MQTTFixedBuffer_t * pNetworkBuffer )
```

@[declare_mqtt_init]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Init`](../net.lm2#L28015):**

```lm2
net\mqtt\coremqtt\MQTT_Init(input_pContext input_pTransportInterface input_getTimeFunction input_userCallback input_pNetworkBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4179)

Источник: [core_mqtt.h:532](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L532) · [core_mqtt.h:533](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L533) · [core_mqtt.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L470) · [core_mqtt.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L468) · [core_mqtt.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L475) · [core_mqtt.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L469) · [core_mqtt.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L473)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Init](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L533)


<a id="method-capi_113d7732d9142bd0"></a>
## `MQTT_InitConnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [in] CONNECT properties, которые требуется инициализировать. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_InitConnect ( MQTTConnectionProperties_t * pConnectProperties )
```

@[declare_mqtt_initconnect]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_InitConnect`](../net.lm2#L29376):**

```lm2
net\mqtt\coremqtt\MQTT_InitConnect(input_pConnectProperties)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5011)

Источник: [core_mqtt_serializer.h:1981](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1981) · [core_mqtt_serializer.h:1982](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1982) · [core_mqtt_serializer.h:1975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1975)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_InitConnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1982)


<a id="method-capi_415dc71e34f909ca"></a>
## `MQTT_InitRetransmits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Context, который требуется инициализировать. |
| `storeFunction` | `MQTTStorePacketForRetransmit` | [in] Пользовательский API для сохранения исходящих publishes. |
| `retrieveFunction` | `MQTTRetrievePacketForRetransmit` | [in] Пользовательский API для получения сохранённой копии PUBLISH packet перед повторной отправкой. |
| `clearFunction` | `MQTTClearPacketForRetransmit` | [in] Пользовательский API для удаления определённой сохранённой копии PUBLISH packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_InitRetransmits ( MQTTContext_t * pContext , MQTTStorePacketForRetransmit storeFunction , MQTTRetrievePacketForRetransmit retrieveFunction , MQTTClearPacketForRetransmit clearFunction )
```

@[declare_mqtt_initretransmits]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_InitRetransmits`](../net.lm2#L27875):**

```lm2
net\mqtt\coremqtt\MQTT_InitRetransmits(input_pContext input_storeFunction input_retrieveFunction input_clearFunction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4313)

Источник: [core_mqtt.h:718](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L718) · [core_mqtt.h:719](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L719) · [core_mqtt.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L637) · [core_mqtt.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L634) · [core_mqtt.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L636) · [core_mqtt.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L635)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_InitRetransmits](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L719)


<a id="method-capi_0121c0739081b371"></a>
## `MQTT_InitStatefulQoS`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Context, который требуется инициализировать. |
| `pOutgoingPublishRecords` | `@MQTTPubAckInfo_t` | [in] Memory для хранения state исходящих publishes. |
| `outgoingPublishCount` | `size_t` | [in] Максимальное число records, помещающихся в memory по адресу pOutgoingPublishRecords. |
| `pIncomingPublishRecords` | `@MQTTPubAckInfo_t` | [in] Memory для хранения state входящих publishes. |
| `incomingPublishCount` | `size_t` | [in] Максимальное число records, помещающихся в memory по адресу pIncomingPublishRecords. |
| `pAckPropsBuf` | `@uint8_t` | [in] Memory для хранения properties исходящих publish ACKs. |
| `ackPropsBufLength` | `size_t` | [in] Длина buffer по адресу pAckPropsBuf. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_InitStatefulQoS ( MQTTContext_t * pContext , MQTTPubAckInfo_t * pOutgoingPublishRecords , size_t outgoingPublishCount , MQTTPubAckInfo_t * pIncomingPublishRecords , size_t incomingPublishCount , uint8_t * pAckPropsBuf , size_t ackPropsBufLength )
```

@[declare_mqtt_initstatefulqos]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_InitStatefulQoS`](../net.lm2#L27903):**

```lm2
net\mqtt\coremqtt\MQTT_InitStatefulQoS(input_pContext input_pOutgoingPublishRecords input_outgoingPublishCount input_pIncomingPublishRecords input_incomingPublishCount input_pAckPropsBuf input_ackPropsBufLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4242)

Источник: [core_mqtt.h:619](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L619) · [core_mqtt.h:620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L620) · [core_mqtt.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L555) · [core_mqtt.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L552) · [core_mqtt.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L548) · [core_mqtt.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L554) · [core_mqtt.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L545) · [core_mqtt.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L550) · [core_mqtt.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L546)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_InitStatefulQoS](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L620)


<a id="method-capi_629031c47f1f59fa"></a>
## `MQTT_MatchTopic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pTopicName` | `const_char_ptr` | [in] Имя темы для проверки. |
| `topicNameLength` | `const_size_t` | [in] Длина имени темы. |
| `pTopicFilter` | `const_char_ptr` | [in] Фильтр тем, который необходимо проверить. |
| `topicFilterLength` | `const_size_t` | [in] Длина фильтра тем. |
| `pIsMatch` | `@native_bool` | [out] Если сопоставление выполнено без ошибок, то есть если return value является MQTTSuccess, тогда и только тогда значение в этом parameter является действительным и обновляется. В таком случае, если фильтр темы и имя темы совпадают, этому значению присваивается значение true; в противном случае, если совпадений нет, ему присваивается значение false. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_MatchTopic ( const char * pTopicName , const size_t topicNameLength , const char * pTopicFilter , const size_t topicFilterLength , bool * pIsMatch )
```

Вспомогательная function, определяющая соответствие переданного фильтра темы и имени темы спецификации протокола MQTT 5.0 .

**Результат:** Возвращает одно из следующих значений:
- #MQTTBadParameter, если какой-либо из входных parameter недействителен.
- #MQTTSuccess, если операция сопоставления была выполнена.

Пример

Примечание. API предполагает, что переданное имя темы действительно и соответствует требованиям спецификации MQTT 5.0 . Недопустимые имена тем (например, содержащие подстановочные знаки) не следует передавать в function.
Кроме того, API проверяет правильность фильтра темы для подстановочных знаков, только если переданное имя темы и фильтр темы не имеют точного совпадения string.

Примечание. Как указано в разделе MQTT 5.0 4.7.1 , уровень темы может быть пустым, и
подстановочный знак '#' также соответствует родительскому уровню. Например, "sport/" соответствует "sport/+" и "+/+", а "sport" соответствует "sport/#".

**Пример из документации:**

```c

// Variables used in this example.
const char * pTopic = "topic/match/1";
const char * pFilter = "topic/#";
MQTTStatus_t status = MQTTSuccess;
bool match = false;

status = MQTT_MatchTopic( pTopic, strlen( pTopic ), pFilter, strlen( pFilter ), &match );
// Our parameters were valid, so this will return success.
assert( status == MQTTSuccess );

// For this specific example, we already know this value is true. This
// check is placed here as an example for use with variable topic names.
if( match )
{
     // Application can decide what to do with the matching topic name.
}
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`MQTT_MatchTopic`](../net.lm2#L27828):**

```lm2
net\mqtt\coremqtt\MQTT_MatchTopic(input_pTopicName input_topicNameLength input_pTopicFilter input_topicFilterLength input_pIsMatch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5222)

Источник: [core_mqtt.h:1383](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1383) · [core_mqtt.h:1431](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1431)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_MatchTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1431)


<a id="method-capi_a331a14a130a92ab"></a>
## `MQTT_Ping`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context с установленным соединением. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Ping ( MQTTContext_t * pContext )
```

@[declare_mqtt_ping]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Ping`](../net.lm2#L29387):**

```lm2
net\mqtt\coremqtt\MQTT_Ping(input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4904)

Источник: [core_mqtt.h:1094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1094) · [core_mqtt.h:1095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1095) · [core_mqtt.h:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1084)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Ping](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1095)


<a id="method-capi_c7d4d4533a225913"></a>
## `MQTT_ProcessIncomingPacketTypeAndLength`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pBuffer` | `const_uint8_t_ptr` | [in] Buffer с raw data для обработки. |
| `pIndex` | `const_size_t_ptr` | [in] Pointer на index конца доступных raw data внутри buffer. |
| `pIncomingPacket` | `@MQTTPacketInfo_t` | [out] Структура для полей входящего packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ProcessIncomingPacketTypeAndLength ( const uint8_t * pBuffer , const size_t * pIndex , MQTTPacketInfo_t * pIncomingPacket )
```

@[declare_mqtt_processincomingpackettypeandlength]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ProcessIncomingPacketTypeAndLength`](../net.lm2#L27843):**

```lm2
net\mqtt\coremqtt\MQTT_ProcessIncomingPacketTypeAndLength(input_pBuffer input_pIndex input_pIncomingPacket)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4953)

Источник: [core_mqtt_serializer.h:1948](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1948) · [core_mqtt_serializer.h:1949](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1949) · [core_mqtt_serializer.h:1937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1937) · [core_mqtt_serializer.h:1940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1940) · [core_mqtt_serializer.h:1938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1938)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ProcessIncomingPacketTypeAndLength](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1949)


<a id="method-capi_1a5922107cc84476"></a>
## `MQTT_ProcessLoop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context с установленным соединением. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ProcessLoop ( MQTTContext_t * pContext )
```

@[declare_mqtt_processloop]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ProcessLoop`](../net.lm2#L29393):**

```lm2
net\mqtt\coremqtt\MQTT_ProcessLoop(input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5140)

Источник: [core_mqtt.h:1293](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1293) · [core_mqtt.h:1294](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1294) · [core_mqtt.h:1236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ProcessLoop](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1294)


<a id="method-capi_e77f66c41ce981fa"></a>
## `MQTT_Publish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Publish ( MQTTContext_t * pContext , const MQTTPublishInfo_t * pPublishInfo , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_publish]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Publish`](../net.lm2#L27962):**

```lm2
net\mqtt\coremqtt\MQTT_Publish(input_pContext input_pPublishInfo input_packetId input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4731)

Источник: [core_mqtt.h:1052](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1052) · [core_mqtt.h:1053](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1053) · [core_mqtt.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L985) · [core_mqtt.h:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L988) · [core_mqtt.h:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L986) · [core_mqtt.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L987)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Publish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1053)


<a id="method-capi_c7ab69fbaf6e928b"></a>
## `MQTT_PublishToResend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pCursor` | `@MQTTStateCursor_t` | [in,out] Index, с которого начинается поиск. |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t MQTT_PublishToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor )
```

@[declare_mqtt_publishtoresend]

**Нативный результат:** `uint16_t`.

**Форма вызова [`MQTT_PublishToResend`](../net.lm2#L28376):**

```lm2
net\mqtt\coremqtt\MQTT_PublishToResend(input_pMqttContext input_pCursor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_state.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1120)

Источник: [core_mqtt_state.h:283](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L283) · [core_mqtt_state.h:284](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L284) · [core_mqtt_state.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L226) · [core_mqtt_state.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_PublishToResend](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L284)


<a id="method-capi_33f9218425ddcd0c"></a>
## `MQTT_PubrelToResend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pCursor` | `@MQTTStateCursor_t` | [in,out] Index, с которого начинается поиск. |
| `pState` | `@MQTTPublishState_t` | [out] State, указывающий на необходимость отправить PUBREL packet. |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t MQTT_PubrelToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor , MQTTPublishState_t * pState )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Нативный результат:** `uint16_t`.

**Форма вызова [`MQTT_PubrelToResend`](../net.lm2#L28391):**

```lm2
net\mqtt\coremqtt\MQTT_PubrelToResend(input_pMqttContext input_pCursor input_pState)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_state.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1084)

Источник: [core_mqtt_state.h:208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L208) · [core_mqtt_state.h:212](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L212) · [core_mqtt_state.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L204) · [core_mqtt_state.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L203) · [core_mqtt_state.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L205)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_PubrelToResend](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L212)


<a id="method-capi_0d2932f6e9ac996c"></a>
## `MQTT_ReceiveLoop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context с установленным соединением. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ReceiveLoop ( MQTTContext_t * pContext )
```

@[declare_mqtt_receiveloop]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ReceiveLoop`](../net.lm2#L29399):**

```lm2
net\mqtt\coremqtt\MQTT_ReceiveLoop(input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5167)

Источник: [core_mqtt.h:1368](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1368) · [core_mqtt.h:1369](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1369) · [core_mqtt.h:1305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1305)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ReceiveLoop](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1369)


<a id="method-capi_e79566c946346920"></a>
## `MQTT_RemoveStateRecord`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] ID PUBLISH packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_RemoveStateRecord ( const MQTTContext_t * pMqttContext , uint16_t packetId )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_RemoveStateRecord`](../net.lm2#L28416):**

```lm2
net\mqtt\coremqtt\MQTT_RemoveStateRecord(input_pMqttContext input_packetId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_state.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-954)

Источник: [core_mqtt_state.h:139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L139) · [core_mqtt_state.h:143](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L143) · [core_mqtt_state.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L133) · [core_mqtt_state.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L134)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_RemoveStateRecord](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L143)


<a id="method-capi_25cd881128422a01"></a>
## `MQTT_ReserveState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] ID PUBLISH packet. |
| `qos` | `MQTTQoS_t` | [in] 1 или 2. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ReserveState ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTQoS_t qos )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ReserveState`](../net.lm2#L28450):**

```lm2
net\mqtt\coremqtt\MQTT_ReserveState(input_pMqttContext input_packetId input_qos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_state.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-822)

Источник: [core_mqtt_state.h:77](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L77) · [core_mqtt_state.h:81](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L81) · [core_mqtt_state.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L70) · [core_mqtt_state.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L71) · [core_mqtt_state.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L72)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ReserveState](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L81)


<a id="method-capi_444d9d9c84ecc699"></a>
## `MQTT_SerializeAck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |
| `packetType` | `uint8_t` | [in] Байт fixed header соответствующего packet по MQTT spec. |
| `packetId` | `uint16_t` | [in] Packet ID публикации. |
| `pAckProperties` | `@const_MQTTPropBuilder_t` | [in] Необязательные properties, добавляемые к ACK packet. |
| `pReasonCode` | `@const_MQTTSuccessFailReasonCode_t` | [in] Необязательный reason code, добавляемый к ACK packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeAck ( const MQTTFixedBuffer_t * pFixedBuffer , uint8_t packetType , uint16_t packetId , const MQTTPropBuilder_t * pAckProperties , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

@[declare_mqtt_serializeack]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeAck`](../net.lm2#L28488):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeAck(input_pFixedBuffer input_packetType input_packetId input_pAckProperties input_pReasonCode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4295)

Источник: [core_mqtt_serializer.h:1534](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1534) · [core_mqtt_serializer.h:1535](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1535) · [core_mqtt_serializer.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1496) · [core_mqtt_serializer.h:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1492) · [core_mqtt_serializer.h:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1497) · [core_mqtt_serializer.h:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1495) · [core_mqtt_serializer.h:1493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1493)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1535)


<a id="method-capi_a2636d6222da806e"></a>
## `MQTT_SerializeConnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pConnectInfo` | `@const_MQTTConnectInfo_t` | [in] Параметры MQTT CONNECT packet. |
| `pWillInfo` | `@const_MQTTPublishInfo_t` | [in] Last Will and Testament; NULL, если он не используется. |
| `pConnectProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT CONNECT properties builder; NULL, если он не используется. |
| `pWillProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT Will properties builder; NULL, если он не используется. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetConnectPacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeConnect ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializeconnect]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeConnect`](../net.lm2#L28363):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeConnect(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_remainingLength input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3455)

Источник: [core_mqtt_serializer.h:931](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L931) · [core_mqtt_serializer.h:932](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L932) · [core_mqtt_serializer.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L879) · [core_mqtt_serializer.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L881) · [core_mqtt_serializer.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L884) · [core_mqtt_serializer.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L880) · [core_mqtt_serializer.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L882) · [core_mqtt_serializer.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L883)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeConnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L932)


<a id="method-capi_9ee650ab19994f55"></a>
## `MQTT_SerializeDisconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDisconnectProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT v5.0 properties для DISCONNECT packet; NULL, если properties не нужны. |
| `pReasonCode` | `@const_MQTTSuccessFailReasonCode_t` | [in] Reason code завершения соединения MQTT v5.0. При NULL значение pDisconnectProperties также должно быть NULL. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetDisconnectPacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeDisconnect ( const MQTTPropBuilder_t * pDisconnectProperties , const MQTTSuccessFailReasonCode_t * pReasonCode , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializedisconnect]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeDisconnect`](../net.lm2#L28654):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeDisconnect(input_pDisconnectProperties input_pReasonCode input_remainingLength input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4476)

Источник: [core_mqtt_serializer.h:1641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1641) · [core_mqtt_serializer.h:1642](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1642) · [core_mqtt_serializer.h:1594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1594) · [core_mqtt_serializer.h:1600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1600) · [core_mqtt_serializer.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1596) · [core_mqtt_serializer.h:1599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1599)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeDisconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1642)


<a id="method-capi_27b90dde8054491a"></a>
## `MQTT_SerializeMQTTVec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pAllocatedMem` | `@uint8_t` | [in] Memory для serialization данных array MQTTVec. Требуемый размер возвращает MQTT_GetBytesInMQTTVec; NULL не допускается. |
| `pVec` | `@const_MQTTVec_t` | [in] MQTTVec pointer, переданный пользовательскому callback MQTTStorePacketForRetransmit; NULL не допускается. |

```c
void MQTT_SerializeMQTTVec ( uint8_t * pAllocatedMem , const MQTTVec_t * pVec )
```

@[declare_mqtt_serializemqttvec]

**Нативный результат:** `void`.

**Форма вызова [`MQTT_SerializeMQTTVec`](../net.lm2#L29335):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeMQTTVec(input_pAllocatedMem input_pVec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5587)

Источник: [core_mqtt.h:1664](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1664) · [core_mqtt.h:1665](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1665) · [core_mqtt.h:1658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1658) · [core_mqtt.h:1661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1661)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeMQTTVec](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1665)


<a id="method-capi_0689370d10704bef"></a>
## `MQTT_SerializePingreq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePingreq ( const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializepingreq]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializePingreq`](../net.lm2#L29431):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePingreq(input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4582)

Источник: [core_mqtt_serializer.h:1714](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1714) · [core_mqtt_serializer.h:1715](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1715) · [core_mqtt_serializer.h:1682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1682)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializePingreq](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1715)


<a id="method-capi_6aa76bec08a441b6"></a>
## `MQTT_SerializePublish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `pPublishProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT v5.0 properties для PUBLISH packet; NULL, если properties не нужны. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetPublishPacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublish ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializepublish]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializePublish`](../net.lm2#L29153):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublish(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3981)

Источник: [core_mqtt_serializer.h:1374](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1374) · [core_mqtt_serializer.h:1375](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1375) · [core_mqtt_serializer.h:1326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1326) · [core_mqtt_serializer.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1321) · [core_mqtt_serializer.h:1322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1322) · [core_mqtt_serializer.h:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1324) · [core_mqtt_serializer.h:1325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1325)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1375)


<a id="method-capi_ea8ea10bc5c8b4b6"></a>
## `MQTT_SerializePublishHeader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `pPublishProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT v5.0 properties для PUBLISH packet; NULL, если properties не нужны. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetPublishPacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |
| `pHeaderSize` | `@size_t` | [out] Размер serialized MQTT PUBLISH header. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublishHeader ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer , size_t * pHeaderSize )
```

@[declare_mqtt_serializepublishheader]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializePublishHeader`](../net.lm2#L29133):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeader(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer input_pHeaderSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4086)

Источник: [core_mqtt_serializer.h:1479](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1479) · [core_mqtt_serializer.h:1480](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1480) · [core_mqtt_serializer.h:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1422) · [core_mqtt_serializer.h:1423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1423) · [core_mqtt_serializer.h:1417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1417) · [core_mqtt_serializer.h:1418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1418) · [core_mqtt_serializer.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1420) · [core_mqtt_serializer.h:1421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializePublishHeader](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1480)


<a id="method-capi_938530d19bceb4f7"></a>
## `MQTT_SerializePublishHeaderWithoutTopic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetPublishPacketSize. |
| `pBuffer` | `@uint8_t` | [out] Buffer для serialization packet. |
| `headerSize` | `@size_t` | [out] Размер serialized MQTT PUBLISH header. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublishHeaderWithoutTopic ( const MQTTPublishInfo_t * pPublishInfo , uint32_t remainingLength , uint8_t * pBuffer , size_t * headerSize )
```

@[declare_mqtt_serializepublishheaderwithouttopic]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializePublishHeaderWithoutTopic`](../net.lm2#L29170):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeaderWithoutTopic(input_pPublishInfo input_remainingLength input_pBuffer input_headerSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-916)

Источник: [core_mqtt_serializer.h:1395](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1395) · [core_mqtt_serializer.h:1396](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1396) · [core_mqtt_serializer.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1391) · [core_mqtt_serializer.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1390) · [core_mqtt_serializer.h:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1388) · [core_mqtt_serializer.h:1389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1389)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializePublishHeaderWithoutTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1396)


<a id="method-capi_265485ba9a9cc30f"></a>
## `MQTT_SerializeSubscribe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] Список сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `pSubscribeProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT v5.0 properties для SUBSCRIBE packet; NULL, если properties не нужны. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetSubscribePacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeSubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializesubscribe]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeSubscribe`](../net.lm2#L29211):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeSubscribe(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3604)

Источник: [core_mqtt_serializer.h:1081](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1081) · [core_mqtt_serializer.h:1082](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1082) · [core_mqtt_serializer.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1030) · [core_mqtt_serializer.h:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1026) · [core_mqtt_serializer.h:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1024) · [core_mqtt_serializer.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1028) · [core_mqtt_serializer.h:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1029) · [core_mqtt_serializer.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1025)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeSubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1082)


<a id="method-capi_c4646e035c9f179a"></a>
## `MQTT_SerializeUnsubscribe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] Список MQTT subscriptions, от которых требуется отписаться. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `pUnsubscribeProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT 5.0 properties для UNSUBSCRIBE packet; NULL, если properties не нужны. |
| `packetId` | `uint16_t` | [in] Packet identifier для UNSUBSCRIBE packet. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetUnsubscribePacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer, куда будет записан сериализованный UNSUBSCRIBE packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeUnsubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializeunsubscribe]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeUnsubscribe`](../net.lm2#L29233):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeUnsubscribe(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3852)

Источник: [core_mqtt_serializer.h:1231](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1231) · [core_mqtt_serializer.h:1232](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1232) · [core_mqtt_serializer.h:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1169) · [core_mqtt_serializer.h:1164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1164) · [core_mqtt_serializer.h:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1166) · [core_mqtt_serializer.h:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1167) · [core_mqtt_serializer.h:1168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1168) · [core_mqtt_serializer.h:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1165)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeUnsubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1232)


<a id="method-capi_4d65f54fae9159ac"></a>
## `MQTT_SkipNextProperty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] pointer на построитель свойств, содержащий свойства. |
| `currentIndex` | `@size_t` | [in,out] pointer на текущий index в buffer свойств. В случае успеха обновляется, чтобы указать на следующее свойство. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SkipNextProperty ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex )
```

Пропустите следующее свойство в конструкторе свойств, не извлекая его значение.

Эта function перемещает текущий index за свойство в текущей позиции в buffer свойств. Он проверяет свойство ID и гарантирует, что данные свойства находятся в пределах границ, но не извлекает и не возвращает значение свойства. Это полезно для перебора свойств, когда необходимо извлечь только определенные свойства.

**Результат:** #MQTTSuccess, если свойство успешно пропущено;
#MQTTBadParameter, если parameter недопустимы, свойство ID неизвестно или данные свойства выходят за пределы buffer;
#MQTTEndOfProperties, если currentIndex уже находится в конце свойств или за ним.

Пример

предупреждение: при переборе свойств с #MQTT_GetNextPropertyType вы должны вызывать эту function для любого свойства, которое вы не обрабатываете с помощью function MQTTPropGet_*.
Без этого index не выйдет за пределы необработанного свойства, что приведет к бесконечному циклу.

**Пример из документации:**

```c

// Variables used in this example.
MQTTStatus_t status;
MQTTPropBuilder_t propertyBuilder = { 0 };
size_t currentIndex = 0;
uint8_t propertyType;

// Initialize property builder with received properties
// (initialization details out of scope for this example)
initializePropertyBuilder( &propertyBuilder );

// Iterate through all properties
while( currentIndex < propertyBuilder.currentIndex )
{
    // Get the property type at current position
    status = MQTT_GetNextPropertyType( &propertyBuilder, &currentIndex, &propertyType );

    if( status != MQTTSuccess )
    {
        break;
    }

    // Only extract user properties, skip all others
    if( propertyType == MQTT_USER_PROPERTY_ID )
    {
        MQTTUserProperty_t userProp;
        status = MQTTPropGet_UserProp( &propertyBuilder, &currentIndex, &userProp );
        // Process user property...
    }
    else
    {
        // Skip this property
        status = MQTT_SkipNextProperty( &propertyBuilder, &currentIndex );
    }

    if( status != MQTTSuccess )
    {
        break;
    }
}
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`MQTT_SkipNextProperty`](../net.lm2#L28688):**

```lm2
net\mqtt\coremqtt\MQTT_SkipNextProperty(input_pPropertyBuilder input_currentIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_prop_deserializer.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-448)

Источник: [core_mqtt_serializer.h:2545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2545) · [core_mqtt_serializer.h:2611](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2611)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SkipNextProperty](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2611)


<a id="method-capi_bda955c889a987e4"></a>
## `MQTT_State_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `MQTTPublishState_t` | [in] State, который требуется преобразовать в string. |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * MQTT_State_strerror ( MQTTPublishState_t state )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Нативный результат:** `const char *`.

**Форма вызова [`MQTT_State_strerror`](../net.lm2#L27528):**

```lm2
net\mqtt\coremqtt\MQTT_State_strerror(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_state.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1150)

Источник: [core_mqtt_state.h:297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L297) · [core_mqtt_state.h:301](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L301) · [core_mqtt_state.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L292)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_State_strerror](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L301)


<a id="method-capi_e18f22aa6bc5b44f"></a>
## `MQTT_Status_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `status` | `MQTTStatus_t` | [in] Status, который требуется преобразовать в string. |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * MQTT_Status_strerror ( MQTTStatus_t status )
```

@[declare_mqtt_status_strerror]

**Нативный результат:** `const char *`.

**Форма вызова [`MQTT_Status_strerror`](../net.lm2#L27599):**

```lm2
net\mqtt\coremqtt\MQTT_Status_strerror(input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:5467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5467)

Источник: [core_mqtt.h:1633](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1633) · [core_mqtt.h:1634](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1634) · [core_mqtt.h:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1629)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Status_strerror](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1634)


<a id="method-capi_03699fb2de384032"></a>
## `MQTT_Subscribe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] Array сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов array pSubscriptionList. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Subscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_subscribe]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Subscribe`](../net.lm2#L27981):**

```lm2
net\mqtt\coremqtt\MQTT_Subscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4659)

Источник: [core_mqtt.h:972](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L972) · [core_mqtt.h:974](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L974) · [core_mqtt.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L911) · [core_mqtt.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L916) · [core_mqtt.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L912) · [core_mqtt.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L915) · [core_mqtt.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L913)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Subscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L974)


<a id="method-capi_24bb9501aa341744"></a>
## `MQTT_Unsubscribe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] Список сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Unsubscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_unsubscribe]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Unsubscribe`](../net.lm2#L27991):**

```lm2
net\mqtt\coremqtt\MQTT_Unsubscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt.c:4993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4993)

Источник: [core_mqtt.h:1168](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1168) · [core_mqtt.h:1169](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1169) · [core_mqtt.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1102) · [core_mqtt.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1106) · [core_mqtt.h:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1103) · [core_mqtt.h:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1105) · [core_mqtt.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Unsubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1169)


<a id="method-capi_bcd4ef9be2a65be0"></a>
## `MQTT_UpdateDuplicatePublishFlag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pHeader` | `@uint8_t` | [in] Buffer с содержимым header. |
| `set` | `native_bool` | [in] При true flag устанавливается, иначе сбрасывается. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateDuplicatePublishFlag ( uint8_t * pHeader , bool set )
```

@[declare_mqtt_updateduplicatepublishflag]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_UpdateDuplicatePublishFlag`](../net.lm2#L29321):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateDuplicatePublishFlag(input_pHeader input_set)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:4924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4924)

Источник: [core_mqtt_serializer.h:1963](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1963) · [core_mqtt_serializer.h:1964](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1964) · [core_mqtt_serializer.h:1957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1957) · [core_mqtt_serializer.h:1958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1958)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_UpdateDuplicatePublishFlag](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1964)


<a id="method-capi_636a1cb2ae4111e0"></a>
## `MQTT_UpdateStateAck`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] ID ACK packet. |
| `packetType` | `MQTTPubAckType_t` | [in] Тип ACK packet: PUBACK, PUBREC, PUBREL или PUBCOMP. |
| `opType` | `MQTTStateOperation_t` | [in] Направление: Send или Receive. |
| `pNewState` | `@MQTTPublishState_t` | [out] Обновлённый publish state. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateStateAck ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTPublishState_t * pNewState )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_UpdateStateAck`](../net.lm2#L28435):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStateAck(input_pMqttContext input_packetId input_packetType input_opType input_pNewState)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_state.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1002)

Источник: [core_mqtt_state.h:183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L183) · [core_mqtt_state.h:187](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L187) · [core_mqtt_state.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L174) · [core_mqtt_state.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L171) · [core_mqtt_state.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L175) · [core_mqtt_state.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L172) · [core_mqtt_state.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L173)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_UpdateStateAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L187)


<a id="method-capi_1e182755fee5f5cd"></a>
## `MQTT_UpdateStatePublish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] ID PUBLISH packet. |
| `opType` | `MQTTStateOperation_t` | [in] Направление: Send или Receive. |
| `qos` | `MQTTQoS_t` | [in] 0, 1 или 2. |
| `pNewState` | `@MQTTPublishState_t` | [out] Обновлённый publish state. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateStatePublish ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTStateOperation_t opType , MQTTQoS_t qos , MQTTPublishState_t * pNewState )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_UpdateStatePublish`](../net.lm2#L28469):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStatePublish(input_pMqttContext input_packetId input_opType input_qos input_pNewState)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_state.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-880)

Источник: [core_mqtt_state.h:118](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L118) · [core_mqtt_state.h:122](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L122) · [core_mqtt_state.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L110) · [core_mqtt_state.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L108) · [core_mqtt_state.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L112) · [core_mqtt_state.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L109) · [core_mqtt_state.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_UpdateStatePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L122)


<a id="method-capi_538191ebd0e4a50f"></a>
## `MQTT_ValidateConnectProperties`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer на property builder с CONNECT packet properties. |
| `isRequestProblemInfoSet` | `@native_bool` | [out] Установлено ли поле Request Problem Information в properties. |
| `pPacketMaxSizeValue` | `@uint32_t` | [out] Необязательное место записи Maximum Packet Size из properties; NULL, если результат не нужен. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateConnectProperties ( const MQTTPropBuilder_t * pPropertyBuilder , bool * isRequestProblemInfoSet , uint32_t * pPacketMaxSizeValue )
```

@[declare_mqtt_validateconnectproperties]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateConnectProperties`](../net.lm2#L28671):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateConnectProperties(input_pPropertyBuilder input_isRequestProblemInfoSet input_pPacketMaxSizeValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5434)

Источник: [core_mqtt_serializer.h:2027](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2027) · [core_mqtt_serializer.h:2028](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2028) · [core_mqtt_serializer.h:2020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2020) · [core_mqtt_serializer.h:2021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2021) · [core_mqtt_serializer.h:2018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2018)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateConnectProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2028)


<a id="method-capi_9c32cba12688eeba"></a>
## `MQTT_ValidateDisconnectProperties`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `connectSessionExpiry` | `uint32_t` | [in] Интервал истечения сессии, указанный в пакете CONNECT. Нужен для проверки того, что интервал в DISCONNECT не отличается от нуля, если connectSessionExpiry равен нулю. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer на property builder с SUBSCRIBE properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateDisconnectProperties ( uint32_t connectSessionExpiry , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validatedisconnectproperties]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateDisconnectProperties`](../net.lm2#L29365):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateDisconnectProperties(input_connectSessionExpiry input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5877)

Источник: [core_mqtt_serializer.h:3166](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3166) · [core_mqtt_serializer.h:3167](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3167) · [core_mqtt_serializer.h:3157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3157) · [core_mqtt_serializer.h:3161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateDisconnectProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3167)


<a id="method-capi_d0381a9f9e922e05"></a>
## `MQTT_ValidatePublishAckProperties`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer на property builder с UNSUBSCRIBE properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishAckProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validatepublishackproperties]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidatePublishAckProperties`](../net.lm2#L29443):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5747)

Источник: [core_mqtt_serializer.h:3094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3094) · [core_mqtt_serializer.h:3095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3095) · [core_mqtt_serializer.h:3089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3089)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidatePublishAckProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3095)


<a id="method-capi_b41a2e035354b90f"></a>
## `MQTT_ValidatePublishParams`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] Параметры MQTT publish packet. |
| `retainAvailable` | `uint8_t` | [in] Разрешает ли server retained messages. |
| `maxQos` | `uint8_t` | [in] Максимальный QoS, поддерживаемый server. |
| `topicAlias` | `uint16_t` | [in] Topic alias из PUBLISH packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, допускаемый server. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishParams ( const MQTTPublishInfo_t * pPublishInfo , uint8_t retainAvailable , uint8_t maxQos , uint16_t topicAlias , uint32_t maxPacketSize )
```

@[declare_mqtt_validatepublishparams]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidatePublishParams`](../net.lm2#L29189):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishParams(input_pPublishInfo input_retainAvailable input_maxQos input_topicAlias input_maxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5687)

Источник: [core_mqtt_serializer.h:3078](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3078) · [core_mqtt_serializer.h:3079](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3079) · [core_mqtt_serializer.h:3050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3050) · [core_mqtt_serializer.h:3048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3048) · [core_mqtt_serializer.h:3046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3046) · [core_mqtt_serializer.h:3047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3047) · [core_mqtt_serializer.h:3049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidatePublishParams](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3079)


<a id="method-capi_3be22df7f6a27719"></a>
## `MQTT_ValidatePublishProperties`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `serverTopicAliasMax` | `uint16_t` | [in] Максимальное значение topic alias, допускаемое server. |
| `propBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer на структуру property builder. |
| `topicAlias` | `@uint16_t` | [out] Место записи topic alias, если он присутствует. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishProperties ( uint16_t serverTopicAliasMax , const MQTTPropBuilder_t * propBuilder , uint16_t * topicAlias )
```

@[declare_mqtt_validatepublishproperties]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidatePublishProperties`](../net.lm2#L29350):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishProperties(input_serverTopicAliasMax input_propBuilder input_topicAlias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5586)

Источник: [core_mqtt_serializer.h:3035](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3035) · [core_mqtt_serializer.h:3036](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3036) · [core_mqtt_serializer.h:3027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3027) · [core_mqtt_serializer.h:3026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3026) · [core_mqtt_serializer.h:3028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3028)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidatePublishProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3036)


<a id="method-capi_b0dfb4fc79c2b83c"></a>
## `MQTT_ValidateSubscribeProperties`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `isSubscriptionIdAvailable` | `native_bool` | [in] Boolean, указывающий, поддерживаются ли subscription identifiers. |
| `propBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer на структуру property builder. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateSubscribeProperties ( bool isSubscriptionIdAvailable , const MQTTPropBuilder_t * propBuilder )
```

@[declare_mqtt_validatesubscribeproperties]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateSubscribeProperties`](../net.lm2#L27856):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateSubscribeProperties(input_isSubscriptionIdAvailable input_propBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5489)

Источник: [core_mqtt_serializer.h:2476](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2476) · [core_mqtt_serializer.h:2477](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2477) · [core_mqtt_serializer.h:2469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2469) · [core_mqtt_serializer.h:2470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2470)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateSubscribeProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2477)


<a id="method-capi_3e23495357a397c9"></a>
## `MQTT_ValidateUnsubscribeProperties`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer на property builder с UNSUBSCRIBE properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateUnsubscribeProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validateunsubscribeproperties]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateUnsubscribeProperties`](../net.lm2#L29450):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3796)

Источник: [core_mqtt_serializer.h:3106](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3106) · [core_mqtt_serializer.h:3107](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3107) · [core_mqtt_serializer.h:3101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3101)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateUnsubscribeProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3107)


<a id="method-capi_de7bafee284594c3"></a>
## `MQTT_ValidateWillProperties`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer на property builder с Will properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateWillProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validatewillproperties]

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateWillProperties`](../net.lm2#L29457):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateWillProperties(input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:5081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5081)

Источник: [core_mqtt_serializer.h:2010](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2010) · [core_mqtt_serializer.h:2011](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2011) · [core_mqtt_serializer.h:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2005)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateWillProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2011)


<a id="method-capi_67837a5665a0b094"></a>
## `updateContextWithConnectProps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropBuilder` | `@const_MQTTPropBuilder_t` | [in] pointer на построитель свойств, содержащий свойства MQTT. Не должно быть NULL. |
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [out] pointer на structure свойств соединения, которую необходимо обновить. Не должно быть NULL. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t updateContextWithConnectProps ( const MQTTPropBuilder_t * pPropBuilder , MQTTConnectionProperties_t * pConnectProperties )
```

Обновляет context MQTT свойствами подключения из конструктора свойств.

Эта function обрабатывает построитель свойств и обновляет свойства подключения в context MQTT. Он обрабатывает преобразование и проверку свойств из конструктора свойств в structure свойств подключения.

**Результат:** Возвращает одно из следующих значений:
- #MQTTSuccess, если свойства были успешно обновлены
- #MQTTBadParameter, MQTTBadResponse, если переданы недопустимые parameter.

Пример

**Пример из документации:**

```c
// Variables used in this example.
MQTTStatus_t status;
MQTTPropBuilder_t propBuilder = { 0 };
MQTTConnectionProperties_t connectionProperties = { 0 };

// Initialize property builder with desired properties
// ...

// Update connect properties
status = updateContextWithConnectProps( &propBuilder, &connectionProperties );

if(status == MQTTSuccess)
{
    // Properties successfully updated in the context
}
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`updateContextWithConnectProps`](../net.lm2#L28634):**

```lm2
net\mqtt\coremqtt\updateContextWithConnectProps(input_pPropBuilder input_pConnectProperties)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [core_mqtt_serializer.c:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3012)

Источник: [core_mqtt_serializer.h:2481](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2481) · [core_mqtt_serializer.h:2517](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2517)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: updateContextWithConnectProps](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2517)
