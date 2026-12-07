# control_extra:coremqtt — справка по методам

Закреплённая версия исходников: `5.0.2`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_9590823e0c0b715a"></a>
## `MQTTPropAdd_AuthData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `authData` | `const char *` | Параметр исходного C-объявления. |
| `authDataLength` | `size_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_AuthData ( MQTTPropBuilder_t * pPropertyBuilder , const char * authData , size_t authDataLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_authdata]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthData(pPropertyBuilder := input_pPropertyBuilder; authData := input_authData; authDataLength := input_authDataLength; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2274](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2274) · [core_mqtt_serializer.h:2275](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2275)


<a id="method-capi_d36690a449e2d66d"></a>
## `MQTTPropAdd_AuthMethod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `authMethod` | `const char *` | Параметр исходного C-объявления. |
| `authMethodLength` | `size_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_AuthMethod ( MQTTPropBuilder_t * pPropertyBuilder , const char * authMethod , size_t authMethodLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_authmethod]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthMethod(pPropertyBuilder := input_pPropertyBuilder; authMethod := input_authMethod; authMethodLength := input_authMethodLength; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2250](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2250) · [core_mqtt_serializer.h:2251](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2251)


<a id="method-capi_2a3ca48202837f0b"></a>
## `MQTTPropAdd_ContentType`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `contentType` | `const char *` | Параметр исходного C-объявления. |
| `contentTypeLength` | `size_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_ContentType ( MQTTPropBuilder_t * pPropertyBuilder , const char * contentType , size_t contentTypeLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_contenttype]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ContentType(pPropertyBuilder := input_pPropertyBuilder; contentType := input_contentType; contentTypeLength := input_contentTypeLength; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2433](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2433) · [core_mqtt_serializer.h:2434](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2434)


<a id="method-capi_d743d891e5e74115"></a>
## `MQTTPropAdd_CorrelationData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pCorrelationData` | `const void *` | Параметр исходного C-объявления. |
| `correlationLength` | `size_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_CorrelationData ( MQTTPropBuilder_t * pPropertyBuilder , const void * pCorrelationData , size_t correlationLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_correlationdata]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_CorrelationData(pPropertyBuilder := input_pPropertyBuilder; pCorrelationData := input_pCorrelationData; correlationLength := input_correlationLength; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2409](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2409) · [core_mqtt_serializer.h:2410](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2410)


<a id="method-capi_8ff26d4df14604b6"></a>
## `MQTTPropAdd_MaxPacketSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `maxPacketSize` | `uint32_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_MaxPacketSize ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t maxPacketSize , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_maxpacketsize]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(pPropertyBuilder := input_pPropertyBuilder; maxPacketSize := input_maxPacketSize; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2161](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2161) · [core_mqtt_serializer.h:2162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2162)


<a id="method-capi_2c930bdfdfc96837"></a>
## `MQTTPropAdd_MessageExpiry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `messageExpiry` | `uint32_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_MessageExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t messageExpiry , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_messageexpiry]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MessageExpiry(pPropertyBuilder := input_pPropertyBuilder; messageExpiry := input_messageExpiry; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2319](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2319) · [core_mqtt_serializer.h:2320](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2320)


<a id="method-capi_b7dfa846bf6e3535"></a>
## `MQTTPropAdd_PayloadFormat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `payloadFormat` | `bool` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_PayloadFormat ( MQTTPropBuilder_t * pPropertyBuilder , bool payloadFormat , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_payloadformat]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_PayloadFormat(pPropertyBuilder := input_pPropertyBuilder; payloadFormat := input_payloadFormat; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2297) · [core_mqtt_serializer.h:2298](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2298)


<a id="method-capi_a6358408d2ebaee5"></a>
## `MQTTPropAdd_ReasonString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pReasonString` | `const char *` | Параметр исходного C-объявления. |
| `reasonStringLength` | `size_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_ReasonString ( MQTTPropBuilder_t * pPropertyBuilder , const char * pReasonString , size_t reasonStringLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_reasonstring]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReasonString(pPropertyBuilder := input_pPropertyBuilder; pReasonString := input_pReasonString; reasonStringLength := input_reasonStringLength; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2457](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2457) · [core_mqtt_serializer.h:2458](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2458)


<a id="method-capi_2f2fc5cf39ceddfb"></a>
## `MQTTPropAdd_ReceiveMax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `receiveMax` | `uint16_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_ReceiveMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t receiveMax , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_receivemax]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReceiveMax(pPropertyBuilder := input_pPropertyBuilder; receiveMax := input_receiveMax; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2139) · [core_mqtt_serializer.h:2140](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2140)


<a id="method-capi_b537bf9daa59358a"></a>
## `MQTTPropAdd_RequestProbInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `requestProblemInfo` | `bool` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_RequestProbInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestProblemInfo , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_requestprobinfo]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestProbInfo(pPropertyBuilder := input_pPropertyBuilder; requestProblemInfo := input_requestProblemInfo; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2227](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2227) · [core_mqtt_serializer.h:2228](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2228)


<a id="method-capi_0e6d8357c5b44597"></a>
## `MQTTPropAdd_RequestRespInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `requestResponseInfo` | `bool` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_RequestRespInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestResponseInfo , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_requestrespinfo]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestRespInfo(pPropertyBuilder := input_pPropertyBuilder; requestResponseInfo := input_requestResponseInfo; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2205](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2205) · [core_mqtt_serializer.h:2206](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2206)


<a id="method-capi_62aad1d266c3c4bf"></a>
## `MQTTPropAdd_ResponseTopic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `responseTopic` | `const char *` | Параметр исходного C-объявления. |
| `responseTopicLength` | `size_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_ResponseTopic ( MQTTPropBuilder_t * pPropertyBuilder , const char * responseTopic , size_t responseTopicLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_responsetopic]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ResponseTopic(pPropertyBuilder := input_pPropertyBuilder; responseTopic := input_responseTopic; responseTopicLength := input_responseTopicLength; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2386](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2386) · [core_mqtt_serializer.h:2387](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2387)


<a id="method-capi_020adaadf5d8cbec"></a>
## `MQTTPropAdd_SessionExpiry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `sessionExpiry` | `uint32_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_SessionExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t sessionExpiry , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_sessionexpiry]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SessionExpiry(pPropertyBuilder := input_pPropertyBuilder; sessionExpiry := input_sessionExpiry; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2116](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2116) · [core_mqtt_serializer.h:2117](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2117)


<a id="method-capi_f2eeb239943134d3"></a>
## `MQTTPropAdd_SubscriptionId`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `subscriptionId` | `uint32_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_SubscriptionId ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t subscriptionId , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_subscriptionid]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SubscriptionId(pPropertyBuilder := input_pPropertyBuilder; subscriptionId := input_subscriptionId; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2073](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2073) · [core_mqtt_serializer.h:2074](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2074)


<a id="method-capi_ad3351b550a5c591"></a>
## `MQTTPropAdd_TopicAlias`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `topicAlias` | `uint16_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_TopicAlias ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAlias , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_topicalias]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAlias(pPropertyBuilder := input_pPropertyBuilder; topicAlias := input_topicAlias; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2363](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2363) · [core_mqtt_serializer.h:2364](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2364)


<a id="method-capi_c776ab01a844035e"></a>
## `MQTTPropAdd_TopicAliasMax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `topicAliasMax` | `uint16_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_TopicAliasMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAliasMax , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_topicaliasmax]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAliasMax(pPropertyBuilder := input_pPropertyBuilder; topicAliasMax := input_topicAliasMax; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2183) · [core_mqtt_serializer.h:2184](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2184)


<a id="method-capi_30ec8b5e42c644d0"></a>
## `MQTTPropAdd_UserProp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `userProperty` | `const MQTTUserProperty_t *` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_UserProp ( MQTTPropBuilder_t * pPropertyBuilder , const MQTTUserProperty_t * userProperty , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_userprop]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_UserProp(pPropertyBuilder := input_pPropertyBuilder; userProperty := input_userProperty; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2095) · [core_mqtt_serializer.h:2096](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2096)


<a id="method-capi_5d34096de6257af0"></a>
## `MQTTPropAdd_WillDelayInterval`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `willDelayInterval` | `uint32_t` | Параметр исходного C-объявления. |
| `pOptionalMqttPacketType` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropAdd_WillDelayInterval ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t willDelayInterval , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_willdelayinterval]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_WillDelayInterval(pPropertyBuilder := input_pPropertyBuilder; willDelayInterval := input_willDelayInterval; pOptionalMqttPacketType := input_pOptionalMqttPacketType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2341](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2341) · [core_mqtt_serializer.h:2342](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2342)


<a id="method-capi_4df13b8cc858d3dd"></a>
## `MQTTPropGet_AssignedClientId`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pClientId` | `const char * *` | Параметр исходного C-объявления. |
| `pClientIdLength` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_AssignedClientId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pClientId , size_t * pClientIdLength )
```

@[declare_mqttpropget_assignedclientid]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AssignedClientId(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pClientId := input_pClientId; pClientIdLength := input_pClientIdLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2721](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2721) · [core_mqtt_serializer.h:2722](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2722)


<a id="method-capi_f5d4a3ead5ec06ac"></a>
## `MQTTPropGet_AuthData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pAuthData` | `const char * *` | Параметр исходного C-объявления. |
| `pAuthDataLen` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_AuthData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthData , size_t * pAuthDataLen )
```

@[declare_mqttpropget_authdata]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthData(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pAuthData := input_pAuthData; pAuthDataLen := input_pAuthDataLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2891](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2891) · [core_mqtt_serializer.h:2892](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2892)


<a id="method-capi_66dfc5b4549f9771"></a>
## `MQTTPropGet_AuthMethod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pAuthMethod` | `const char * *` | Параметр исходного C-объявления. |
| `pAuthMethodLen` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_AuthMethod ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthMethod , size_t * pAuthMethodLen )
```

@[declare_mqttpropget_authmethod]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthMethod(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pAuthMethod := input_pAuthMethod; pAuthMethodLen := input_pAuthMethodLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2873](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2873) · [core_mqtt_serializer.h:2874](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2874)


<a id="method-capi_1bce9e276fbf2c61"></a>
## `MQTTPropGet_ContentType`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pContentType` | `const char * *` | Параметр исходного C-объявления. |
| `pContentTypeLength` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_ContentType ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pContentType , size_t * pContentTypeLength )
```

@[declare_mqttpropget_contenttype]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ContentType(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pContentType := input_pContentType; pContentTypeLength := input_pContentTypeLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:3014](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3014) · [core_mqtt_serializer.h:3015](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3015)


<a id="method-capi_994fcabe5bca3fc0"></a>
## `MQTTPropGet_CorrelationData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pCorrelationData` | `const char * *` | Параметр исходного C-объявления. |
| `pCorrelationDataLength` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_CorrelationData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pCorrelationData , size_t * pCorrelationDataLength )
```

@[declare_mqttpropget_correlationdata]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_CorrelationData(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pCorrelationData := input_pCorrelationData; pCorrelationDataLength := input_pCorrelationDataLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2975](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2975) · [core_mqtt_serializer.h:2976](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2976)


<a id="method-capi_313dd111494ea9cf"></a>
## `MQTTPropGet_MaxPacketSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pMaxPacketSize` | `uint32_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_MaxPacketSize ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMaxPacketSize )
```

@[declare_mqttpropget_maxpacketsize]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxPacketSize(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pMaxPacketSize := input_pMaxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2704](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2704) · [core_mqtt_serializer.h:2705](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2705)


<a id="method-capi_afeb82016f0cac8d"></a>
## `MQTTPropGet_MaxQos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pMaxQos` | `uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_MaxQos ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pMaxQos )
```

@[declare_mqttpropget_maxqos]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxQos(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pMaxQos := input_pMaxQos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2672) · [core_mqtt_serializer.h:2673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2673)


<a id="method-capi_6c4768da95a75b52"></a>
## `MQTTPropGet_MessageExpiryInterval`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pMessageExpiry` | `uint32_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_MessageExpiryInterval ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMessageExpiry )
```

@[declare_mqttpropget_messageexpiryinterval]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MessageExpiryInterval(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pMessageExpiry := input_pMessageExpiry)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2924) · [core_mqtt_serializer.h:2925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2925)


<a id="method-capi_8b36683648f32e7d"></a>
## `MQTTPropGet_PayloadFormatIndicator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pPayloadFormat` | `uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_PayloadFormatIndicator ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pPayloadFormat )
```

@[declare_mqttpropget_payloadformatindicator]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_PayloadFormatIndicator(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pPayloadFormat := input_pPayloadFormat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2908](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2908) · [core_mqtt_serializer.h:2909](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2909)


<a id="method-capi_af2ceab6c9c14cd1"></a>
## `MQTTPropGet_ReasonString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pReasonString` | `const char * *` | Параметр исходного C-объявления. |
| `pReasonStringLength` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_ReasonString ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pReasonString , size_t * pReasonStringLength )
```

@[declare_mqttpropget_reasonstring]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReasonString(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pReasonString := input_pReasonString; pReasonStringLength := input_pReasonStringLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2755](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2755) · [core_mqtt_serializer.h:2756](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2756)


<a id="method-capi_ceb36551d122890d"></a>
## `MQTTPropGet_ReceiveMax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pReceiveMax` | `uint16_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_ReceiveMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pReceiveMax )
```

@[declare_mqttpropget_receivemax]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReceiveMax(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pReceiveMax := input_pReceiveMax)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2656](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2656) · [core_mqtt_serializer.h:2657](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2657)


<a id="method-capi_7085adc8c382cab7"></a>
## `MQTTPropGet_ResponseInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pResponseInfo` | `const char * *` | Параметр исходного C-объявления. |
| `pResponseInfoLength` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_ResponseInfo ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseInfo , size_t * pResponseInfoLength )
```

@[declare_mqttpropget_responseinfo]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseInfo(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pResponseInfo := input_pResponseInfo; pResponseInfoLength := input_pResponseInfoLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2837) · [core_mqtt_serializer.h:2838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2838)


<a id="method-capi_718501402e74148a"></a>
## `MQTTPropGet_ResponseTopic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pResponseTopic` | `const char * *` | Параметр исходного C-объявления. |
| `pResponseTopicLength` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_ResponseTopic ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseTopic , size_t * pResponseTopicLength )
```

@[declare_mqttpropget_responsetopic]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseTopic(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pResponseTopic := input_pResponseTopic; pResponseTopicLength := input_pResponseTopicLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2957](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2957) · [core_mqtt_serializer.h:2958](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2958)


<a id="method-capi_4df11d3c4cb3970e"></a>
## `MQTTPropGet_RetainAvailable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pRetainAvailable` | `uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_RetainAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pRetainAvailable )
```

@[declare_mqttpropget_retainavailable]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_RetainAvailable(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pRetainAvailable := input_pRetainAvailable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2688](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2688) · [core_mqtt_serializer.h:2689](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2689)


<a id="method-capi_de796e6810948947"></a>
## `MQTTPropGet_ServerKeepAlive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pServerKeepAlive` | `uint16_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_ServerKeepAlive ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pServerKeepAlive )
```

@[declare_mqttpropget_serverkeepalive]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerKeepAlive(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pServerKeepAlive := input_pServerKeepAlive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2820](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2820) · [core_mqtt_serializer.h:2821](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2821)


<a id="method-capi_fa824fe3a138a975"></a>
## `MQTTPropGet_ServerRef`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pServerRef` | `const char * *` | Параметр исходного C-объявления. |
| `pServerRefLength` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_ServerRef ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pServerRef , size_t * pServerRefLength )
```

@[declare_mqttpropget_serverref]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerRef(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pServerRef := input_pServerRef; pServerRefLength := input_pServerRefLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2855](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2855) · [core_mqtt_serializer.h:2856](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2856)


<a id="method-capi_37af41d7ad40d16b"></a>
## `MQTTPropGet_SessionExpiry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pSessionExpiry` | `uint32_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_SessionExpiry ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSessionExpiry )
```

@[declare_mqttpropget_sessionexpiry]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SessionExpiry(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pSessionExpiry := input_pSessionExpiry)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2640](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2640) · [core_mqtt_serializer.h:2641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2641)


<a id="method-capi_223da0a4e30d4087"></a>
## `MQTTPropGet_SharedSubAvailable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pSharedSubAvailable` | `uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_SharedSubAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSharedSubAvailable )
```

@[declare_mqttpropget_sharedsubavailable]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SharedSubAvailable(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pSharedSubAvailable := input_pSharedSubAvailable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2804](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2804) · [core_mqtt_serializer.h:2805](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2805)


<a id="method-capi_aa57318c129bd9f3"></a>
## `MQTTPropGet_SubsIdAvailable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pSubsIdAvailable` | `uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_SubsIdAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSubsIdAvailable )
```

@[declare_mqttpropget_subsidavailable]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubsIdAvailable(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pSubsIdAvailable := input_pSubsIdAvailable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2788](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2788) · [core_mqtt_serializer.h:2789](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2789)


<a id="method-capi_c647db9401085c99"></a>
## `MQTTPropGet_SubscriptionId`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pSubscriptionId` | `uint32_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_SubscriptionId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSubscriptionId )
```

@[declare_mqttpropget_subscriptionid]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubscriptionId(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pSubscriptionId := input_pSubscriptionId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2992](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2992) · [core_mqtt_serializer.h:2993](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2993)


<a id="method-capi_51b14ea12f0a4d41"></a>
## `MQTTPropGet_TopicAlias`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pTopicAlias` | `uint16_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_TopicAlias ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAlias )
```

@[declare_mqttpropget_topicalias]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAlias(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pTopicAlias := input_pTopicAlias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2940](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2940) · [core_mqtt_serializer.h:2941](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2941)


<a id="method-capi_50ab2678c1a342fa"></a>
## `MQTTPropGet_TopicAliasMax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pTopicAliasMax` | `uint16_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_TopicAliasMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAliasMax )
```

@[declare_mqttpropget_topicaliasmax]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAliasMax(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pTopicAliasMax := input_pTopicAliasMax)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2738](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2738) · [core_mqtt_serializer.h:2739](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2739)


<a id="method-capi_49382cee898c331d"></a>
## `MQTTPropGet_UserProp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pUserProperty` | `MQTTUserProperty_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_UserProp ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , MQTTUserProperty_t * pUserProperty )
```

@[declare_mqttpropget_userprop]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_UserProp(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pUserProperty := input_pUserProperty)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2624](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2624) · [core_mqtt_serializer.h:2625](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2625)


<a id="method-capi_7bce458e30f97dc3"></a>
## `MQTTPropGet_WildcardId`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `currentIndex` | `size_t *` | Параметр исходного C-объявления. |
| `pWildcardAvailable` | `uint8_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropGet_WildcardId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pWildcardAvailable )
```

@[declare_mqttpropget_wildcardid]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropGet_WildcardId(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; pWildcardAvailable := input_pWildcardAvailable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2772](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2772) · [core_mqtt_serializer.h:2773](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2773)


<a id="method-capi_496dc9102fa575a2"></a>
## `MQTTPropertyBuilder_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `buffer` | `uint8_t *` | Параметр исходного C-объявления. |
| `length` | `size_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTTPropertyBuilder_Init ( MQTTPropBuilder_t * pPropertyBuilder , uint8_t * buffer , size_t length )
```

@[declare_mqttpropertybuilder_init]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTTPropertyBuilder_Init(pPropertyBuilder := input_pPropertyBuilder; buffer := input_buffer; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1996](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1996) · [core_mqtt_serializer.h:1997](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1997)


<a id="method-capi_7c8d14d19559ee84"></a>
## `MQTT_CalculateStateAck`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `packetType` | `MQTTPubAckType_t` | Параметр исходного C-объявления. |
| `opType` | `MQTTStateOperation_t` | Параметр исходного C-объявления. |
| `qos` | `MQTTQoS_t` | Параметр исходного C-объявления. |

```c
MQTTPublishState_t MQTT_CalculateStateAck ( MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTQoS_t qos )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Native result:** `MQTTPublishState_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStateAck(packetType := input_packetType; opType := input_opType; qos := input_qos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_state.h:158](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L158) · [core_mqtt_state.h:162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L162)


<a id="method-capi_a4fb5bb74c01c85d"></a>
## `MQTT_CalculateStatePublish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opType` | `MQTTStateOperation_t` | Параметр исходного C-объявления. |
| `qos` | `MQTTQoS_t` | Параметр исходного C-объявления. |

```c
MQTTPublishState_t MQTT_CalculateStatePublish ( MQTTStateOperation_t opType , MQTTQoS_t qos )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Native result:** `MQTTPublishState_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStatePublish(opType := input_opType; qos := input_qos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_state.h:96](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L96) · [core_mqtt_state.h:100](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L100)


<a id="method-capi_199a2d89cd1ea87e"></a>
## `MQTT_CancelCallback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `const MQTTContext_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_CancelCallback ( const MQTTContext_t * pContext , uint16_t packetId )
```

@[declare_mqtt_cancelcallback]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_CancelCallback(pContext := input_pContext; packetId := input_packetId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1076](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1076) · [core_mqtt.h:1077](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1077)


<a id="method-capi_df2fdfdc9ff9f04e"></a>
## `MQTT_CheckConnectStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `const MQTTContext_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_CheckConnectStatus ( const MQTTContext_t * pContext )
```

@[declare_mqtt_checkconnectstatus]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_CheckConnectStatus(pContext := input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:735](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L735) · [core_mqtt.h:736](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L736)


<a id="method-capi_9c0abddd63d2f0e4"></a>
## `MQTT_Connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |
| `pConnectInfo` | `const MQTTConnectInfo_t *` | Параметр исходного C-объявления. |
| `pWillInfo` | `const MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `timeoutMs` | `uint32_t` | Параметр исходного C-объявления. |
| `pSessionPresent` | `bool *` | Параметр исходного C-объявления. |
| `pPropertyBuilder` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pWillPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_Connect ( MQTTContext_t * pContext , const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , uint32_t timeoutMs , bool * pSessionPresent , MQTTPropBuilder_t * pPropertyBuilder , const MQTTPropBuilder_t * pWillPropertyBuilder )
```

@[declare_mqtt_connect]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_Connect(pContext := input_pContext; pConnectInfo := input_pConnectInfo; pWillInfo := input_pWillInfo; timeoutMs := input_timeoutMs; pSessionPresent := input_pSessionPresent; pPropertyBuilder := input_pPropertyBuilder; pWillPropertyBuilder := input_pWillPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:897](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L897) · [core_mqtt.h:898](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L898)


<a id="method-capi_9364256606c4f124"></a>
## `MQTT_DeserializeAck`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pIncomingPacket` | `const MQTTPacketInfo_t *` | Параметр исходного C-объявления. |
| `pPacketId` | `uint16_t *` | Параметр исходного C-объявления. |
| `pReasonCode` | `MQTTReasonCodeInfo_t *` | Параметр исходного C-объявления. |
| `pPropBuffer` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pConnectProperties` | `const MQTTConnectionProperties_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_DeserializeAck ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTReasonCodeInfo_t * pReasonCode , MQTTPropBuilder_t * pPropBuffer , const MQTTConnectionProperties_t * pConnectProperties )
```

@[declare_mqtt_deserializeack]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeAck(pIncomingPacket := input_pIncomingPacket; pPacketId := input_pPacketId; pReasonCode := input_pReasonCode; pPropBuffer := input_pPropBuffer; pConnectProperties := input_pConnectProperties)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1837) · [core_mqtt_serializer.h:1838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1838)


<a id="method-capi_c2e44f110d6ae810"></a>
## `MQTT_DeserializeConnAck`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pIncomingPacket` | `const MQTTPacketInfo_t *` | Параметр исходного C-объявления. |
| `pSessionPresent` | `bool *` | Параметр исходного C-объявления. |
| `pPropBuffer` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pConnectProperties` | `MQTTConnectionProperties_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_DeserializeConnAck ( const MQTTPacketInfo_t * pIncomingPacket , bool * pSessionPresent , MQTTPropBuilder_t * pPropBuffer , MQTTConnectionProperties_t * pConnectProperties )
```

@[declare_mqtt_deserializeconnack]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeConnAck(pIncomingPacket := input_pIncomingPacket; pSessionPresent := input_pSessionPresent; pPropBuffer := input_pPropBuffer; pConnectProperties := input_pConnectProperties)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1857](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1857) · [core_mqtt_serializer.h:1858](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1858)


<a id="method-capi_bd30f87c1b39ba8a"></a>
## `MQTT_DeserializeDisconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPacket` | `const MQTTPacketInfo_t *` | Параметр исходного C-объявления. |
| `maxPacketSize` | `uint32_t` | Параметр исходного C-объявления. |
| `pDisconnectInfo` | `MQTTReasonCodeInfo_t *` | Параметр исходного C-объявления. |
| `pPropBuffer` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_DeserializeDisconnect ( const MQTTPacketInfo_t * pPacket , uint32_t maxPacketSize , MQTTReasonCodeInfo_t * pDisconnectInfo , MQTTPropBuilder_t * pPropBuffer )
```

@[declare_mqtt_deserializedisconnect]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeDisconnect(pPacket := input_pPacket; maxPacketSize := input_maxPacketSize; pDisconnectInfo := input_pDisconnectInfo; pPropBuffer := input_pPropBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:3208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3208) · [core_mqtt_serializer.h:3209](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3209)


<a id="method-capi_69ffa011f7f90bc5"></a>
## `MQTT_DeserializePublish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pIncomingPacket` | `const MQTTPacketInfo_t *` | Параметр исходного C-объявления. |
| `pPacketId` | `uint16_t *` | Параметр исходного C-объявления. |
| `pPublishInfo` | `MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `propBuffer` | `MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `maxPacketSize` | `uint32_t` | Параметр исходного C-объявления. |
| `topicAliasMax` | `uint16_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_DeserializePublish ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTPublishInfo_t * pPublishInfo , MQTTPropBuilder_t * propBuffer , uint32_t maxPacketSize , uint16_t topicAliasMax )
```

@[declare_mqtt_deserializepublish]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_DeserializePublish(pIncomingPacket := input_pIncomingPacket; pPacketId := input_pPacketId; pPublishInfo := input_pPublishInfo; propBuffer := input_propBuffer; maxPacketSize := input_maxPacketSize; topicAliasMax := input_topicAliasMax)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1785](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1785) · [core_mqtt_serializer.h:1786](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1786)


<a id="method-capi_8afa7f80f26697ca"></a>
## `MQTT_Disconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pReasonCode` | `const MQTTSuccessFailReasonCode_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_Disconnect ( MQTTContext_t * pContext , const MQTTPropBuilder_t * pPropertyBuilder , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

@[declare_mqtt_disconnect]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_Disconnect(pContext := input_pContext; pPropertyBuilder := input_pPropertyBuilder; pReasonCode := input_pReasonCode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1222](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1222) · [core_mqtt.h:1223](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1223)


<a id="method-capi_9a52b004f97be573"></a>
## `MQTT_GetAckPacketSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pRemainingLength` | `uint32_t *` | Параметр исходного C-объявления. |
| `pPacketSize` | `uint32_t *` | Параметр исходного C-объявления. |
| `maxPacketSize` | `uint32_t` | Параметр исходного C-объявления. |
| `ackPropertyLength` | `size_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetAckPacketSize ( uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , size_t ackPropertyLength )
```

@[declare_mqtt_getackpacketsize]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetAckPacketSize(pRemainingLength := input_pRemainingLength; pPacketSize := input_pPacketSize; maxPacketSize := input_maxPacketSize; ackPropertyLength := input_ackPropertyLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:3147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3147) · [core_mqtt_serializer.h:3148](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3148)


<a id="method-capi_268ae07e5f160dd7"></a>
## `MQTT_GetBytesInMQTTVec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pVec` | `const MQTTVec_t *` | Параметр исходного C-объявления. |
| `pOutput` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetBytesInMQTTVec ( const MQTTVec_t * pVec , size_t * pOutput )
```

@[declare_mqtt_getbytesinmqttvec]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetBytesInMQTTVec(pVec := input_pVec; pOutput := input_pOutput)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1650](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1650) · [core_mqtt.h:1651](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1651)


<a id="method-capi_1c723857b704eeea"></a>
## `MQTT_GetConnectPacketSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pConnectInfo` | `const MQTTConnectInfo_t *` | Параметр исходного C-объявления. |
| `pWillInfo` | `const MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `pConnectProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pWillProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pRemainingLength` | `uint32_t *` | Параметр исходного C-объявления. |
| `pPacketSize` | `uint32_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetConnectPacketSize ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize )
```

@[declare_mqtt_getconnectpacketsize]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetConnectPacketSize(pConnectInfo := input_pConnectInfo; pWillInfo := input_pWillInfo; pConnectProperties := input_pConnectProperties; pWillProperties := input_pWillProperties; pRemainingLength := input_pRemainingLength; pPacketSize := input_pPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:860](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L860) · [core_mqtt_serializer.h:861](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L861)


<a id="method-capi_1c3e6a9551739f29"></a>
## `MQTT_GetDisconnectPacketSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pDisconnectProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pRemainingLength` | `uint32_t *` | Параметр исходного C-объявления. |
| `pPacketSize` | `uint32_t *` | Параметр исходного C-объявления. |
| `maxPacketSize` | `uint32_t` | Параметр исходного C-объявления. |
| `pReasonCode` | `const MQTTSuccessFailReasonCode_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetDisconnectPacketSize ( const MQTTPropBuilder_t * pDisconnectProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

@[declare_mqtt_getdisconnectpacketsize]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(pDisconnectProperties := input_pDisconnectProperties; pRemainingLength := input_pRemainingLength; pPacketSize := input_pPacketSize; maxPacketSize := input_maxPacketSize; pReasonCode := input_pReasonCode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1579](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1579) · [core_mqtt_serializer.h:1580](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1580)


<a id="method-capi_507192d317d912c5"></a>
## `MQTT_GetIncomingPacketTypeAndLength`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `readFunc` | `TransportRecv_t` | Параметр исходного C-объявления. |
| `pNetworkContext` | `NetworkContext_t *` | Параметр исходного C-объявления. |
| `pIncomingPacket` | `MQTTPacketInfo_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetIncomingPacketTypeAndLength ( TransportRecv_t readFunc , NetworkContext_t * pNetworkContext , MQTTPacketInfo_t * pIncomingPacket )
```

@[declare_mqtt_getincomingpackettypeandlength]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetIncomingPacketTypeAndLength(readFunc := input_readFunc; pNetworkContext := input_pNetworkContext; pIncomingPacket := input_pIncomingPacket)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1924) · [core_mqtt_serializer.h:1925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1925)


<a id="method-capi_b1fbea9814f0582d"></a>
## `MQTT_GetNextPropertyType`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | [in] Конструктор свойств, содержащий свойства. |
| `currentIndex` | `const size_t *` | [in] Текущий index в buffer построителя свойств. |
| `property` | `uint8_t *` | [out] pointer для хранения идентификатора type свойства. |

```c
MQTTStatus_t MQTT_GetNextPropertyType ( const MQTTPropBuilder_t * pPropertyBuilder , const size_t * currentIndex , uint8_t * property )
```

Получите type свойства по текущему index в конструкторе свойств.

Эта function извлекает byte идентификатора свойства по указанному index и проверяет, что это распознанный type свойства MQTT v5. index не увеличивается с помощью этой function — используйте соответствующую function MQTTPropGet_* для получения значения свойства и продвижения index.

**Результат:** #MQTTSuccess, если type свойства получен и действителен;
#MQTTBadParameter, если переданы недопустимые parameter, index выходит за пределы или type свойства не распознан.

предупреждение: при переборе свойств в цикле каждое свойство, возвращаемое этой function, должно быть использовано путем вызова соответствующей function MQTTPropGet_* или #MQTT_SkipNextProperty. Если этого не сделать, index останется неизменным, что приведет к бесконечному циклу.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetNextPropertyType(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex; property := input_property)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2520](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2520) · [core_mqtt_serializer.h:2541](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2541)


<a id="method-capi_587391547ed397fb"></a>
## `MQTT_GetPacketId`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |

```c
uint16_t MQTT_GetPacketId ( MQTTContext_t * pContext )
```

@[declare_mqtt_getpacketid]

**Native result:** `uint16_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketId(pContext := input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1379](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1379) · [core_mqtt.h:1380](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1380)


<a id="method-capi_7f8485c0a53372a9"></a>
## `MQTT_GetPacketTypeString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `packetType` | `uint8_t` | [in] byte type packet MQTT для преобразования. |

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

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketTypeString(packetType := input_packetType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1669](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1669) · [core_mqtt.h:1691](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1691)


<a id="method-capi_f145150c079a04d4"></a>
## `MQTT_GetPingreqPacketSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPacketSize` | `uint32_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetPingreqPacketSize ( uint32_t * pPacketSize )
```

@[declare_mqtt_getpingreqpacketsize]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(pPacketSize := input_pPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1672) · [core_mqtt_serializer.h:1673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1673)


<a id="method-capi_61316868c9086e7e"></a>
## `MQTT_GetPublishPacketSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPublishInfo` | `const MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `pPublishProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pRemainingLength` | `uint32_t *` | Параметр исходного C-объявления. |
| `pPacketSize` | `uint32_t *` | Параметр исходного C-объявления. |
| `maxPacketSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetPublishPacketSize ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

@[declare_mqtt_getpublishpacketsize]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetPublishPacketSize(pPublishInfo := input_pPublishInfo; pPublishProperties := input_pPublishProperties; pRemainingLength := input_pRemainingLength; pPacketSize := input_pPacketSize; maxPacketSize := input_maxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1299](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1299) · [core_mqtt_serializer.h:1300](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1300)


<a id="method-capi_3871823bbc064420"></a>
## `MQTT_GetSubAckStatusCodes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSubackPacket` | `const MQTTPacketInfo_t *` | Параметр исходного C-объявления. |
| `pPayloadStart` | `uint8_t * *` | Параметр исходного C-объявления. |
| `pPayloadSize` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetSubAckStatusCodes ( const MQTTPacketInfo_t * pSubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

@[declare_mqtt_getsubackstatuscodes]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetSubAckStatusCodes(pSubackPacket := input_pSubackPacket; pPayloadStart := input_pPayloadStart; pPayloadSize := input_pPayloadSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1544](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1544) · [core_mqtt.h:1545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1545)


<a id="method-capi_9a79bd3e8d2cd692"></a>
## `MQTT_GetSubscribePacketSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSubscriptionList` | `const MQTTSubscribeInfo_t *` | Параметр исходного C-объявления. |
| `subscriptionCount` | `size_t` | Параметр исходного C-объявления. |
| `pSubscribeProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pRemainingLength` | `uint32_t *` | Параметр исходного C-объявления. |
| `pPacketSize` | `uint32_t *` | Параметр исходного C-объявления. |
| `maxPacketSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetSubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

@[declare_mqtt_getsubscribepacketsize]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetSubscribePacketSize(pSubscriptionList := input_pSubscriptionList; subscriptionCount := input_subscriptionCount; pSubscribeProperties := input_pSubscribeProperties; pRemainingLength := input_pRemainingLength; pPacketSize := input_pPacketSize; maxPacketSize := input_maxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1006](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1006) · [core_mqtt_serializer.h:1007](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1007)


<a id="method-capi_f53d371c4c9ebf5d"></a>
## `MQTT_GetUnsubAckStatusCodes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pUnsubackPacket` | `const MQTTPacketInfo_t *` | Параметр исходного C-объявления. |
| `pPayloadStart` | `uint8_t * *` | Параметр исходного C-объявления. |
| `pPayloadSize` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetUnsubAckStatusCodes ( const MQTTPacketInfo_t * pUnsubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

@[declare_mqtt_getunsubackstatuscodes]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubAckStatusCodes(pUnsubackPacket := input_pUnsubackPacket; pPayloadStart := input_pPayloadStart; pPayloadSize := input_pPayloadSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1620) · [core_mqtt.h:1621](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1621)


<a id="method-capi_a7215df37926e9d2"></a>
## `MQTT_GetUnsubscribePacketSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSubscriptionList` | `const MQTTSubscribeInfo_t *` | Параметр исходного C-объявления. |
| `subscriptionCount` | `size_t` | Параметр исходного C-объявления. |
| `pUnsubscribeProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pRemainingLength` | `uint32_t *` | Параметр исходного C-объявления. |
| `pPacketSize` | `uint32_t *` | Параметр исходного C-объявления. |
| `maxPacketSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_GetUnsubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

@[declare_mqtt_getunsubscribepacketsize]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubscribePacketSize(pSubscriptionList := input_pSubscriptionList; subscriptionCount := input_subscriptionCount; pUnsubscribeProperties := input_pUnsubscribeProperties; pRemainingLength := input_pRemainingLength; pPacketSize := input_pPacketSize; maxPacketSize := input_maxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1146](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1146) · [core_mqtt_serializer.h:1147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1147)


<a id="method-capi_9490d2c3e51fdb36"></a>
## `MQTT_Init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |
| `pTransportInterface` | `const TransportInterface_t *` | Параметр исходного C-объявления. |
| `getTimeFunction` | `MQTTGetCurrentTimeFunc_t` | Параметр исходного C-объявления. |
| `userCallback` | `MQTTEventCallback_t` | Параметр исходного C-объявления. |
| `pNetworkBuffer` | `const MQTTFixedBuffer_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_Init ( MQTTContext_t * pContext , const TransportInterface_t * pTransportInterface , MQTTGetCurrentTimeFunc_t getTimeFunction , MQTTEventCallback_t userCallback , const MQTTFixedBuffer_t * pNetworkBuffer )
```

@[declare_mqtt_init]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_Init(pContext := input_pContext; pTransportInterface := input_pTransportInterface; getTimeFunction := input_getTimeFunction; userCallback := input_userCallback; pNetworkBuffer := input_pNetworkBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:532](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L532) · [core_mqtt.h:533](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L533)


<a id="method-capi_113d7732d9142bd0"></a>
## `MQTT_InitConnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pConnectProperties` | `MQTTConnectionProperties_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_InitConnect ( MQTTConnectionProperties_t * pConnectProperties )
```

@[declare_mqtt_initconnect]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_InitConnect(pConnectProperties := input_pConnectProperties)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1981](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1981) · [core_mqtt_serializer.h:1982](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1982)


<a id="method-capi_415dc71e34f909ca"></a>
## `MQTT_InitRetransmits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |
| `storeFunction` | `MQTTStorePacketForRetransmit` | Параметр исходного C-объявления. |
| `retrieveFunction` | `MQTTRetrievePacketForRetransmit` | Параметр исходного C-объявления. |
| `clearFunction` | `MQTTClearPacketForRetransmit` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_InitRetransmits ( MQTTContext_t * pContext , MQTTStorePacketForRetransmit storeFunction , MQTTRetrievePacketForRetransmit retrieveFunction , MQTTClearPacketForRetransmit clearFunction )
```

@[declare_mqtt_initretransmits]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_InitRetransmits(pContext := input_pContext; storeFunction := input_storeFunction; retrieveFunction := input_retrieveFunction; clearFunction := input_clearFunction)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:718](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L718) · [core_mqtt.h:719](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L719)


<a id="method-capi_0121c0739081b371"></a>
## `MQTT_InitStatefulQoS`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |
| `pOutgoingPublishRecords` | `MQTTPubAckInfo_t *` | Параметр исходного C-объявления. |
| `outgoingPublishCount` | `size_t` | Параметр исходного C-объявления. |
| `pIncomingPublishRecords` | `MQTTPubAckInfo_t *` | Параметр исходного C-объявления. |
| `incomingPublishCount` | `size_t` | Параметр исходного C-объявления. |
| `pAckPropsBuf` | `uint8_t *` | Параметр исходного C-объявления. |
| `ackPropsBufLength` | `size_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_InitStatefulQoS ( MQTTContext_t * pContext , MQTTPubAckInfo_t * pOutgoingPublishRecords , size_t outgoingPublishCount , MQTTPubAckInfo_t * pIncomingPublishRecords , size_t incomingPublishCount , uint8_t * pAckPropsBuf , size_t ackPropsBufLength )
```

@[declare_mqtt_initstatefulqos]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_InitStatefulQoS(pContext := input_pContext; pOutgoingPublishRecords := input_pOutgoingPublishRecords; outgoingPublishCount := input_outgoingPublishCount; pIncomingPublishRecords := input_pIncomingPublishRecords; incomingPublishCount := input_incomingPublishCount; pAckPropsBuf := input_pAckPropsBuf; ackPropsBufLength := input_ackPropsBufLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:619](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L619) · [core_mqtt.h:620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L620)


<a id="method-capi_629031c47f1f59fa"></a>
## `MQTT_MatchTopic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pTopicName` | `const char *` | [in] Имя темы для проверки. |
| `topicNameLength` | `const size_t` | [in] Длина имени темы. |
| `pTopicFilter` | `const char *` | [in] Фильтр тем, который необходимо проверить. |
| `topicFilterLength` | `const size_t` | [in] Длина фильтра тем. |
| `pIsMatch` | `bool *` | [out] Если сопоставление выполнено без ошибок, то есть если return value является MQTTSuccess, тогда и только тогда значение в этом parameter является действительным и обновляется. В таком случае, если фильтр темы и имя темы совпадают, этому значению присваивается значение true; в противном случае, если совпадений нет, ему присваивается значение false. |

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

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_MatchTopic(pTopicName := input_pTopicName; topicNameLength := input_topicNameLength; pTopicFilter := input_pTopicFilter; topicFilterLength := input_topicFilterLength; pIsMatch := input_pIsMatch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1383](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1383) · [core_mqtt.h:1431](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1431)


<a id="method-capi_a331a14a130a92ab"></a>
## `MQTT_Ping`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_Ping ( MQTTContext_t * pContext )
```

@[declare_mqtt_ping]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_Ping(pContext := input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1094) · [core_mqtt.h:1095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1095)


<a id="method-capi_c7d4d4533a225913"></a>
## `MQTT_ProcessIncomingPacketTypeAndLength`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pBuffer` | `const uint8_t *` | Параметр исходного C-объявления. |
| `pIndex` | `const size_t *` | Параметр исходного C-объявления. |
| `pIncomingPacket` | `MQTTPacketInfo_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ProcessIncomingPacketTypeAndLength ( const uint8_t * pBuffer , const size_t * pIndex , MQTTPacketInfo_t * pIncomingPacket )
```

@[declare_mqtt_processincomingpackettypeandlength]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ProcessIncomingPacketTypeAndLength(pBuffer := input_pBuffer; pIndex := input_pIndex; pIncomingPacket := input_pIncomingPacket)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1948](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1948) · [core_mqtt_serializer.h:1949](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1949)


<a id="method-capi_1a5922107cc84476"></a>
## `MQTT_ProcessLoop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ProcessLoop ( MQTTContext_t * pContext )
```

@[declare_mqtt_processloop]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ProcessLoop(pContext := input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1293](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1293) · [core_mqtt.h:1294](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1294)


<a id="method-capi_e77f66c41ce981fa"></a>
## `MQTT_Publish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |
| `pPublishInfo` | `const MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_Publish ( MQTTContext_t * pContext , const MQTTPublishInfo_t * pPublishInfo , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_publish]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_Publish(pContext := input_pContext; pPublishInfo := input_pPublishInfo; packetId := input_packetId; pPropertyBuilder := input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1052](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1052) · [core_mqtt.h:1053](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1053)


<a id="method-capi_c7ab69fbaf6e928b"></a>
## `MQTT_PublishToResend`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMqttContext` | `const MQTTContext_t *` | Параметр исходного C-объявления. |
| `pCursor` | `MQTTStateCursor_t *` | Параметр исходного C-объявления. |

```c
uint16_t MQTT_PublishToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor )
```

@[declare_mqtt_publishtoresend]

**Native result:** `uint16_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_PublishToResend(pMqttContext := input_pMqttContext; pCursor := input_pCursor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_state.h:283](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L283) · [core_mqtt_state.h:284](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L284)


<a id="method-capi_33f9218425ddcd0c"></a>
## `MQTT_PubrelToResend`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMqttContext` | `const MQTTContext_t *` | Параметр исходного C-объявления. |
| `pCursor` | `MQTTStateCursor_t *` | Параметр исходного C-объявления. |
| `pState` | `MQTTPublishState_t *` | Параметр исходного C-объявления. |

```c
uint16_t MQTT_PubrelToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor , MQTTPublishState_t * pState )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Native result:** `uint16_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_PubrelToResend(pMqttContext := input_pMqttContext; pCursor := input_pCursor; pState := input_pState)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_state.h:208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L208) · [core_mqtt_state.h:212](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L212)


<a id="method-capi_0d2932f6e9ac996c"></a>
## `MQTT_ReceiveLoop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ReceiveLoop ( MQTTContext_t * pContext )
```

@[declare_mqtt_receiveloop]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ReceiveLoop(pContext := input_pContext)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1368](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1368) · [core_mqtt.h:1369](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1369)


<a id="method-capi_e79566c946346920"></a>
## `MQTT_RemoveStateRecord`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMqttContext` | `const MQTTContext_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_RemoveStateRecord ( const MQTTContext_t * pMqttContext , uint16_t packetId )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_RemoveStateRecord(pMqttContext := input_pMqttContext; packetId := input_packetId)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_state.h:139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L139) · [core_mqtt_state.h:143](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L143)


<a id="method-capi_25cd881128422a01"></a>
## `MQTT_ReserveState`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMqttContext` | `const MQTTContext_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `qos` | `MQTTQoS_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ReserveState ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTQoS_t qos )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ReserveState(pMqttContext := input_pMqttContext; packetId := input_packetId; qos := input_qos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_state.h:77](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L77) · [core_mqtt_state.h:81](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L81)


<a id="method-capi_444d9d9c84ecc699"></a>
## `MQTT_SerializeAck`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pFixedBuffer` | `const MQTTFixedBuffer_t *` | Параметр исходного C-объявления. |
| `packetType` | `uint8_t` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `pAckProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pReasonCode` | `const MQTTSuccessFailReasonCode_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_SerializeAck ( const MQTTFixedBuffer_t * pFixedBuffer , uint8_t packetType , uint16_t packetId , const MQTTPropBuilder_t * pAckProperties , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

@[declare_mqtt_serializeack]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializeAck(pFixedBuffer := input_pFixedBuffer; packetType := input_packetType; packetId := input_packetId; pAckProperties := input_pAckProperties; pReasonCode := input_pReasonCode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1534](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1534) · [core_mqtt_serializer.h:1535](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1535)


<a id="method-capi_a2636d6222da806e"></a>
## `MQTT_SerializeConnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pConnectInfo` | `const MQTTConnectInfo_t *` | Параметр исходного C-объявления. |
| `pWillInfo` | `const MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `pConnectProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pWillProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `remainingLength` | `uint32_t` | Параметр исходного C-объявления. |
| `pFixedBuffer` | `const MQTTFixedBuffer_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_SerializeConnect ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializeconnect]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializeConnect(pConnectInfo := input_pConnectInfo; pWillInfo := input_pWillInfo; pConnectProperties := input_pConnectProperties; pWillProperties := input_pWillProperties; remainingLength := input_remainingLength; pFixedBuffer := input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:931](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L931) · [core_mqtt_serializer.h:932](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L932)


<a id="method-capi_9ee650ab19994f55"></a>
## `MQTT_SerializeDisconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pDisconnectProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `pReasonCode` | `const MQTTSuccessFailReasonCode_t *` | Параметр исходного C-объявления. |
| `remainingLength` | `uint32_t` | Параметр исходного C-объявления. |
| `pFixedBuffer` | `const MQTTFixedBuffer_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_SerializeDisconnect ( const MQTTPropBuilder_t * pDisconnectProperties , const MQTTSuccessFailReasonCode_t * pReasonCode , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializedisconnect]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializeDisconnect(pDisconnectProperties := input_pDisconnectProperties; pReasonCode := input_pReasonCode; remainingLength := input_remainingLength; pFixedBuffer := input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1641) · [core_mqtt_serializer.h:1642](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1642)


<a id="method-capi_27b90dde8054491a"></a>
## `MQTT_SerializeMQTTVec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pAllocatedMem` | `uint8_t *` | Параметр исходного C-объявления. |
| `pVec` | `const MQTTVec_t *` | Параметр исходного C-объявления. |

```c
void MQTT_SerializeMQTTVec ( uint8_t * pAllocatedMem , const MQTTVec_t * pVec )
```

@[declare_mqtt_serializemqttvec]

**Native result:** `void`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializeMQTTVec(pAllocatedMem := input_pAllocatedMem; pVec := input_pVec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1664](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1664) · [core_mqtt.h:1665](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1665)


<a id="method-capi_0689370d10704bef"></a>
## `MQTT_SerializePingreq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pFixedBuffer` | `const MQTTFixedBuffer_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_SerializePingreq ( const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializepingreq]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializePingreq(pFixedBuffer := input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1714](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1714) · [core_mqtt_serializer.h:1715](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1715)


<a id="method-capi_6aa76bec08a441b6"></a>
## `MQTT_SerializePublish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPublishInfo` | `const MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `pPublishProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `remainingLength` | `uint32_t` | Параметр исходного C-объявления. |
| `pFixedBuffer` | `const MQTTFixedBuffer_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_SerializePublish ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializepublish]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublish(pPublishInfo := input_pPublishInfo; pPublishProperties := input_pPublishProperties; packetId := input_packetId; remainingLength := input_remainingLength; pFixedBuffer := input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1374](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1374) · [core_mqtt_serializer.h:1375](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1375)


<a id="method-capi_ea8ea10bc5c8b4b6"></a>
## `MQTT_SerializePublishHeader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPublishInfo` | `const MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `pPublishProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `remainingLength` | `uint32_t` | Параметр исходного C-объявления. |
| `pFixedBuffer` | `const MQTTFixedBuffer_t *` | Параметр исходного C-объявления. |
| `pHeaderSize` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_SerializePublishHeader ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer , size_t * pHeaderSize )
```

@[declare_mqtt_serializepublishheader]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeader(pPublishInfo := input_pPublishInfo; pPublishProperties := input_pPublishProperties; packetId := input_packetId; remainingLength := input_remainingLength; pFixedBuffer := input_pFixedBuffer; pHeaderSize := input_pHeaderSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1479](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1479) · [core_mqtt_serializer.h:1480](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1480)


<a id="method-capi_938530d19bceb4f7"></a>
## `MQTT_SerializePublishHeaderWithoutTopic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPublishInfo` | `const MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `remainingLength` | `uint32_t` | Параметр исходного C-объявления. |
| `pBuffer` | `uint8_t *` | Параметр исходного C-объявления. |
| `headerSize` | `size_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_SerializePublishHeaderWithoutTopic ( const MQTTPublishInfo_t * pPublishInfo , uint32_t remainingLength , uint8_t * pBuffer , size_t * headerSize )
```

@[declare_mqtt_serializepublishheaderwithouttopic]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeaderWithoutTopic(pPublishInfo := input_pPublishInfo; remainingLength := input_remainingLength; pBuffer := input_pBuffer; headerSize := input_headerSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1395](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1395) · [core_mqtt_serializer.h:1396](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1396)


<a id="method-capi_265485ba9a9cc30f"></a>
## `MQTT_SerializeSubscribe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSubscriptionList` | `const MQTTSubscribeInfo_t *` | Параметр исходного C-объявления. |
| `subscriptionCount` | `size_t` | Параметр исходного C-объявления. |
| `pSubscribeProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `remainingLength` | `uint32_t` | Параметр исходного C-объявления. |
| `pFixedBuffer` | `const MQTTFixedBuffer_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_SerializeSubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializesubscribe]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializeSubscribe(pSubscriptionList := input_pSubscriptionList; subscriptionCount := input_subscriptionCount; pSubscribeProperties := input_pSubscribeProperties; packetId := input_packetId; remainingLength := input_remainingLength; pFixedBuffer := input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1081](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1081) · [core_mqtt_serializer.h:1082](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1082)


<a id="method-capi_c4646e035c9f179a"></a>
## `MQTT_SerializeUnsubscribe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSubscriptionList` | `const MQTTSubscribeInfo_t *` | Параметр исходного C-объявления. |
| `subscriptionCount` | `size_t` | Параметр исходного C-объявления. |
| `pUnsubscribeProperties` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `remainingLength` | `uint32_t` | Параметр исходного C-объявления. |
| `pFixedBuffer` | `const MQTTFixedBuffer_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_SerializeUnsubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializeunsubscribe]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SerializeUnsubscribe(pSubscriptionList := input_pSubscriptionList; subscriptionCount := input_subscriptionCount; pUnsubscribeProperties := input_pUnsubscribeProperties; packetId := input_packetId; remainingLength := input_remainingLength; pFixedBuffer := input_pFixedBuffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1231](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1231) · [core_mqtt_serializer.h:1232](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1232)


<a id="method-capi_4d65f54fae9159ac"></a>
## `MQTT_SkipNextProperty`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | [in] pointer на построитель свойств, содержащий свойства. |
| `currentIndex` | `size_t *` | [in,out] pointer на текущий index в buffer свойств. В случае успеха обновляется, чтобы указать на следующее свойство. |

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

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_SkipNextProperty(pPropertyBuilder := input_pPropertyBuilder; currentIndex := input_currentIndex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2545) · [core_mqtt_serializer.h:2611](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2611)


<a id="method-capi_bda955c889a987e4"></a>
## `MQTT_State_strerror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `MQTTPublishState_t` | Параметр исходного C-объявления. |

```c
const char * MQTT_State_strerror ( MQTTPublishState_t state )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_State_strerror(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_state.h:297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L297) · [core_mqtt_state.h:301](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L301)


<a id="method-capi_e18f22aa6bc5b44f"></a>
## `MQTT_Status_strerror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `status` | `MQTTStatus_t` | Параметр исходного C-объявления. |

```c
const char * MQTT_Status_strerror ( MQTTStatus_t status )
```

@[declare_mqtt_status_strerror]

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_Status_strerror(status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1633](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1633) · [core_mqtt.h:1634](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1634)


<a id="method-capi_03699fb2de384032"></a>
## `MQTT_Subscribe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |
| `pSubscriptionList` | `const MQTTSubscribeInfo_t *` | Параметр исходного C-объявления. |
| `subscriptionCount` | `size_t` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_Subscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_subscribe]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_Subscribe(pContext := input_pContext; pSubscriptionList := input_pSubscriptionList; subscriptionCount := input_subscriptionCount; packetId := input_packetId; pPropertyBuilder := input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:972](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L972) · [core_mqtt.h:974](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L974)


<a id="method-capi_24bb9501aa341744"></a>
## `MQTT_Unsubscribe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pContext` | `MQTTContext_t *` | Параметр исходного C-объявления. |
| `pSubscriptionList` | `const MQTTSubscribeInfo_t *` | Параметр исходного C-объявления. |
| `subscriptionCount` | `size_t` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_Unsubscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_unsubscribe]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_Unsubscribe(pContext := input_pContext; pSubscriptionList := input_pSubscriptionList; subscriptionCount := input_subscriptionCount; packetId := input_packetId; pPropertyBuilder := input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt.h:1168](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1168) · [core_mqtt.h:1169](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1169)


<a id="method-capi_bcd4ef9be2a65be0"></a>
## `MQTT_UpdateDuplicatePublishFlag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pHeader` | `uint8_t *` | Параметр исходного C-объявления. |
| `set` | `bool` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_UpdateDuplicatePublishFlag ( uint8_t * pHeader , bool set )
```

@[declare_mqtt_updateduplicatepublishflag]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_UpdateDuplicatePublishFlag(pHeader := input_pHeader; set := input_set)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:1963](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1963) · [core_mqtt_serializer.h:1964](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1964)


<a id="method-capi_636a1cb2ae4111e0"></a>
## `MQTT_UpdateStateAck`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMqttContext` | `const MQTTContext_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `packetType` | `MQTTPubAckType_t` | Параметр исходного C-объявления. |
| `opType` | `MQTTStateOperation_t` | Параметр исходного C-объявления. |
| `pNewState` | `MQTTPublishState_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_UpdateStateAck ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTPublishState_t * pNewState )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStateAck(pMqttContext := input_pMqttContext; packetId := input_packetId; packetType := input_packetType; opType := input_opType; pNewState := input_pNewState)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_state.h:183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L183) · [core_mqtt_state.h:187](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L187)


<a id="method-capi_1e182755fee5f5cd"></a>
## `MQTT_UpdateStatePublish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pMqttContext` | `const MQTTContext_t *` | Параметр исходного C-объявления. |
| `packetId` | `uint16_t` | Параметр исходного C-объявления. |
| `opType` | `MQTTStateOperation_t` | Параметр исходного C-объявления. |
| `qos` | `MQTTQoS_t` | Параметр исходного C-объявления. |
| `pNewState` | `MQTTPublishState_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_UpdateStatePublish ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTStateOperation_t opType , MQTTQoS_t qos , MQTTPublishState_t * pNewState )
```

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStatePublish(pMqttContext := input_pMqttContext; packetId := input_packetId; opType := input_opType; qos := input_qos; pNewState := input_pNewState)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_state.h:118](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L118) · [core_mqtt_state.h:122](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L122)


<a id="method-capi_538191ebd0e4a50f"></a>
## `MQTT_ValidateConnectProperties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `isRequestProblemInfoSet` | `bool *` | Параметр исходного C-объявления. |
| `pPacketMaxSizeValue` | `uint32_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ValidateConnectProperties ( const MQTTPropBuilder_t * pPropertyBuilder , bool * isRequestProblemInfoSet , uint32_t * pPacketMaxSizeValue )
```

@[declare_mqtt_validateconnectproperties]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ValidateConnectProperties(pPropertyBuilder := input_pPropertyBuilder; isRequestProblemInfoSet := input_isRequestProblemInfoSet; pPacketMaxSizeValue := input_pPacketMaxSizeValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2027](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2027) · [core_mqtt_serializer.h:2028](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2028)


<a id="method-capi_9c32cba12688eeba"></a>
## `MQTT_ValidateDisconnectProperties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `connectSessionExpiry` | `uint32_t` | Параметр исходного C-объявления. |
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ValidateDisconnectProperties ( uint32_t connectSessionExpiry , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validatedisconnectproperties]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ValidateDisconnectProperties(connectSessionExpiry := input_connectSessionExpiry; pPropertyBuilder := input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:3166](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3166) · [core_mqtt_serializer.h:3167](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3167)


<a id="method-capi_d0381a9f9e922e05"></a>
## `MQTT_ValidatePublishAckProperties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ValidatePublishAckProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validatepublishackproperties]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(pPropertyBuilder := input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:3094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3094) · [core_mqtt_serializer.h:3095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3095)


<a id="method-capi_b41a2e035354b90f"></a>
## `MQTT_ValidatePublishParams`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPublishInfo` | `const MQTTPublishInfo_t *` | Параметр исходного C-объявления. |
| `retainAvailable` | `uint8_t` | Параметр исходного C-объявления. |
| `maxQos` | `uint8_t` | Параметр исходного C-объявления. |
| `topicAlias` | `uint16_t` | Параметр исходного C-объявления. |
| `maxPacketSize` | `uint32_t` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ValidatePublishParams ( const MQTTPublishInfo_t * pPublishInfo , uint8_t retainAvailable , uint8_t maxQos , uint16_t topicAlias , uint32_t maxPacketSize )
```

@[declare_mqtt_validatepublishparams]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishParams(pPublishInfo := input_pPublishInfo; retainAvailable := input_retainAvailable; maxQos := input_maxQos; topicAlias := input_topicAlias; maxPacketSize := input_maxPacketSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:3078](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3078) · [core_mqtt_serializer.h:3079](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3079)


<a id="method-capi_3be22df7f6a27719"></a>
## `MQTT_ValidatePublishProperties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `serverTopicAliasMax` | `uint16_t` | Параметр исходного C-объявления. |
| `propBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |
| `topicAlias` | `uint16_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ValidatePublishProperties ( uint16_t serverTopicAliasMax , const MQTTPropBuilder_t * propBuilder , uint16_t * topicAlias )
```

@[declare_mqtt_validatepublishproperties]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishProperties(serverTopicAliasMax := input_serverTopicAliasMax; propBuilder := input_propBuilder; topicAlias := input_topicAlias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:3035](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3035) · [core_mqtt_serializer.h:3036](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3036)


<a id="method-capi_b0dfb4fc79c2b83c"></a>
## `MQTT_ValidateSubscribeProperties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `isSubscriptionIdAvailable` | `bool` | Параметр исходного C-объявления. |
| `propBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ValidateSubscribeProperties ( bool isSubscriptionIdAvailable , const MQTTPropBuilder_t * propBuilder )
```

@[declare_mqtt_validatesubscribeproperties]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ValidateSubscribeProperties(isSubscriptionIdAvailable := input_isSubscriptionIdAvailable; propBuilder := input_propBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2476](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2476) · [core_mqtt_serializer.h:2477](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2477)


<a id="method-capi_3e23495357a397c9"></a>
## `MQTT_ValidateUnsubscribeProperties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ValidateUnsubscribeProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validateunsubscribeproperties]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(pPropertyBuilder := input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:3106](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3106) · [core_mqtt_serializer.h:3107](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3107)


<a id="method-capi_de7bafee284594c3"></a>
## `MQTT_ValidateWillProperties`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const MQTTPropBuilder_t *` | Параметр исходного C-объявления. |

```c
MQTTStatus_t MQTT_ValidateWillProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validatewillproperties]

**Native result:** `MQTTStatus_t`.

**Форма вызова:**

```lm2
net\mqtt\coremqtt\MQTT_ValidateWillProperties(pPropertyBuilder := input_pPropertyBuilder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2010](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2010) · [core_mqtt_serializer.h:2011](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2011)


<a id="method-capi_67837a5665a0b094"></a>
## `updateContextWithConnectProps`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pPropBuilder` | `const MQTTPropBuilder_t *` | [in] pointer на построитель свойств, содержащий свойства MQTT. Не должно быть NULL. |
| `pConnectProperties` | `MQTTConnectionProperties_t *` | [out] pointer на structure свойств соединения, которую необходимо обновить. Не должно быть NULL. |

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

**Форма вызова:**

```lm2
net\mqtt\coremqtt\updateContextWithConnectProps(pPropBuilder := input_pPropBuilder; pConnectProperties := input_pConnectProperties)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [core_mqtt_serializer.h:2481](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2481) · [core_mqtt_serializer.h:2517](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2517)
