# control_extra:coremqtt — справка по методам

Закреплённая версия исходников: `5.0.2`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `MQTT_GetPacketId`

В новой сессии MQTT следующий номер пакета равен 1. Запросим номер для отправки сообщения.

```lm2
PacketNumber:
    @net\mqtt\coremqtt\MQTTContext_t: session
    return: uint16_t
    run:
        return: net\mqtt\coremqtt\MQTT_GetPacketId(session)
```

Метод возвращает 1 и продвигает счётчик сессии. Второй вызов на том же объекте даст 2.

[`MQTT_GetPacketId`](#method-capi_587391547ed397fb)

## Практические примеры

- [Проверить фильтры подписки MQTT](#scenario-more_systems_mqtt_topic_filter)

## Примеры вызовов

[`MQTTPropAdd_AuthData`](#worked-capi_9590823e0c0b715a) · [`MQTTPropAdd_MaxPacketSize`](#worked-capi_8ff26d4df14604b6) · [`MQTTPropertyBuilder_Init`](#worked-capi_496dc9102fa575a2) · [`MQTT_CancelCallback`](#worked-capi_199a2d89cd1ea87e)

[`MQTT_CheckConnectStatus`](#worked-capi_df2fdfdc9ff9f04e) · [`MQTT_GetDisconnectPacketSize`](#worked-capi_1c3e6a9551739f29) · [`MQTT_GetPingreqPacketSize`](#worked-capi_f145150c079a04d4) · [`MQTT_GetPublishPacketSize`](#worked-capi_61316868c9086e7e)

[`MQTT_InitConnect`](#worked-capi_113d7732d9142bd0) · [`MQTT_ValidatePublishAckProperties`](#worked-capi_d0381a9f9e922e05) · [`MQTT_ValidateUnsubscribeProperties`](#worked-capi_3e23495357a397c9)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_9590823e0c0b715a"></a>
## `MQTTPropAdd_AuthData`

@[declare_mqttpropadd_authdata]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `authData` | `const: @char` | [in] Pointer на authentication data. |
| `authDataLength` | `size_t` | [in] Длина authentication data; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_AuthData ( MQTTPropBuilder_t * pPropertyBuilder , const char * authData , size_t authDataLength , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_AuthData`](../net.lm2#L27786):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthData(input_pPropertyBuilder input_authData input_authDataLength input_pOptionalMqttPacketType)
```

<a id="worked-capi_9590823e0c0b715a"></a>
**Пример на LMX · `MQTTPropAdd_AuthData`**

Вызовем `MQTTPropAdd_AuthData` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTTPropAdd_AuthData(pPropertyBuilder authData authDataLength pOptionalMqttPacketType)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt_prop_serializer.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-941)

Источник: [core_mqtt_serializer.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2274) · [Адаптер LMX: net.lm2:27773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27773) · [core_mqtt_serializer.h:2275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2275) · [Адаптер LMX: net.lm2:27773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27773) · [core_mqtt_serializer.h:2263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2263) · [Адаптер LMX: net.lm2:27773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27773) · [core_mqtt_serializer.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2264) · [Адаптер LMX: net.lm2:27773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27773) · [core_mqtt_serializer.h:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2265) · [Адаптер LMX: net.lm2:27773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27773) · [core_mqtt_serializer.h:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2262) · [Адаптер LMX: net.lm2:27773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27773)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2275 (coremqtt: MQTTPropAdd_AuthData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2275) · [Адаптер LMX: net.lm2:27773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27773)


<a id="method-capi_d36690a449e2d66d"></a>
## `MQTTPropAdd_AuthMethod`

@[declare_mqttpropadd_authmethod]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `authMethod` | `const: @char` | [in] Pointer на authentication method string. |
| `authMethodLength` | `size_t` | [in] Длина authentication method string; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_AuthMethod ( MQTTPropBuilder_t * pPropertyBuilder , const char * authMethod , size_t authMethodLength , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_AuthMethod`](../net.lm2#L27803):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthMethod(input_pPropertyBuilder input_authMethod input_authMethodLength input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-913)

Источник: [core_mqtt_serializer.h:2250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2250) · [Адаптер LMX: net.lm2:27790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27790) · [core_mqtt_serializer.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2251) · [Адаптер LMX: net.lm2:27790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27790) · [core_mqtt_serializer.h:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2239) · [Адаптер LMX: net.lm2:27790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27790) · [core_mqtt_serializer.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2240) · [Адаптер LMX: net.lm2:27790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27790) · [core_mqtt_serializer.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2241) · [Адаптер LMX: net.lm2:27790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27790) · [core_mqtt_serializer.h:2238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2238) · [Адаптер LMX: net.lm2:27790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27790)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2251 (coremqtt: MQTTPropAdd_AuthMethod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2251) · [Адаптер LMX: net.lm2:27790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27790)


<a id="method-capi_2a3ca48202837f0b"></a>
## `MQTTPropAdd_ContentType`

@[declare_mqttpropadd_contenttype]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `contentType` | `const: @char` | [in] Pointer на content type string. |
| `contentTypeLength` | `size_t` | [in] Длина content type string; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ContentType ( MQTTPropBuilder_t * pPropertyBuilder , const char * contentType , size_t contentTypeLength , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_ContentType`](../net.lm2#L27820):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ContentType(input_pPropertyBuilder input_contentType input_contentTypeLength input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1126)

Источник: [core_mqtt_serializer.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2433) · [Адаптер LMX: net.lm2:27807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27807) · [core_mqtt_serializer.h:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2434) · [Адаптер LMX: net.lm2:27807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27807) · [core_mqtt_serializer.h:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2422) · [Адаптер LMX: net.lm2:27807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27807) · [core_mqtt_serializer.h:2423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2423) · [Адаптер LMX: net.lm2:27807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27807) · [core_mqtt_serializer.h:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2424) · [Адаптер LMX: net.lm2:27807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27807) · [core_mqtt_serializer.h:2421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2421) · [Адаптер LMX: net.lm2:27807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27807)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2434 (coremqtt: MQTTPropAdd_ContentType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2434) · [Адаптер LMX: net.lm2:27807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27807)


<a id="method-capi_d743d891e5e74115"></a>
## `MQTTPropAdd_CorrelationData`

@[declare_mqttpropadd_correlationdata]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `pCorrelationData` | `const: @` | [in] Pointer на correlation data. |
| `correlationLength` | `size_t` | [in] Длина correlation data; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_CorrelationData ( MQTTPropBuilder_t * pPropertyBuilder , const void * pCorrelationData , size_t correlationLength , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_CorrelationData`](../net.lm2#L27872):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_CorrelationData(input_pPropertyBuilder input_pCorrelationData input_correlationLength input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1098)

Источник: [core_mqtt_serializer.h:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2409) · [Адаптер LMX: net.lm2:27859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27859) · [core_mqtt_serializer.h:2410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2410) · [Адаптер LMX: net.lm2:27859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27859) · [core_mqtt_serializer.h:2399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2399) · [Адаптер LMX: net.lm2:27859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27859) · [core_mqtt_serializer.h:2398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2398) · [Адаптер LMX: net.lm2:27859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27859) · [core_mqtt_serializer.h:2400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2400) · [Адаптер LMX: net.lm2:27859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27859) · [core_mqtt_serializer.h:2397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2397) · [Адаптер LMX: net.lm2:27859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27859)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2410 (coremqtt: MQTTPropAdd_CorrelationData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2410) · [Адаптер LMX: net.lm2:27859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27859)


<a id="method-capi_8ff26d4df14604b6"></a>
## `MQTTPropAdd_MaxPacketSize`

@[declare_mqttpropadd_maxpacketsize]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, принимаемый client. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_MaxPacketSize ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t maxPacketSize , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_MaxPacketSize`](../net.lm2#L28013):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(input_pPropertyBuilder input_maxPacketSize input_pOptionalMqttPacketType)
```

<a id="worked-capi_8ff26d4df14604b6"></a>
**Пример на LMX · `MQTTPropAdd_MaxPacketSize`**

Вызовем `MQTTPropAdd_MaxPacketSize` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(pPropertyBuilder maxPacketSize pOptionalMqttPacketType)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt_prop_serializer.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-844)

Источник: [core_mqtt_serializer.h:2161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2161) · [Адаптер LMX: net.lm2:28002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28002) · [core_mqtt_serializer.h:2162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2162) · [Адаптер LMX: net.lm2:28002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28002) · [core_mqtt_serializer.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2151) · [Адаптер LMX: net.lm2:28002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28002) · [core_mqtt_serializer.h:2152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2152) · [Адаптер LMX: net.lm2:28002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28002) · [core_mqtt_serializer.h:2150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2150) · [Адаптер LMX: net.lm2:28002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28002)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2162 (coremqtt: MQTTPropAdd_MaxPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2162) · [Адаптер LMX: net.lm2:28002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28002)


<a id="method-capi_2c930bdfdfc96837"></a>
## `MQTTPropAdd_MessageExpiry`

@[declare_mqttpropadd_messageexpiry]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `messageExpiry` | `uint32_t` | [in] Message Expiry Interval, в секундах. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_MessageExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t messageExpiry , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_MessageExpiry`](../net.lm2#L28028):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MessageExpiry(input_pPropertyBuilder input_messageExpiry input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1004)

Источник: [core_mqtt_serializer.h:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2319) · [Адаптер LMX: net.lm2:28017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28017) · [core_mqtt_serializer.h:2320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2320) · [Адаптер LMX: net.lm2:28017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28017) · [core_mqtt_serializer.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2309) · [Адаптер LMX: net.lm2:28017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28017) · [core_mqtt_serializer.h:2310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2310) · [Адаптер LMX: net.lm2:28017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28017) · [core_mqtt_serializer.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2308) · [Адаптер LMX: net.lm2:28017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28017)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2320 (coremqtt: MQTTPropAdd_MessageExpiry)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2320) · [Адаптер LMX: net.lm2:28017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28017)


<a id="method-capi_b7dfa846bf6e3535"></a>
## `MQTTPropAdd_PayloadFormat`

@[declare_mqttpropadd_payloadformat]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `payloadFormat` | `native_bool` | [in] Boolean, задающий payload format (true для UTF-8, false для bytes без указанного format). |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_PayloadFormat ( MQTTPropBuilder_t * pPropertyBuilder , bool payloadFormat , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_PayloadFormat`](../net.lm2#L27889):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_PayloadFormat(input_pPropertyBuilder input_payloadFormat input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-989)

Источник: [core_mqtt_serializer.h:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2297) · [Адаптер LMX: net.lm2:27877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27877) · [core_mqtt_serializer.h:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2298) · [Адаптер LMX: net.lm2:27877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27877) · [core_mqtt_serializer.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2288) · [Адаптер LMX: net.lm2:27877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27877) · [core_mqtt_serializer.h:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2286) · [Адаптер LMX: net.lm2:27877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27877) · [core_mqtt_serializer.h:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2287) · [Адаптер LMX: net.lm2:27877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27877)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2298 (coremqtt: MQTTPropAdd_PayloadFormat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2298) · [Адаптер LMX: net.lm2:27877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27877)


<a id="method-capi_a6358408d2ebaee5"></a>
## `MQTTPropAdd_ReasonString`

@[declare_mqttpropadd_reasonstring]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `pReasonString` | `const: @char` | [in] Pointer на reason string. |
| `reasonStringLength` | `size_t` | [in] Длина reason string; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ReasonString ( MQTTPropBuilder_t * pPropertyBuilder , const char * pReasonString , size_t reasonStringLength , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_ReasonString`](../net.lm2#L27837):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReasonString(input_pPropertyBuilder input_pReasonString input_reasonStringLength input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1154)

Источник: [core_mqtt_serializer.h:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2457) · [Адаптер LMX: net.lm2:27824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27824) · [core_mqtt_serializer.h:2458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2458) · [Адаптер LMX: net.lm2:27824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27824) · [core_mqtt_serializer.h:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2448) · [Адаптер LMX: net.lm2:27824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27824) · [core_mqtt_serializer.h:2445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2445) · [Адаптер LMX: net.lm2:27824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27824) · [core_mqtt_serializer.h:2446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2446) · [Адаптер LMX: net.lm2:27824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27824) · [core_mqtt_serializer.h:2447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2447) · [Адаптер LMX: net.lm2:27824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27824)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2458 (coremqtt: MQTTPropAdd_ReasonString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2458) · [Адаптер LMX: net.lm2:27824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27824)


<a id="method-capi_2f2fc5cf39ceddfb"></a>
## `MQTTPropAdd_ReceiveMax`

@[declare_mqttpropadd_receivemax]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `receiveMax` | `uint16_t` | [in] Максимальное число QoS 1 и QoS 2 messages, допускаемых к одновременному приёму. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ReceiveMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t receiveMax , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_ReceiveMax`](../net.lm2#L27967):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReceiveMax(input_pPropertyBuilder input_receiveMax input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-819)

Источник: [core_mqtt_serializer.h:2139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2139) · [Адаптер LMX: net.lm2:27955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27955) · [core_mqtt_serializer.h:2140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2140) · [Адаптер LMX: net.lm2:27955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27955) · [core_mqtt_serializer.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2130) · [Адаптер LMX: net.lm2:27955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27955) · [core_mqtt_serializer.h:2127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2127) · [Адаптер LMX: net.lm2:27955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27955) · [core_mqtt_serializer.h:2128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2128) · [Адаптер LMX: net.lm2:27955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27955)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2140 (coremqtt: MQTTPropAdd_ReceiveMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2140) · [Адаптер LMX: net.lm2:27955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27955)


<a id="method-capi_b537bf9daa59358a"></a>
## `MQTTPropAdd_RequestProbInfo`

@[declare_mqttpropadd_requestprobinfo]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `requestProblemInfo` | `native_bool` | [in] Boolean, указывающий, запрашивается ли problem information. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_RequestProbInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestProblemInfo , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_RequestProbInfo`](../net.lm2#L27904):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestProbInfo(input_pPropertyBuilder input_requestProblemInfo input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-898)

Источник: [core_mqtt_serializer.h:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2227) · [Адаптер LMX: net.lm2:27893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27893) · [core_mqtt_serializer.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2228) · [Адаптер LMX: net.lm2:27893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27893) · [core_mqtt_serializer.h:2218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2218) · [Адаптер LMX: net.lm2:27893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27893) · [core_mqtt_serializer.h:2216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2216) · [Адаптер LMX: net.lm2:27893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27893) · [core_mqtt_serializer.h:2217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2217) · [Адаптер LMX: net.lm2:27893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27893)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2228 (coremqtt: MQTTPropAdd_RequestProbInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2228) · [Адаптер LMX: net.lm2:27893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27893)


<a id="method-capi_0e6d8357c5b44597"></a>
## `MQTTPropAdd_RequestRespInfo`

@[declare_mqttpropadd_requestrespinfo]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `requestResponseInfo` | `native_bool` | [in] Boolean, указывающий, запрашивается ли response information. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_RequestRespInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestResponseInfo , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_RequestRespInfo`](../net.lm2#L27919):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestRespInfo(input_pPropertyBuilder input_requestResponseInfo input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-883)

Источник: [core_mqtt_serializer.h:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2205) · [Адаптер LMX: net.lm2:27908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27908) · [core_mqtt_serializer.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2206) · [Адаптер LMX: net.lm2:27908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27908) · [core_mqtt_serializer.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2196) · [Адаптер LMX: net.lm2:27908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27908) · [core_mqtt_serializer.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2194) · [Адаптер LMX: net.lm2:27908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27908) · [core_mqtt_serializer.h:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2195) · [Адаптер LMX: net.lm2:27908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27908)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2206 (coremqtt: MQTTPropAdd_RequestRespInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2206) · [Адаптер LMX: net.lm2:27908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27908)


<a id="method-capi_62aad1d266c3c4bf"></a>
## `MQTTPropAdd_ResponseTopic`

@[declare_mqttpropadd_responsetopic]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `responseTopic` | `const: @char` | [in] Pointer на response topic string. |
| `responseTopicLength` | `size_t` | [in] Длина response topic string; должна быть меньше 65 536. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ResponseTopic ( MQTTPropBuilder_t * pPropertyBuilder , const char * responseTopic , size_t responseTopicLength , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_ResponseTopic`](../net.lm2#L27854):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ResponseTopic(input_pPropertyBuilder input_responseTopic input_responseTopicLength input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1055)

Источник: [core_mqtt_serializer.h:2386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2386) · [Адаптер LMX: net.lm2:27841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27841) · [core_mqtt_serializer.h:2387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2387) · [Адаптер LMX: net.lm2:27841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27841) · [core_mqtt_serializer.h:2377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2377) · [Адаптер LMX: net.lm2:27841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27841) · [core_mqtt_serializer.h:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2374) · [Адаптер LMX: net.lm2:27841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27841) · [core_mqtt_serializer.h:2375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2375) · [Адаптер LMX: net.lm2:27841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27841) · [core_mqtt_serializer.h:2376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2376) · [Адаптер LMX: net.lm2:27841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27841)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2387 (coremqtt: MQTTPropAdd_ResponseTopic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2387) · [Адаптер LMX: net.lm2:27841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27841)


<a id="method-capi_020adaadf5d8cbec"></a>
## `MQTTPropAdd_SessionExpiry`

@[declare_mqttpropadd_sessionexpiry]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `sessionExpiry` | `uint32_t` | [in] Session Expiry Interval, в секундах. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type для проверки; NULL отключает проверку packet type. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_SessionExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t sessionExpiry , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_SessionExpiry`](../net.lm2#L28043):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SessionExpiry(input_pPropertyBuilder input_sessionExpiry input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-805)

Источник: [core_mqtt_serializer.h:2116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2116) · [Адаптер LMX: net.lm2:28032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28032) · [core_mqtt_serializer.h:2117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2117) · [Адаптер LMX: net.lm2:28032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28032) · [core_mqtt_serializer.h:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2108) · [Адаптер LMX: net.lm2:28032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28032) · [core_mqtt_serializer.h:2106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2106) · [Адаптер LMX: net.lm2:28032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28032) · [core_mqtt_serializer.h:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2107) · [Адаптер LMX: net.lm2:28032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28032)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2117 (coremqtt: MQTTPropAdd_SessionExpiry)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2117) · [Адаптер LMX: net.lm2:28032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28032)


<a id="method-capi_f2eeb239943134d3"></a>
## `MQTTPropAdd_SubscriptionId`

@[declare_mqttpropadd_subscriptionid]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на property builder, в который добавляется Subscription Identifier; NULL не допускается. |
| `subscriptionId` | `uint32_t` | [in] Добавляемое значение Subscription Identifier; должно быть больше 0. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_SubscriptionId ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t subscriptionId , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_SubscriptionId`](../net.lm2#L28059):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SubscriptionId(input_pPropertyBuilder input_subscriptionId input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-615)

Источник: [core_mqtt_serializer.h:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2073) · [Адаптер LMX: net.lm2:28047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28047) · [core_mqtt_serializer.h:2074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2074) · [Адаптер LMX: net.lm2:28047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28047) · [core_mqtt_serializer.h:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2043) · [Адаптер LMX: net.lm2:28047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28047) · [core_mqtt_serializer.h:2038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2038) · [Адаптер LMX: net.lm2:28047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28047) · [core_mqtt_serializer.h:2041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2041) · [Адаптер LMX: net.lm2:28047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28047)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2074 (coremqtt: MQTTPropAdd_SubscriptionId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2074) · [Адаптер LMX: net.lm2:28047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28047)


<a id="method-capi_ad3351b550a5c591"></a>
## `MQTTPropAdd_TopicAlias`

@[declare_mqttpropadd_topicalias]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `topicAlias` | `uint16_t` | [in] Значение topic alias. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_TopicAlias ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAlias , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_TopicAlias`](../net.lm2#L27997):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAlias(input_pPropertyBuilder input_topicAlias input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1030)

Источник: [core_mqtt_serializer.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2363) · [Адаптер LMX: net.lm2:27986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27986) · [core_mqtt_serializer.h:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2364) · [Адаптер LMX: net.lm2:27986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27986) · [core_mqtt_serializer.h:2354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2354) · [Адаптер LMX: net.lm2:27986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27986) · [core_mqtt_serializer.h:2352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2352) · [Адаптер LMX: net.lm2:27986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27986) · [core_mqtt_serializer.h:2353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2353) · [Адаптер LMX: net.lm2:27986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27986)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2364 (coremqtt: MQTTPropAdd_TopicAlias)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2364) · [Адаптер LMX: net.lm2:27986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27986)


<a id="method-capi_c776ab01a844035e"></a>
## `MQTTPropAdd_TopicAliasMax`

@[declare_mqttpropadd_topicaliasmax]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `topicAliasMax` | `uint16_t` | [in] Максимальное значение topic alias, принимаемое client. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_TopicAliasMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAliasMax , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_TopicAliasMax`](../net.lm2#L27982):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAliasMax(input_pPropertyBuilder input_topicAliasMax input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-869)

Источник: [core_mqtt_serializer.h:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2183) · [Адаптер LMX: net.lm2:27971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27971) · [core_mqtt_serializer.h:2184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2184) · [Адаптер LMX: net.lm2:27971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27971) · [core_mqtt_serializer.h:2174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2174) · [Адаптер LMX: net.lm2:27971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27971) · [core_mqtt_serializer.h:2172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2172) · [Адаптер LMX: net.lm2:27971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27971) · [core_mqtt_serializer.h:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2173) · [Адаптер LMX: net.lm2:27971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27971)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2184 (coremqtt: MQTTPropAdd_TopicAliasMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2184) · [Адаптер LMX: net.lm2:27971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27971)


<a id="method-capi_30ec8b5e42c644d0"></a>
## `MQTTPropAdd_UserProp`

@[declare_mqttpropadd_userprop]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `userProperty` | `const: @MQTTUserProperty_t` | [in] User Property, которое требуется добавить. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_UserProp ( MQTTPropBuilder_t * pPropertyBuilder , const MQTTUserProperty_t * userProperty , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_UserProp`](../net.lm2#L27935):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_UserProp(input_pPropertyBuilder input_userProperty input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-694)

Источник: [core_mqtt_serializer.h:2095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2095) · [Адаптер LMX: net.lm2:27924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27924) · [core_mqtt_serializer.h:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2096) · [Адаптер LMX: net.lm2:27924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27924) · [core_mqtt_serializer.h:2086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2086) · [Адаптер LMX: net.lm2:27924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27924) · [core_mqtt_serializer.h:2084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2084) · [Адаптер LMX: net.lm2:27924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27924) · [core_mqtt_serializer.h:2085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2085) · [Адаптер LMX: net.lm2:27924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27924)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2096 (coremqtt: MQTTPropAdd_UserProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2096) · [Адаптер LMX: net.lm2:27924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27924)


<a id="method-capi_5d34096de6257af0"></a>
## `MQTTPropAdd_WillDelayInterval`

@[declare_mqttpropadd_willdelayinterval]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer на структуру property builder. |
| `willDelayInterval` | `uint32_t` | [in] Will Delay Interval, в секундах. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Необязательный MQTT packet type: если он указан, проверяется допустимость добавляемого property для этого типа. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_WillDelayInterval ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t willDelayInterval , const uint8_t * pOptionalMqttPacketType )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropAdd_WillDelayInterval`](../net.lm2#L28074):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_WillDelayInterval(input_pPropertyBuilder input_willDelayInterval input_pOptionalMqttPacketType)
```

**Реализация C:** [core_mqtt_prop_serializer.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1017)

Источник: [core_mqtt_serializer.h:2341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2341) · [Адаптер LMX: net.lm2:28063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28063) · [core_mqtt_serializer.h:2342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2342) · [Адаптер LMX: net.lm2:28063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28063) · [core_mqtt_serializer.h:2332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2332) · [Адаптер LMX: net.lm2:28063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28063) · [core_mqtt_serializer.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2330) · [Адаптер LMX: net.lm2:28063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28063) · [core_mqtt_serializer.h:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2331) · [Адаптер LMX: net.lm2:28063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28063)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2342 (coremqtt: MQTTPropAdd_WillDelayInterval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2342) · [Адаптер LMX: net.lm2:28063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28063)


<a id="method-capi_4df13b8cc858d3dd"></a>
## `MQTTPropGet_AssignedClientId`

@[declare_mqttpropget_assignedclientid]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pClientId` | `const: @@char` | [out] Место записи назначенного client identifier string. |
| `pClientIdLength` | `@size_t` | [out] Место записи длины client identifier. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AssignedClientId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pClientId , size_t * pClientIdLength )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_AssignedClientId`](../net.lm2#L28493):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AssignedClientId(input_pPropertyBuilder input_currentIndex input_pClientId input_pClientIdLength)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-668)

Источник: [core_mqtt_serializer.h:2721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2721) · [Адаптер LMX: net.lm2:28480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28480) · [core_mqtt_serializer.h:2722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2722) · [Адаптер LMX: net.lm2:28480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28480) · [core_mqtt_serializer.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2714) · [Адаптер LMX: net.lm2:28480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28480) · [core_mqtt_serializer.h:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2715) · [Адаптер LMX: net.lm2:28480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28480) · [core_mqtt_serializer.h:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2716) · [Адаптер LMX: net.lm2:28480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28480) · [core_mqtt_serializer.h:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2713) · [Адаптер LMX: net.lm2:28480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2722 (coremqtt: MQTTPropGet_AssignedClientId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2722) · [Адаптер LMX: net.lm2:28480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28480)


<a id="method-capi_f5d4a3ead5ec06ac"></a>
## `MQTTPropGet_AuthData`

@[declare_mqttpropget_authdata]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pAuthData` | `const: @@char` | [out] Место записи authentication data. |
| `pAuthDataLen` | `@size_t` | [out] Место записи длины authentication data. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AuthData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthData , size_t * pAuthDataLen )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_AuthData`](../net.lm2#L28459):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthData(input_pPropertyBuilder input_currentIndex input_pAuthData input_pAuthDataLen)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-763)

Источник: [core_mqtt_serializer.h:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2891) · [Адаптер LMX: net.lm2:28446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28446) · [core_mqtt_serializer.h:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2892) · [Адаптер LMX: net.lm2:28446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28446) · [core_mqtt_serializer.h:2884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2884) · [Адаптер LMX: net.lm2:28446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28446) · [core_mqtt_serializer.h:2885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2885) · [Адаптер LMX: net.lm2:28446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28446) · [core_mqtt_serializer.h:2886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2886) · [Адаптер LMX: net.lm2:28446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28446) · [core_mqtt_serializer.h:2883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2883) · [Адаптер LMX: net.lm2:28446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28446)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2892 (coremqtt: MQTTPropGet_AuthData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2892) · [Адаптер LMX: net.lm2:28446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28446)


<a id="method-capi_66dfc5b4549f9771"></a>
## `MQTTPropGet_AuthMethod`

@[declare_mqttpropget_authmethod]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pAuthMethod` | `const: @@char` | [out] Место записи authentication method string. |
| `pAuthMethodLen` | `@size_t` | [out] Место записи длины authentication method. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AuthMethod ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthMethod , size_t * pAuthMethodLen )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_AuthMethod`](../net.lm2#L28476):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthMethod(input_pPropertyBuilder input_currentIndex input_pAuthMethod input_pAuthMethodLen)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-753)

Источник: [core_mqtt_serializer.h:2873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2873) · [Адаптер LMX: net.lm2:28463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28463) · [core_mqtt_serializer.h:2874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2874) · [Адаптер LMX: net.lm2:28463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28463) · [core_mqtt_serializer.h:2866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2866) · [Адаптер LMX: net.lm2:28463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28463) · [core_mqtt_serializer.h:2867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2867) · [Адаптер LMX: net.lm2:28463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28463) · [core_mqtt_serializer.h:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2868) · [Адаптер LMX: net.lm2:28463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28463) · [core_mqtt_serializer.h:2865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2865) · [Адаптер LMX: net.lm2:28463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28463)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2874 (coremqtt: MQTTPropGet_AuthMethod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2874) · [Адаптер LMX: net.lm2:28463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28463)


<a id="method-capi_1bce9e276fbf2c61"></a>
## `MQTTPropGet_ContentType`

@[declare_mqttpropget_contenttype]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer на property builder, содержащий properties. |
| `currentIndex` | `@size_t` | [in,out] Pointer на текущий index в property buffer; при успехе сдвигается за property. |
| `pContentType` | `const: @@char` | [out] Место записи извлечённой Content Type string. |
| `pContentTypeLength` | `@size_t` | [out] Место записи длины Content Type string. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ContentType ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pContentType , size_t * pContentTypeLength )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ContentType`](../net.lm2#L28510):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ContentType(input_pPropertyBuilder input_currentIndex input_pContentType input_pContentTypeLength)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-872)

Источник: [core_mqtt_serializer.h:3014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3014) · [Адаптер LMX: net.lm2:28497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28497) · [core_mqtt_serializer.h:3015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3015) · [Адаптер LMX: net.lm2:28497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28497) · [core_mqtt_serializer.h:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3006) · [Адаптер LMX: net.lm2:28497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28497) · [core_mqtt_serializer.h:3008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3008) · [Адаптер LMX: net.lm2:28497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28497) · [core_mqtt_serializer.h:3009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3009) · [Адаптер LMX: net.lm2:28497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28497) · [core_mqtt_serializer.h:3005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3005) · [Адаптер LMX: net.lm2:28497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28497)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3015 (coremqtt: MQTTPropGet_ContentType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3015) · [Адаптер LMX: net.lm2:28497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28497)


<a id="method-capi_994fcabe5bca3fc0"></a>
## `MQTTPropGet_CorrelationData`

@[declare_mqttpropget_correlationdata]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pCorrelationData` | `const: @@char` | [out] Место записи correlation data. |
| `pCorrelationDataLength` | `@size_t` | [out] Место записи длины correlation data. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_CorrelationData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pCorrelationData , size_t * pCorrelationDataLength )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_CorrelationData`](../net.lm2#L28527):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_CorrelationData(input_pPropertyBuilder input_currentIndex input_pCorrelationData input_pCorrelationDataLength)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-810)

Источник: [core_mqtt_serializer.h:2975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2975) · [Адаптер LMX: net.lm2:28514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28514) · [core_mqtt_serializer.h:2976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2976) · [Адаптер LMX: net.lm2:28514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28514) · [core_mqtt_serializer.h:2968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2968) · [Адаптер LMX: net.lm2:28514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28514) · [core_mqtt_serializer.h:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2969) · [Адаптер LMX: net.lm2:28514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28514) · [core_mqtt_serializer.h:2970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2970) · [Адаптер LMX: net.lm2:28514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28514) · [core_mqtt_serializer.h:2967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2967) · [Адаптер LMX: net.lm2:28514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28514)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2976 (coremqtt: MQTTPropGet_CorrelationData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2976) · [Адаптер LMX: net.lm2:28514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28514)


<a id="method-capi_313dd111494ea9cf"></a>
## `MQTTPropGet_MaxPacketSize`

@[declare_mqttpropget_maxpacketsize]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pMaxPacketSize` | `@uint32_t` | [out] Место записи максимального размера packet, в байтах. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MaxPacketSize ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMaxPacketSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_MaxPacketSize`](../net.lm2#L28688):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxPacketSize(input_pPropertyBuilder input_currentIndex input_pMaxPacketSize)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-659)

Источник: [core_mqtt_serializer.h:2704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2704) · [Адаптер LMX: net.lm2:28677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28677) · [core_mqtt_serializer.h:2705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2705) · [Адаптер LMX: net.lm2:28677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28677) · [core_mqtt_serializer.h:2698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2698) · [Адаптер LMX: net.lm2:28677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28677) · [core_mqtt_serializer.h:2699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2699) · [Адаптер LMX: net.lm2:28677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28677) · [core_mqtt_serializer.h:2697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2697) · [Адаптер LMX: net.lm2:28677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28677)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2705 (coremqtt: MQTTPropGet_MaxPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2705) · [Адаптер LMX: net.lm2:28677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28677)


<a id="method-capi_afeb82016f0cac8d"></a>
## `MQTTPropGet_MaxQos`

@[declare_mqttpropget_maxqos]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pMaxQos` | `@uint8_t` | [out] Место записи максимального уровня QoS: 0, 1 или 2. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MaxQos ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pMaxQos )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_MaxQos`](../net.lm2#L28749):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxQos(input_pPropertyBuilder input_currentIndex input_pMaxQos)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-641)

Источник: [core_mqtt_serializer.h:2672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2672) · [Адаптер LMX: net.lm2:28738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28738) · [core_mqtt_serializer.h:2673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2673) · [Адаптер LMX: net.lm2:28738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28738) · [core_mqtt_serializer.h:2666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2666) · [Адаптер LMX: net.lm2:28738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28738) · [core_mqtt_serializer.h:2667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2667) · [Адаптер LMX: net.lm2:28738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28738) · [core_mqtt_serializer.h:2665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2665) · [Адаптер LMX: net.lm2:28738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28738)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2673 (coremqtt: MQTTPropGet_MaxQos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2673) · [Адаптер LMX: net.lm2:28738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28738)


<a id="method-capi_6c4768da95a75b52"></a>
## `MQTTPropGet_MessageExpiryInterval`

@[declare_mqttpropget_messageexpiryinterval]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pMessageExpiry` | `@uint32_t` | [out] Место записи message expiry interval, в секундах. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MessageExpiryInterval ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMessageExpiry )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_MessageExpiryInterval`](../net.lm2#L28703):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MessageExpiryInterval(input_pPropertyBuilder input_currentIndex input_pMessageExpiry)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-782)

Источник: [core_mqtt_serializer.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2924) · [Адаптер LMX: net.lm2:28692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28692) · [core_mqtt_serializer.h:2925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2925) · [Адаптер LMX: net.lm2:28692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28692) · [core_mqtt_serializer.h:2918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2918) · [Адаптер LMX: net.lm2:28692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28692) · [core_mqtt_serializer.h:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2919) · [Адаптер LMX: net.lm2:28692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28692) · [core_mqtt_serializer.h:2917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2917) · [Адаптер LMX: net.lm2:28692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28692)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2925 (coremqtt: MQTTPropGet_MessageExpiryInterval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2925) · [Адаптер LMX: net.lm2:28692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28692)


<a id="method-capi_8b36683648f32e7d"></a>
## `MQTTPropGet_PayloadFormatIndicator`

@[declare_mqttpropget_payloadformatindicator]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pPayloadFormat` | `@uint8_t` | [out] Место записи payload format indicator: 0 — unspecified, 1 — UTF-8. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_PayloadFormatIndicator ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pPayloadFormat )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_PayloadFormatIndicator`](../net.lm2#L28764):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_PayloadFormatIndicator(input_pPropertyBuilder input_currentIndex input_pPayloadFormat)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-773)

Источник: [core_mqtt_serializer.h:2908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2908) · [Адаптер LMX: net.lm2:28753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28753) · [core_mqtt_serializer.h:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2909) · [Адаптер LMX: net.lm2:28753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28753) · [core_mqtt_serializer.h:2902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2902) · [Адаптер LMX: net.lm2:28753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28753) · [core_mqtt_serializer.h:2903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2903) · [Адаптер LMX: net.lm2:28753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28753) · [core_mqtt_serializer.h:2901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2901) · [Адаптер LMX: net.lm2:28753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28753)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2909 (coremqtt: MQTTPropGet_PayloadFormatIndicator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2909) · [Адаптер LMX: net.lm2:28753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28753)


<a id="method-capi_af2ceab6c9c14cd1"></a>
## `MQTTPropGet_ReasonString`

@[declare_mqttpropget_reasonstring]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pReasonString` | `const: @@char` | [out] Место записи reason string. |
| `pReasonStringLength` | `@size_t` | [out] Место записи длины reason string. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ReasonString ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pReasonString , size_t * pReasonStringLength )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ReasonString`](../net.lm2#L28544):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReasonString(input_pPropertyBuilder input_currentIndex input_pReasonString input_pReasonStringLength)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-687)

Источник: [core_mqtt_serializer.h:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2755) · [Адаптер LMX: net.lm2:28531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28531) · [core_mqtt_serializer.h:2756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2756) · [Адаптер LMX: net.lm2:28531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28531) · [core_mqtt_serializer.h:2748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2748) · [Адаптер LMX: net.lm2:28531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28531) · [core_mqtt_serializer.h:2747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2747) · [Адаптер LMX: net.lm2:28531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28531) · [core_mqtt_serializer.h:2749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2749) · [Адаптер LMX: net.lm2:28531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28531) · [core_mqtt_serializer.h:2750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2750) · [Адаптер LMX: net.lm2:28531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28531)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2756 (coremqtt: MQTTPropGet_ReasonString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2756) · [Адаптер LMX: net.lm2:28531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28531)


<a id="method-capi_ceb36551d122890d"></a>
## `MQTTPropGet_ReceiveMax`

@[declare_mqttpropget_receivemax]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pReceiveMax` | `@uint16_t` | [out] Место записи Receive Maximum. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ReceiveMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pReceiveMax )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ReceiveMax`](../net.lm2#L28627):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReceiveMax(input_pPropertyBuilder input_currentIndex input_pReceiveMax)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-632)

Источник: [core_mqtt_serializer.h:2656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2656) · [Адаптер LMX: net.lm2:28616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28616) · [core_mqtt_serializer.h:2657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2657) · [Адаптер LMX: net.lm2:28616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28616) · [core_mqtt_serializer.h:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2650) · [Адаптер LMX: net.lm2:28616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28616) · [core_mqtt_serializer.h:2649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2649) · [Адаптер LMX: net.lm2:28616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28616) · [core_mqtt_serializer.h:2651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2651) · [Адаптер LMX: net.lm2:28616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28616)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2657 (coremqtt: MQTTPropGet_ReceiveMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2657) · [Адаптер LMX: net.lm2:28616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28616)


<a id="method-capi_7085adc8c382cab7"></a>
## `MQTTPropGet_ResponseInfo`

@[declare_mqttpropget_responseinfo]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pResponseInfo` | `const: @@char` | [out] Место записи response information string. |
| `pResponseInfoLength` | `@size_t` | [out] Место записи длины response information. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ResponseInfo ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseInfo , size_t * pResponseInfoLength )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ResponseInfo`](../net.lm2#L28561):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseInfo(input_pPropertyBuilder input_currentIndex input_pResponseInfo input_pResponseInfoLength)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-733)

Источник: [core_mqtt_serializer.h:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2837) · [Адаптер LMX: net.lm2:28548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28548) · [core_mqtt_serializer.h:2838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2838) · [Адаптер LMX: net.lm2:28548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28548) · [core_mqtt_serializer.h:2830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2830) · [Адаптер LMX: net.lm2:28548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28548) · [core_mqtt_serializer.h:2829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2829) · [Адаптер LMX: net.lm2:28548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28548) · [core_mqtt_serializer.h:2831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2831) · [Адаптер LMX: net.lm2:28548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28548) · [core_mqtt_serializer.h:2832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2832) · [Адаптер LMX: net.lm2:28548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28548)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2838 (coremqtt: MQTTPropGet_ResponseInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2838) · [Адаптер LMX: net.lm2:28548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28548)


<a id="method-capi_718501402e74148a"></a>
## `MQTTPropGet_ResponseTopic`

@[declare_mqttpropget_responsetopic]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pResponseTopic` | `const: @@char` | [out] Место записи response topic string. |
| `pResponseTopicLength` | `@size_t` | [out] Место записи длины response topic. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ResponseTopic ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseTopic , size_t * pResponseTopicLength )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ResponseTopic`](../net.lm2#L28578):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseTopic(input_pPropertyBuilder input_currentIndex input_pResponseTopic input_pResponseTopicLength)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-800)

Источник: [core_mqtt_serializer.h:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2957) · [Адаптер LMX: net.lm2:28565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28565) · [core_mqtt_serializer.h:2958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2958) · [Адаптер LMX: net.lm2:28565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28565) · [core_mqtt_serializer.h:2950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2950) · [Адаптер LMX: net.lm2:28565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28565) · [core_mqtt_serializer.h:2949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2949) · [Адаптер LMX: net.lm2:28565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28565) · [core_mqtt_serializer.h:2951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2951) · [Адаптер LMX: net.lm2:28565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28565) · [core_mqtt_serializer.h:2952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2952) · [Адаптер LMX: net.lm2:28565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28565)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2958 (coremqtt: MQTTPropGet_ResponseTopic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2958) · [Адаптер LMX: net.lm2:28565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28565)


<a id="method-capi_4df11d3c4cb3970e"></a>
## `MQTTPropGet_RetainAvailable`

@[declare_mqttpropget_retainavailable]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pRetainAvailable` | `@uint8_t` | [out] Место записи Retain Available flag: 0 или 1. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_RetainAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pRetainAvailable )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_RetainAvailable`](../net.lm2#L28779):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_RetainAvailable(input_pPropertyBuilder input_currentIndex input_pRetainAvailable)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-650)

Источник: [core_mqtt_serializer.h:2688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2688) · [Адаптер LMX: net.lm2:28768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28768) · [core_mqtt_serializer.h:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2689) · [Адаптер LMX: net.lm2:28768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28768) · [core_mqtt_serializer.h:2682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2682) · [Адаптер LMX: net.lm2:28768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28768) · [core_mqtt_serializer.h:2681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2681) · [Адаптер LMX: net.lm2:28768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28768) · [core_mqtt_serializer.h:2683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2683) · [Адаптер LMX: net.lm2:28768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28768)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2689 (coremqtt: MQTTPropGet_RetainAvailable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2689) · [Адаптер LMX: net.lm2:28768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28768)


<a id="method-capi_de796e6810948947"></a>
## `MQTTPropGet_ServerKeepAlive`

@[declare_mqttpropget_serverkeepalive]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pServerKeepAlive` | `@uint16_t` | [out] Место записи server keep alive interval, в секундах. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ServerKeepAlive ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pServerKeepAlive )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ServerKeepAlive`](../net.lm2#L28642):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerKeepAlive(input_pPropertyBuilder input_currentIndex input_pServerKeepAlive)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-724)

Источник: [core_mqtt_serializer.h:2820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2820) · [Адаптер LMX: net.lm2:28631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28631) · [core_mqtt_serializer.h:2821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2821) · [Адаптер LMX: net.lm2:28631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28631) · [core_mqtt_serializer.h:2814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2814) · [Адаптер LMX: net.lm2:28631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28631) · [core_mqtt_serializer.h:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2813) · [Адаптер LMX: net.lm2:28631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28631) · [core_mqtt_serializer.h:2815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2815) · [Адаптер LMX: net.lm2:28631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28631)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2821 (coremqtt: MQTTPropGet_ServerKeepAlive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2821) · [Адаптер LMX: net.lm2:28631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28631)


<a id="method-capi_fa824fe3a138a975"></a>
## `MQTTPropGet_ServerRef`

@[declare_mqttpropget_serverref]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pServerRef` | `const: @@char` | [out] Место записи server reference string. |
| `pServerRefLength` | `@size_t` | [out] Место записи длины server reference. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ServerRef ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pServerRef , size_t * pServerRefLength )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_ServerRef`](../net.lm2#L28595):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerRef(input_pPropertyBuilder input_currentIndex input_pServerRef input_pServerRefLength)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-743)

Источник: [core_mqtt_serializer.h:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2855) · [Адаптер LMX: net.lm2:28582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28582) · [core_mqtt_serializer.h:2856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2856) · [Адаптер LMX: net.lm2:28582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28582) · [core_mqtt_serializer.h:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2848) · [Адаптер LMX: net.lm2:28582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28582) · [core_mqtt_serializer.h:2847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2847) · [Адаптер LMX: net.lm2:28582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28582) · [core_mqtt_serializer.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2849) · [Адаптер LMX: net.lm2:28582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28582) · [core_mqtt_serializer.h:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2850) · [Адаптер LMX: net.lm2:28582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28582)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2856 (coremqtt: MQTTPropGet_ServerRef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2856) · [Адаптер LMX: net.lm2:28582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28582)


<a id="method-capi_37af41d7ad40d16b"></a>
## `MQTTPropGet_SessionExpiry`

@[declare_mqttpropget_sessionexpiry]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pSessionExpiry` | `@uint32_t` | [out] Место записи session expiry interval, в секундах. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SessionExpiry ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSessionExpiry )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_SessionExpiry`](../net.lm2#L28718):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SessionExpiry(input_pPropertyBuilder input_currentIndex input_pSessionExpiry)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-623)

Источник: [core_mqtt_serializer.h:2640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2640) · [Адаптер LMX: net.lm2:28707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28707) · [core_mqtt_serializer.h:2641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2641) · [Адаптер LMX: net.lm2:28707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28707) · [core_mqtt_serializer.h:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2634) · [Адаптер LMX: net.lm2:28707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28707) · [core_mqtt_serializer.h:2633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2633) · [Адаптер LMX: net.lm2:28707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28707) · [core_mqtt_serializer.h:2635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2635) · [Адаптер LMX: net.lm2:28707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28707)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2641 (coremqtt: MQTTPropGet_SessionExpiry)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2641) · [Адаптер LMX: net.lm2:28707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28707)


<a id="method-capi_223da0a4e30d4087"></a>
## `MQTTPropGet_SharedSubAvailable`

@[declare_mqttpropget_sharedsubavailable]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pSharedSubAvailable` | `@uint8_t` | [out] Место записи Shared Subscription Available flag: 0 или 1. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SharedSubAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSharedSubAvailable )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_SharedSubAvailable`](../net.lm2#L28794):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SharedSubAvailable(input_pPropertyBuilder input_currentIndex input_pSharedSubAvailable)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-715)

Источник: [core_mqtt_serializer.h:2804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2804) · [Адаптер LMX: net.lm2:28783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28783) · [core_mqtt_serializer.h:2805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2805) · [Адаптер LMX: net.lm2:28783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28783) · [core_mqtt_serializer.h:2798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2798) · [Адаптер LMX: net.lm2:28783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28783) · [core_mqtt_serializer.h:2797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2797) · [Адаптер LMX: net.lm2:28783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28783) · [core_mqtt_serializer.h:2799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2799) · [Адаптер LMX: net.lm2:28783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28783)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2805 (coremqtt: MQTTPropGet_SharedSubAvailable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2805) · [Адаптер LMX: net.lm2:28783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28783)


<a id="method-capi_aa57318c129bd9f3"></a>
## `MQTTPropGet_SubsIdAvailable`

@[declare_mqttpropget_subsidavailable]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pSubsIdAvailable` | `@uint8_t` | [out] Место записи Subscription Identifier Available flag: 0 или 1. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SubsIdAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSubsIdAvailable )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_SubsIdAvailable`](../net.lm2#L28809):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubsIdAvailable(input_pPropertyBuilder input_currentIndex input_pSubsIdAvailable)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-706)

Источник: [core_mqtt_serializer.h:2788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2788) · [Адаптер LMX: net.lm2:28798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28798) · [core_mqtt_serializer.h:2789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2789) · [Адаптер LMX: net.lm2:28798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28798) · [core_mqtt_serializer.h:2782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2782) · [Адаптер LMX: net.lm2:28798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28798) · [core_mqtt_serializer.h:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2781) · [Адаптер LMX: net.lm2:28798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28798) · [core_mqtt_serializer.h:2783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2783) · [Адаптер LMX: net.lm2:28798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2789 (coremqtt: MQTTPropGet_SubsIdAvailable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2789) · [Адаптер LMX: net.lm2:28798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28798)


<a id="method-capi_c647db9401085c99"></a>
## `MQTTPropGet_SubscriptionId`

@[declare_mqttpropget_subscriptionid]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pSubscriptionId` | `@uint32_t` | [out] Место записи subscription identifier в формате variable byte integer. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SubscriptionId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSubscriptionId )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_SubscriptionId`](../net.lm2#L28733):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubscriptionId(input_pPropertyBuilder input_currentIndex input_pSubscriptionId)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-820)

Источник: [core_mqtt_serializer.h:2992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2992) · [Адаптер LMX: net.lm2:28722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28722) · [core_mqtt_serializer.h:2993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2993) · [Адаптер LMX: net.lm2:28722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28722) · [core_mqtt_serializer.h:2986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2986) · [Адаптер LMX: net.lm2:28722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28722) · [core_mqtt_serializer.h:2985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2985) · [Адаптер LMX: net.lm2:28722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28722) · [core_mqtt_serializer.h:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2987) · [Адаптер LMX: net.lm2:28722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28722)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2993 (coremqtt: MQTTPropGet_SubscriptionId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2993) · [Адаптер LMX: net.lm2:28722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28722)


<a id="method-capi_51b14ea12f0a4d41"></a>
## `MQTTPropGet_TopicAlias`

@[declare_mqttpropget_topicalias]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pTopicAlias` | `@uint16_t` | [out] Место записи topic alias. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_TopicAlias ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAlias )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_TopicAlias`](../net.lm2#L28672):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAlias(input_pPropertyBuilder input_currentIndex input_pTopicAlias)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-791)

Источник: [core_mqtt_serializer.h:2940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2940) · [Адаптер LMX: net.lm2:28661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28661) · [core_mqtt_serializer.h:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2941) · [Адаптер LMX: net.lm2:28661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28661) · [core_mqtt_serializer.h:2934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2934) · [Адаптер LMX: net.lm2:28661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28661) · [core_mqtt_serializer.h:2933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2933) · [Адаптер LMX: net.lm2:28661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28661) · [core_mqtt_serializer.h:2935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2935) · [Адаптер LMX: net.lm2:28661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28661)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2941 (coremqtt: MQTTPropGet_TopicAlias)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2941) · [Адаптер LMX: net.lm2:28661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28661)


<a id="method-capi_50ab2678c1a342fa"></a>
## `MQTTPropGet_TopicAliasMax`

@[declare_mqttpropget_topicaliasmax]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pTopicAliasMax` | `@uint16_t` | [out] Место записи максимального значения topic alias. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_TopicAliasMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAliasMax )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_TopicAliasMax`](../net.lm2#L28657):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAliasMax(input_pPropertyBuilder input_currentIndex input_pTopicAliasMax)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-678)

Источник: [core_mqtt_serializer.h:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2738) · [Адаптер LMX: net.lm2:28646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28646) · [core_mqtt_serializer.h:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2739) · [Адаптер LMX: net.lm2:28646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28646) · [core_mqtt_serializer.h:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2732) · [Адаптер LMX: net.lm2:28646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28646) · [core_mqtt_serializer.h:2731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2731) · [Адаптер LMX: net.lm2:28646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28646) · [core_mqtt_serializer.h:2733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2733) · [Адаптер LMX: net.lm2:28646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28646)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2739 (coremqtt: MQTTPropGet_TopicAliasMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2739) · [Адаптер LMX: net.lm2:28646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28646)


<a id="method-capi_49382cee898c331d"></a>
## `MQTTPropGet_UserProp`

@[declare_mqttpropget_userprop]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pUserProperty` | `@MQTTUserProperty_t` | [out] Место записи key-value pair из user property. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_UserProp ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , MQTTUserProperty_t * pUserProperty )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_UserProp`](../net.lm2#L28611):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_UserProp(input_pPropertyBuilder input_currentIndex input_pUserProperty)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-566)

Источник: [core_mqtt_serializer.h:2624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2624) · [Адаптер LMX: net.lm2:28600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28600) · [core_mqtt_serializer.h:2625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2625) · [Адаптер LMX: net.lm2:28600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28600) · [core_mqtt_serializer.h:2618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2618) · [Адаптер LMX: net.lm2:28600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28600) · [core_mqtt_serializer.h:2617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2617) · [Адаптер LMX: net.lm2:28600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28600) · [core_mqtt_serializer.h:2619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2619) · [Адаптер LMX: net.lm2:28600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28600)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2625 (coremqtt: MQTTPropGet_UserProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2625) · [Адаптер LMX: net.lm2:28600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28600)


<a id="method-capi_7bce458e30f97dc3"></a>
## `MQTTPropGet_WildcardId`

@[declare_mqttpropget_wildcardid]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder, из которого извлекается property. |
| `currentIndex` | `@size_t` | [in,out] Текущий index в buffer property builder; при успехе сдвигается к следующему property. |
| `pWildcardAvailable` | `@uint8_t` | [out] Место записи Wildcard Subscription Available flag: 0 или 1. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_WildcardId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pWildcardAvailable )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropGet_WildcardId`](../net.lm2#L28824):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_WildcardId(input_pPropertyBuilder input_currentIndex input_pWildcardAvailable)
```

**Реализация C:** [core_mqtt_prop_deserializer.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-697)

Источник: [core_mqtt_serializer.h:2772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2772) · [Адаптер LMX: net.lm2:28813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28813) · [core_mqtt_serializer.h:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2773) · [Адаптер LMX: net.lm2:28813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28813) · [core_mqtt_serializer.h:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2766) · [Адаптер LMX: net.lm2:28813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28813) · [core_mqtt_serializer.h:2765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2765) · [Адаптер LMX: net.lm2:28813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28813) · [core_mqtt_serializer.h:2767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2767) · [Адаптер LMX: net.lm2:28813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28813)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2773 (coremqtt: MQTTPropGet_WildcardId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2773) · [Адаптер LMX: net.lm2:28813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28813)


<a id="method-capi_496dc9102fa575a2"></a>
## `MQTTPropertyBuilder_Init`

@[declare_mqttpropertybuilder_init]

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

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTTPropertyBuilder_Init`](../net.lm2#L27950):**

```lm2
net\mqtt\coremqtt\MQTTPropertyBuilder_Init(input_pPropertyBuilder input_buffer input_length)
```

<a id="worked-capi_496dc9102fa575a2"></a>
**Пример на LMX · `MQTTPropertyBuilder_Init`**

Вызовем `MQTTPropertyBuilder_Init` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTTPropertyBuilder_Init(pPropertyBuilder buffer length)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt_serializer.c:5044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5044)

Источник: [core_mqtt_serializer.h:1996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1996) · [Адаптер LMX: net.lm2:27940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27940) · [core_mqtt_serializer.h:1997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1997) · [Адаптер LMX: net.lm2:27940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27940) · [core_mqtt_serializer.h:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1989) · [Адаптер LMX: net.lm2:27940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27940) · [core_mqtt_serializer.h:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1990) · [Адаптер LMX: net.lm2:27940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27940) · [core_mqtt_serializer.h:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1988) · [Адаптер LMX: net.lm2:27940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27940)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1997 (coremqtt: MQTTPropertyBuilder_Init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1997) · [Адаптер LMX: net.lm2:27940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27940)


<a id="method-capi_7c8d14d19559ee84"></a>
## `MQTT_CalculateStateAck`

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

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

**Нативный результат:** `MQTTPublishState_t`.

**Форма вызова [`MQTT_CalculateStateAck`](../net.lm2#L27527):**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStateAck(input_packetType input_opType input_qos)
```

**Реализация C:** [core_mqtt_state.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-654)

Источник: [core_mqtt_state.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-158) · [Адаптер LMX: net.lm2:27517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27517) · [core_mqtt_state.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:27517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27517) · [core_mqtt_state.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-152) · [Адаптер LMX: net.lm2:27517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27517) · [core_mqtt_state.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-151) · [Адаптер LMX: net.lm2:27517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27517) · [core_mqtt_state.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-153) · [Адаптер LMX: net.lm2:27517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27517)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:162 (coremqtt: MQTT_CalculateStateAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:27517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27517)


<a id="method-capi_a4fb5bb74c01c85d"></a>
## `MQTT_CalculateStatePublish`

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opType` | `MQTTStateOperation_t` | [in] Направление: Send или Receive. |
| `qos` | `MQTTQoS_t` | [in] 0, 1 или 2. |

**Тип результата LMX:** `MQTTPublishState_t`.

```c
MQTTPublishState_t MQTT_CalculateStatePublish ( MQTTStateOperation_t opType , MQTTQoS_t qos )
```

**Нативный результат:** `MQTTPublishState_t`.

**Форма вызова [`MQTT_CalculateStatePublish`](../net.lm2#L27540):**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStatePublish(input_opType input_qos)
```

**Реализация C:** [core_mqtt_state.c:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-851)

Источник: [core_mqtt_state.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:27532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27532) · [core_mqtt_state.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:27532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27532) · [core_mqtt_state.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:27532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27532) · [core_mqtt_state.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:27532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27532)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:100 (coremqtt: MQTT_CalculateStatePublish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:27532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27532)


<a id="method-capi_199a2d89cd1ea87e"></a>
## `MQTT_CancelCallback`

@[declare_mqtt_cancelcallback]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `const: @MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] Packet ID неподтверждённой публикации. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_CancelCallback ( const MQTTContext_t * pContext , uint16_t packetId )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_CancelCallback`](../net.lm2#L28157):**

```lm2
net\mqtt\coremqtt\MQTT_CancelCallback(input_pContext input_packetId)
```

<a id="worked-capi_199a2d89cd1ea87e"></a>
**Пример на LMX · `MQTT_CancelCallback`**

Вызовем `MQTT_CancelCallback` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_CancelCallback(pContext packetId)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt.c:4353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4353)

Источник: [core_mqtt.h:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1076) · [Адаптер LMX: net.lm2:28149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28149) · [core_mqtt.h:1077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1077) · [Адаптер LMX: net.lm2:28149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28149) · [core_mqtt.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1070) · [Адаптер LMX: net.lm2:28149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28149) · [core_mqtt.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1071) · [Адаптер LMX: net.lm2:28149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1077 (coremqtt: MQTT_CancelCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1077) · [Адаптер LMX: net.lm2:28149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28149)


<a id="method-capi_df2fdfdc9ff9f04e"></a>
## `MQTT_CheckConnectStatus`

@[declare_mqtt_checkconnectstatus]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `const: @MQTTContext_t` | [in] Инициализированный MQTT context. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_CheckConnectStatus ( const MQTTContext_t * pContext )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_CheckConnectStatus`](../net.lm2#L29173):**

```lm2
net\mqtt\coremqtt\MQTT_CheckConnectStatus(input_pContext)
```

<a id="worked-capi_df2fdfdc9ff9f04e"></a>
**Пример на LMX · `MQTT_CheckConnectStatus`**

Вызовем `MQTT_CheckConnectStatus` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_CheckConnectStatus(pContext)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt.c:4385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4385)

Источник: [core_mqtt.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-735) · [Адаптер LMX: net.lm2:29167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29167) · [core_mqtt.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-736) · [Адаптер LMX: net.lm2:29167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29167) · [core_mqtt.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-728) · [Адаптер LMX: net.lm2:29167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29167)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:736 (coremqtt: MQTT_CheckConnectStatus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-736) · [Адаптер LMX: net.lm2:29167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29167)


<a id="method-capi_9c0abddd63d2f0e4"></a>
## `MQTT_Connect`

@[declare_mqtt_connect]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pConnectInfo` | `const: @MQTTConnectInfo_t` | [in] Сведения о MQTT CONNECT packet. |
| `pWillInfo` | `const: @MQTTPublishInfo_t` | [in] Last Will and Testament; NULL, если он не используется. |
| `timeoutMs` | `uint32_t` | [in] Максимальное время ожидания CONNACK, в миллисекундах. При 0 используются retries, заданные MQTT_MAX_CONNACK_RECEIVE_RETRY_COUNT. |
| `pSessionPresent` | `@native_bool` | [out] Место записи признака предыдущей session: true, если она существовала, иначе false. Значимо при установлении соединения без clean session. |
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |
| `pWillPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Will Properties, отправляемые в исходящем packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Connect ( MQTTContext_t * pContext , const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , uint32_t timeoutMs , bool * pSessionPresent , MQTTPropBuilder_t * pPropertyBuilder , const MQTTPropBuilder_t * pWillPropertyBuilder )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Connect`](../net.lm2#L27682):**

```lm2
net\mqtt\coremqtt\MQTT_Connect(input_pContext input_pConnectInfo input_pWillInfo input_timeoutMs input_pSessionPresent input_pPropertyBuilder input_pWillPropertyBuilder)
```

**Реализация C:** [core_mqtt.c:4426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4426)

Источник: [core_mqtt.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-897) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661) · [core_mqtt.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-898) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661) · [core_mqtt.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-759) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661) · [core_mqtt.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-758) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661) · [core_mqtt.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-765) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661) · [core_mqtt.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-767) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661) · [core_mqtt.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-760) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661) · [core_mqtt.h:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-766) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661) · [core_mqtt.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-762) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:898 (coremqtt: MQTT_Connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-898) · [Адаптер LMX: net.lm2:27661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27661)


<a id="method-capi_9364256606c4f124"></a>
## `MQTT_DeserializeAck`

@[declare_mqtt_deserializeack]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIncomingPacket` | `const: @MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t, содержащий buffer. |
| `pPacketId` | `@uint16_t` | [out] Packet ID, извлечённый из buffer. |
| `pReasonCode` | `@MQTTReasonCodeInfo_t` | [out] Структура для reason codes из ACK packet — status успеха или ошибки соответствующего request. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] Структура для deserialized acknowledgment properties; принимает MQTT v5.0 properties из ACK packet. |
| `pConnectProperties` | `const: @MQTTConnectionProperties_t` | [in] Структура для deserialized CONNECT/CONNACK properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeAck ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTReasonCodeInfo_t * pReasonCode , MQTTPropBuilder_t * pPropBuffer , const MQTTConnectionProperties_t * pConnectProperties )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_DeserializeAck`](../net.lm2#L28336):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeAck(input_pIncomingPacket input_pPacketId input_pReasonCode input_pPropBuffer input_pConnectProperties)
```

**Реализация C:** [core_mqtt_serializer.c:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4747)

Источник: [core_mqtt_serializer.h:1837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1837) · [Адаптер LMX: net.lm2:28319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28319) · [core_mqtt_serializer.h:1838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1838) · [Адаптер LMX: net.lm2:28319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28319) · [core_mqtt_serializer.h:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1803) · [Адаптер LMX: net.lm2:28319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28319) · [core_mqtt_serializer.h:1797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1797) · [Адаптер LMX: net.lm2:28319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28319) · [core_mqtt_serializer.h:1798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1798) · [Адаптер LMX: net.lm2:28319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28319) · [core_mqtt_serializer.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1801) · [Адаптер LMX: net.lm2:28319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28319) · [core_mqtt_serializer.h:1799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1799) · [Адаптер LMX: net.lm2:28319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28319)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1838 (coremqtt: MQTT_DeserializeAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1838) · [Адаптер LMX: net.lm2:28319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28319)


<a id="method-capi_c2e44f110d6ae810"></a>
## `MQTT_DeserializeConnAck`

@[declare_mqtt_deserializeconnack]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIncomingPacket` | `const: @MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t, содержащий buffer. |
| `pSessionPresent` | `@native_bool` | [out] Boolean flag из CONNACK, указывающий наличие session. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] Структура для deserialized acknowledgment properties; принимает MQTT v5.0 properties из ACK packet. |
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [in,out] Структура для deserialized CONNECT/CONNACK properties; NULL не допускается. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeConnAck ( const MQTTPacketInfo_t * pIncomingPacket , bool * pSessionPresent , MQTTPropBuilder_t * pPropBuffer , MQTTConnectionProperties_t * pConnectProperties )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_DeserializeConnAck`](../net.lm2#L28260):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeConnAck(input_pIncomingPacket input_pSessionPresent input_pPropBuffer input_pConnectProperties)
```

**Реализация C:** [core_mqtt_serializer.c:4677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4677)

Источник: [core_mqtt_serializer.h:1857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1857) · [Адаптер LMX: net.lm2:28246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28246) · [core_mqtt_serializer.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1858) · [Адаптер LMX: net.lm2:28246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28246) · [core_mqtt_serializer.h:1852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1852) · [Адаптер LMX: net.lm2:28246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28246) · [core_mqtt_serializer.h:1848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1848) · [Адаптер LMX: net.lm2:28246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28246) · [core_mqtt_serializer.h:1850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1850) · [Адаптер LMX: net.lm2:28246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28246) · [core_mqtt_serializer.h:1849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1849) · [Адаптер LMX: net.lm2:28246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28246)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1858 (coremqtt: MQTT_DeserializeConnAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1858) · [Адаптер LMX: net.lm2:28246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28246)


<a id="method-capi_bd30f87c1b39ba8a"></a>
## `MQTT_DeserializeDisconnect`

@[declare_mqtt_deserializedisconnect]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPacket` | `const: @MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t, содержащий buffer. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, допускаемый client. |
| `pDisconnectInfo` | `@MQTTReasonCodeInfo_t` | [out] Структура с DISCONNECT reason code. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] MQTTPropBuilder_t для записи deserialized properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeDisconnect ( const MQTTPacketInfo_t * pPacket , uint32_t maxPacketSize , MQTTReasonCodeInfo_t * pDisconnectInfo , MQTTPropBuilder_t * pPropBuffer )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_DeserializeDisconnect`](../net.lm2#L28353):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeDisconnect(input_pPacket input_maxPacketSize input_pDisconnectInfo input_pPropBuffer)
```

**Реализация C:** [core_mqtt_serializer.c:5952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5952)

Источник: [core_mqtt_serializer.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3208) · [Адаптер LMX: net.lm2:28341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28341) · [core_mqtt_serializer.h:3209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3209) · [Адаптер LMX: net.lm2:28341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28341) · [core_mqtt_serializer.h:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3175) · [Адаптер LMX: net.lm2:28341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28341) · [core_mqtt_serializer.h:3176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3176) · [Адаптер LMX: net.lm2:28341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28341) · [core_mqtt_serializer.h:3174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3174) · [Адаптер LMX: net.lm2:28341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28341) · [core_mqtt_serializer.h:3177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3177) · [Адаптер LMX: net.lm2:28341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28341)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3209 (coremqtt: MQTT_DeserializeDisconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3209) · [Адаптер LMX: net.lm2:28341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28341)


<a id="method-capi_69ffa011f7f90bc5"></a>
## `MQTT_DeserializePublish`

@[declare_mqtt_deserializepublish]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIncomingPacket` | `const: @MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t, содержащий buffer. |
| `pPacketId` | `@uint16_t` | [out] Packet ID, извлечённый из buffer. |
| `pPublishInfo` | `@MQTTPublishInfo_t` | [out] Структура со сведениями о publish. |
| `propBuffer` | `@MQTTPropBuilder_t` | [in] Buffer для хранения properties. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet. |
| `topicAliasMax` | `uint16_t` | [in] Максимальный topic alias из CONNECT packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializePublish ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTPublishInfo_t * pPublishInfo , MQTTPropBuilder_t * propBuffer , uint32_t maxPacketSize , uint16_t topicAliasMax )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_DeserializePublish`](../net.lm2#L28314):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializePublish(input_pIncomingPacket input_pPacketId input_pPublishInfo input_propBuffer input_maxPacketSize input_topicAliasMax)
```

**Реализация C:** [core_mqtt_serializer.c:4625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4625)

Источник: [core_mqtt_serializer.h:1785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1785) · [Адаптер LMX: net.lm2:28298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28298) · [core_mqtt_serializer.h:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1786) · [Адаптер LMX: net.lm2:28298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28298) · [core_mqtt_serializer.h:1725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1725) · [Адаптер LMX: net.lm2:28298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28298) · [core_mqtt_serializer.h:1721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1721) · [Адаптер LMX: net.lm2:28298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28298) · [core_mqtt_serializer.h:1722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1722) · [Адаптер LMX: net.lm2:28298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28298) · [core_mqtt_serializer.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1723) · [Адаптер LMX: net.lm2:28298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28298) · [core_mqtt_serializer.h:1724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1724) · [Адаптер LMX: net.lm2:28298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28298) · [core_mqtt_serializer.h:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1726) · [Адаптер LMX: net.lm2:28298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28298)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1786 (coremqtt: MQTT_DeserializePublish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1786) · [Адаптер LMX: net.lm2:28298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28298)


<a id="method-capi_8afa7f80f26697ca"></a>
## `MQTT_Disconnect`

@[declare_mqtt_disconnect]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context с установленным соединением. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |
| `pReasonCode` | `const: @MQTTSuccessFailReasonCode_t` | [in] Необязательный reason code для DISCONNECT packet; при NULL reason code не отправляется. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Disconnect ( MQTTContext_t * pContext , const MQTTPropBuilder_t * pPropertyBuilder , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Disconnect`](../net.lm2#L27698):**

```lm2
net\mqtt\coremqtt\MQTT_Disconnect(input_pContext input_pPropertyBuilder input_pReasonCode)
```

**Реализация C:** [core_mqtt.c:5060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5060)

Источник: [core_mqtt.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1222) · [Адаптер LMX: net.lm2:27687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27687) · [core_mqtt.h:1223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1223) · [Адаптер LMX: net.lm2:27687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27687) · [core_mqtt.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1179) · [Адаптер LMX: net.lm2:27687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27687) · [core_mqtt.h:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1180) · [Адаптер LMX: net.lm2:27687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27687) · [core_mqtt.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1181) · [Адаптер LMX: net.lm2:27687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27687)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1223 (coremqtt: MQTT_Disconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1223) · [Адаптер LMX: net.lm2:27687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27687)


<a id="method-capi_9a52b004f97be573"></a>
## `MQTT_GetAckPacketSize`

@[declare_mqtt_getackpacketsize]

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

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetAckPacketSize`](../net.lm2#L29061):**

```lm2
net\mqtt\coremqtt\MQTT_GetAckPacketSize(input_pRemainingLength input_pPacketSize input_maxPacketSize input_ackPropertyLength)
```

**Реализация C:** [core_mqtt_serializer.c:5808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5808)

Источник: [core_mqtt_serializer.h:3147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3147) · [Адаптер LMX: net.lm2:29049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29049) · [core_mqtt_serializer.h:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3148) · [Адаптер LMX: net.lm2:29049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29049) · [core_mqtt_serializer.h:3118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3118) · [Адаптер LMX: net.lm2:29049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29049) · [core_mqtt_serializer.h:3117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3117) · [Адаптер LMX: net.lm2:29049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29049) · [core_mqtt_serializer.h:3116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3116) · [Адаптер LMX: net.lm2:29049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29049) · [core_mqtt_serializer.h:3115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3115) · [Адаптер LMX: net.lm2:29049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3148 (coremqtt: MQTT_GetAckPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3148) · [Адаптер LMX: net.lm2:29049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29049)


<a id="method-capi_268ae07e5f160dd7"></a>
## `MQTT_GetBytesInMQTTVec`

@[declare_mqtt_getbytesinmqttvec]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pVec` | `const: @MQTTVec_t` | [in] MQTTVec pointer, переданный пользовательскому callback MQTTStorePacketForRetransmit; NULL не допускается. |
| `pOutput` | `@size_t` | [out] Число байтов в vector; значение valid только при status MQTTSuccess. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetBytesInMQTTVec ( const MQTTVec_t * pVec , size_t * pOutput )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetBytesInMQTTVec`](../net.lm2#L29044):**

```lm2
net\mqtt\coremqtt\MQTT_GetBytesInMQTTVec(input_pVec input_pOutput)
```

**Реализация C:** [core_mqtt.c:5551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5551)

Источник: [core_mqtt.h:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1650) · [Адаптер LMX: net.lm2:29034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29034) · [core_mqtt.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1651) · [Адаптер LMX: net.lm2:29034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29034) · [core_mqtt.h:1643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1643) · [Адаптер LMX: net.lm2:29034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29034) · [core_mqtt.h:1641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1641) · [Адаптер LMX: net.lm2:29034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29034)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1651 (coremqtt: MQTT_GetBytesInMQTTVec)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1651) · [Адаптер LMX: net.lm2:29034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29034)


<a id="method-capi_1c723857b704eeea"></a>
## `MQTT_GetConnectPacketSize`

@[declare_mqtt_getconnectpacketsize]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pConnectInfo` | `const: @MQTTConnectInfo_t` | [in] Параметры MQTT CONNECT packet. |
| `pWillInfo` | `const: @MQTTPublishInfo_t` | [in] Last Will and Testament; NULL, если он не используется. |
| `pConnectProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT CONNECT properties builder; NULL, если он не используется. |
| `pWillProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT Will properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT CONNECT packet. |
| `pPacketSize` | `@uint32_t` | [out] Полный размер MQTT CONNECT packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetConnectPacketSize ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetConnectPacketSize`](../net.lm2#L28095):**

```lm2
net\mqtt\coremqtt\MQTT_GetConnectPacketSize(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_pRemainingLength input_pPacketSize)
```

**Реализация C:** [core_mqtt_serializer.c:3124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3124)

Источник: [core_mqtt_serializer.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-860) · [Адаптер LMX: net.lm2:28079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28079) · [core_mqtt_serializer.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-861) · [Адаптер LMX: net.lm2:28079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28079) · [core_mqtt_serializer.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-812) · [Адаптер LMX: net.lm2:28079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28079) · [core_mqtt_serializer.h:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-814) · [Адаптер LMX: net.lm2:28079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28079) · [core_mqtt_serializer.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-817) · [Адаптер LMX: net.lm2:28079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28079) · [core_mqtt_serializer.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-816) · [Адаптер LMX: net.lm2:28079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28079) · [core_mqtt_serializer.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-813) · [Адаптер LMX: net.lm2:28079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28079) · [core_mqtt_serializer.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-815) · [Адаптер LMX: net.lm2:28079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28079)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:861 (coremqtt: MQTT_GetConnectPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-861) · [Адаптер LMX: net.lm2:28079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28079)


<a id="method-capi_1c3e6a9551739f29"></a>
## `MQTT_GetDisconnectPacketSize`

@[declare_mqtt_getdisconnectpacketsize]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDisconnectProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT DISCONNECT properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT DISCONNECT packet. |
| `pPacketSize` | `@uint32_t` | [out] Размер MQTT DISCONNECT packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, допускаемый server. |
| `pReasonCode` | `const: @MQTTSuccessFailReasonCode_t` | [in] Reason code завершения соединения; NULL допустим, только если properties также NULL. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetDisconnectPacketSize ( const MQTTPropBuilder_t * pDisconnectProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetDisconnectPacketSize`](../net.lm2#L28845):**

```lm2
net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(input_pDisconnectProperties input_pRemainingLength input_pPacketSize input_maxPacketSize input_pReasonCode)
```

<a id="worked-capi_1c3e6a9551739f29"></a>
**Пример на LMX · `MQTT_GetDisconnectPacketSize`**

Вызовем `MQTT_GetDisconnectPacketSize` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(pDisconnectProperties pRemainingLength pPacketSize maxPacketSize pReasonCode)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt_serializer.c:4365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4365)

Источник: [core_mqtt_serializer.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1579) · [Адаптер LMX: net.lm2:28829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28829) · [core_mqtt_serializer.h:1580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1580) · [Адаптер LMX: net.lm2:28829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28829) · [core_mqtt_serializer.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1549) · [Адаптер LMX: net.lm2:28829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28829) · [core_mqtt_serializer.h:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1545) · [Адаптер LMX: net.lm2:28829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28829) · [core_mqtt_serializer.h:1548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1548) · [Адаптер LMX: net.lm2:28829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28829) · [core_mqtt_serializer.h:1550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1550) · [Адаптер LMX: net.lm2:28829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28829) · [core_mqtt_serializer.h:1547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1547) · [Адаптер LMX: net.lm2:28829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28829)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1580 (coremqtt: MQTT_GetDisconnectPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1580) · [Адаптер LMX: net.lm2:28829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28829)


<a id="method-capi_507192d317d912c5"></a>
## `MQTT_GetIncomingPacketTypeAndLength`

@[declare_mqtt_getincomingpackettypeandlength]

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

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetIncomingPacketTypeAndLength`](../net.lm2#L27556):**

```lm2
net\mqtt\coremqtt\MQTT_GetIncomingPacketTypeAndLength(input_readFunc input_pNetworkContext input_pIncomingPacket)
```

**Реализация C:** [core_mqtt_serializer.c:4859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4859)

Источник: [core_mqtt_serializer.h:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1924) · [Адаптер LMX: net.lm2:27545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27545) · [core_mqtt_serializer.h:1925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1925) · [Адаптер LMX: net.lm2:27545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27545) · [core_mqtt_serializer.h:1873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1873) · [Адаптер LMX: net.lm2:27545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27545) · [core_mqtt_serializer.h:1872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1872) · [Адаптер LMX: net.lm2:27545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27545) · [core_mqtt_serializer.h:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1871) · [Адаптер LMX: net.lm2:27545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27545)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1925 (coremqtt: MQTT_GetIncomingPacketTypeAndLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1925) · [Адаптер LMX: net.lm2:27545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27545)


<a id="method-capi_b1fbea9814f0582d"></a>
## `MQTT_GetNextPropertyType`

Получите type свойства по текущему index в конструкторе свойств.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Конструктор свойств, содержащий свойства. |
| `currentIndex` | `const: @size_t` | [in] Текущий index в buffer построителя свойств. |
| `property` | `@uint8_t` | [out] pointer для хранения идентификатора type свойства. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetNextPropertyType ( const MQTTPropBuilder_t * pPropertyBuilder , const size_t * currentIndex , uint8_t * property )
```

**Результат:** #MQTTSuccess, если type свойства получен и действителен;
#MQTTBadParameter, если переданы недопустимые parameter, index выходит за пределы или type свойства не распознан.

**Форма вызова [`MQTT_GetNextPropertyType`](../net.lm2#L28370):**

```lm2
net\mqtt\coremqtt\MQTT_GetNextPropertyType(input_pPropertyBuilder input_currentIndex input_property)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function извлекает byte идентификатора свойства по указанному index и проверяет, что это распознанный type свойства MQTT v5. index не увеличивается с помощью этой function — используйте соответствующую function MQTTPropGet_* для получения значения свойства и продвижения index.

предупреждение: при переборе свойств в цикле каждое свойство, возвращаемое этой function, должно быть использовано путем вызова соответствующей function MQTTPropGet_* или #MQTT_SkipNextProperty. Если этого не сделать, index останется неизменным, что приведет к бесконечному циклу.

</details>

**Реализация C:** [core_mqtt_prop_deserializer.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-386)

Источник: [core_mqtt_serializer.h:2520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2520) · [Адаптер LMX: net.lm2:28358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28358) · [core_mqtt_serializer.h:2541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2541) · [Адаптер LMX: net.lm2:28358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28358)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2541 (coremqtt: MQTT_GetNextPropertyType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2541) · [Адаптер LMX: net.lm2:28358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28358)


<a id="method-capi_587391547ed397fb"></a>
## `MQTT_GetPacketId`

@[declare_mqtt_getpacketid]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t MQTT_GetPacketId ( MQTTContext_t * pContext )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`MQTT_GetPacketId`](../net.lm2#L29162):**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketId(input_pContext)
```

**Реализация C:** [core_mqtt.c:5193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5193)

Источник: [core_mqtt.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1379) · [Адаптер LMX: net.lm2:29156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29156) · [core_mqtt.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1380) · [Адаптер LMX: net.lm2:29156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29156) · [core_mqtt.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1375) · [Адаптер LMX: net.lm2:29156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29156)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1380 (coremqtt: MQTT_GetPacketId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1380) · [Адаптер LMX: net.lm2:29156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29156)


<a id="method-capi_7f8485c0a53372a9"></a>
## `MQTT_GetPacketTypeString`

Получите удобочитаемое строковое представление type packet MQTT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packetType` | `uint8_t` | [in] byte type packet MQTT для преобразования. |

**Тип результата LMX:** `const: @char`.

```c
const char * MQTT_GetPacketTypeString ( uint8_t packetType )
```

**Результат:** pointer на константную string, содержащую имя type packet.
Возвращает "UNKNOWN", если type packet не распознан.

**Пример из документации:**

```c
uint8_t packetType = MQTT_PACKET_TYPE_PUBLISH;
const char * packetName = MQTT_GetPacketTypeString( packetType );
printf( "Received packet: %s\n", packetName ); // Prints "Received packet: PUBLISH"
```

**Форма вызова [`MQTT_GetPacketTypeString`](../net.lm2#L29234):**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketTypeString(input_packetType)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function преобразует byte type packet MQTT в соответствующее строковое представление для целей отладки и регистрации.

Примечание. Возвращаемая string распределяется статически и не должна освобождаться.
Примечание. Для packet PUBLISH function маскирует младшие bit 4 (flag) и возвращает "PUBLISH" независимо от значений flag QoS, DUP или RETAIN.

Пример

</details>

**Реализация C:** [core_mqtt.c:5610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5610)

Источник: [core_mqtt.h:1669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1669) · [Адаптер LMX: net.lm2:29226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29226) · [core_mqtt.h:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1691) · [Адаптер LMX: net.lm2:29226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29226)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1691 (coremqtt: MQTT_GetPacketTypeString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1691) · [Адаптер LMX: net.lm2:29226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29226)


<a id="method-capi_f145150c079a04d4"></a>
## `MQTT_GetPingreqPacketSize`

@[declare_mqtt_getpingreqpacketsize]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPacketSize` | `@uint32_t` | [out] Размер MQTT PINGREQ packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetPingreqPacketSize ( uint32_t * pPacketSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetPingreqPacketSize`](../net.lm2#L29221):**

```lm2
net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(input_pPacketSize)
```

<a id="worked-capi_f145150c079a04d4"></a>
**Пример на LMX · `MQTT_GetPingreqPacketSize`**

Вызовем `MQTT_GetPingreqPacketSize` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(pPacketSize)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt_serializer.c:4562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4562)

Источник: [core_mqtt_serializer.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1672) · [Адаптер LMX: net.lm2:29215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29215) · [core_mqtt_serializer.h:1673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1673) · [Адаптер LMX: net.lm2:29215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29215) · [core_mqtt_serializer.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1651) · [Адаптер LMX: net.lm2:29215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29215)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1673 (coremqtt: MQTT_GetPingreqPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1673) · [Адаптер LMX: net.lm2:29215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29215)


<a id="method-capi_61316868c9086e7e"></a>
## `MQTT_GetPublishPacketSize`

@[declare_mqtt_getpublishpacketsize]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `pPublishProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT PUBLISH properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT PUBLISH packet. |
| `pPacketSize` | `@uint32_t` | [out] Полный размер MQTT PUBLISH packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, допускаемый server. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetPublishPacketSize ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetPublishPacketSize`](../net.lm2#L28864):**

```lm2
net\mqtt\coremqtt\MQTT_GetPublishPacketSize(input_pPublishInfo input_pPublishProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

<a id="worked-capi_61316868c9086e7e"></a>
**Пример на LMX · `MQTT_GetPublishPacketSize`**

Вызовем `MQTT_GetPublishPacketSize` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_GetPublishPacketSize(pPublishInfo pPublishProperties pRemainingLength pPacketSize maxPacketSize)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt_serializer.c:3921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3921)

Источник: [core_mqtt_serializer.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1299) · [Адаптер LMX: net.lm2:28850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28850) · [core_mqtt_serializer.h:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1300) · [Адаптер LMX: net.lm2:28850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28850) · [core_mqtt_serializer.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1254) · [Адаптер LMX: net.lm2:28850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28850) · [core_mqtt_serializer.h:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1253) · [Адаптер LMX: net.lm2:28850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28850) · [core_mqtt_serializer.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1250) · [Адаптер LMX: net.lm2:28850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28850) · [core_mqtt_serializer.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1251) · [Адаптер LMX: net.lm2:28850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28850) · [core_mqtt_serializer.h:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1252) · [Адаптер LMX: net.lm2:28850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28850)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1300 (coremqtt: MQTT_GetPublishPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1300) · [Адаптер LMX: net.lm2:28850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28850)


<a id="method-capi_3871823bbc064420"></a>
## `MQTT_GetSubAckStatusCodes`

@[declare_mqtt_getsubackstatuscodes]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubackPacket` | `const: @MQTTPacketInfo_t` | [in] SUBACK packet, payload которого требуется разобрать. |
| `pPayloadStart` | `@@uint8_t` | [out] Место записи начального адреса SUBACK payload с return codes для topic filters. |
| `pPayloadSize` | `@size_t` | [out] Место записи размера SUBACK payload — числа topic filters, status которых присутствует в packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetSubAckStatusCodes ( const MQTTPacketInfo_t * pSubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetSubAckStatusCodes`](../net.lm2#L28277):**

```lm2
net\mqtt\coremqtt\MQTT_GetSubAckStatusCodes(input_pSubackPacket input_pPayloadStart input_pPayloadSize)
```

**Реализация C:** [core_mqtt.c:5301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5301)

Источник: [core_mqtt.h:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1544) · [Адаптер LMX: net.lm2:28265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28265) · [core_mqtt.h:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1545) · [Адаптер LMX: net.lm2:28265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28265) · [core_mqtt.h:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1467) · [Адаптер LMX: net.lm2:28265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28265) · [core_mqtt.h:1465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1465) · [Адаптер LMX: net.lm2:28265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28265) · [core_mqtt.h:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1464) · [Адаптер LMX: net.lm2:28265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28265)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1545 (coremqtt: MQTT_GetSubAckStatusCodes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1545) · [Адаптер LMX: net.lm2:28265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28265)


<a id="method-capi_9a79bd3e8d2cd692"></a>
## `MQTT_GetSubscribePacketSize`

@[declare_mqtt_getsubscribepacketsize]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] Список сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `pSubscribeProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT SUBSCRIBE properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT SUBSCRIBE packet. |
| `pPacketSize` | `@uint32_t` | [out] Полный размер MQTT SUBSCRIBE packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetSubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetSubscribePacketSize`](../net.lm2#L29008):**

```lm2
net\mqtt\coremqtt\MQTT_GetSubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

**Реализация C:** [core_mqtt_serializer.c:3537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3537)

Источник: [core_mqtt_serializer.h:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1006) · [Адаптер LMX: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991) · [core_mqtt_serializer.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1007) · [Адаптер LMX: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991) · [core_mqtt_serializer.h:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-958) · [Адаптер LMX: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991) · [core_mqtt_serializer.h:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-957) · [Адаптер LMX: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991) · [core_mqtt_serializer.h:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-956) · [Адаптер LMX: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991) · [core_mqtt_serializer.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-955) · [Адаптер LMX: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991) · [core_mqtt_serializer.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-953) · [Адаптер LMX: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991) · [core_mqtt_serializer.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-954) · [Адаптер LMX: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1007 (coremqtt: MQTT_GetSubscribePacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1007) · [Адаптер LMX: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991)


<a id="method-capi_f53d371c4c9ebf5d"></a>
## `MQTT_GetUnsubAckStatusCodes`

@[declare_mqtt_getunsubackstatuscodes]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUnsubackPacket` | `const: @MQTTPacketInfo_t` | [in] UNSUBACK packet, payload которого требуется разобрать. |
| `pPayloadStart` | `@@uint8_t` | [out] Место записи начального адреса UNSUBACK payload с reason codes для topic filters. |
| `pPayloadSize` | `@size_t` | [out] Место записи размера UNSUBACK payload — числа topic filters, status которых присутствует в packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetUnsubAckStatusCodes ( const MQTTPacketInfo_t * pUnsubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetUnsubAckStatusCodes`](../net.lm2#L28293):**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubAckStatusCodes(input_pUnsubackPacket input_pPayloadStart input_pPayloadSize)
```

**Реализация C:** [core_mqtt.c:5392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5392)

Источник: [core_mqtt.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1620) · [Адаптер LMX: net.lm2:28281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28281) · [core_mqtt.h:1621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1621) · [Адаптер LMX: net.lm2:28281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28281) · [core_mqtt.h:1575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1575) · [Адаптер LMX: net.lm2:28281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28281) · [core_mqtt.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1573) · [Адаптер LMX: net.lm2:28281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28281) · [core_mqtt.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1572) · [Адаптер LMX: net.lm2:28281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28281)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1621 (coremqtt: MQTT_GetUnsubAckStatusCodes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1621) · [Адаптер LMX: net.lm2:28281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28281)


<a id="method-capi_a7215df37926e9d2"></a>
## `MQTT_GetUnsubscribePacketSize`

@[declare_mqtt_getunsubscribepacketsize]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] Список сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `pUnsubscribeProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT UNSUBSCRIBE properties builder; NULL, если он не используется. |
| `pRemainingLength` | `@uint32_t` | [out] Remaining Length MQTT UNSUBSCRIBE packet. |
| `pPacketSize` | `@uint32_t` | [out] Полный размер MQTT UNSUBSCRIBE packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetUnsubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_GetUnsubscribePacketSize`](../net.lm2#L29029):**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

**Реализация C:** [core_mqtt_serializer.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3728)

Источник: [core_mqtt_serializer.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1146) · [Адаптер LMX: net.lm2:29012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29012) · [core_mqtt_serializer.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1147) · [Адаптер LMX: net.lm2:29012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29012) · [core_mqtt_serializer.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1107) · [Адаптер LMX: net.lm2:29012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29012) · [core_mqtt_serializer.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1106) · [Адаптер LMX: net.lm2:29012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29012) · [core_mqtt_serializer.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1105) · [Адаптер LMX: net.lm2:29012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29012) · [core_mqtt_serializer.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1102) · [Адаптер LMX: net.lm2:29012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29012) · [core_mqtt_serializer.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1104) · [Адаптер LMX: net.lm2:29012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29012) · [core_mqtt_serializer.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1103) · [Адаптер LMX: net.lm2:29012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29012)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1147 (coremqtt: MQTT_GetUnsubscribePacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1147) · [Адаптер LMX: net.lm2:29012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29012)


<a id="method-capi_9490d2c3e51fdb36"></a>
## `MQTT_Init`

@[declare_mqtt_init]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Context, который требуется инициализировать. |
| `pTransportInterface` | `const: @TransportInterface_t` | [in] Transport interface, используемый context. |
| `getTimeFunction` | `MQTTGetCurrentTimeFunc_t` | [in] Функция времени: возвращает миллисекунды с заданной epoch и используется для API timeouts и своевременной отправки keep-alive messages. |
| `userCallback` | `MQTTEventCallback_t` | [in] Пользовательский callback context для уведомлений о входящих packet events. |
| `pNetworkBuffer` | `const: @MQTTFixedBuffer_t` | [in] Network buffer context для входящих messages broker. Должен оставаться valid всё время жизни pContext; другой context или application не должен его использовать. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Init ( MQTTContext_t * pContext , const TransportInterface_t * pTransportInterface , MQTTGetCurrentTimeFunc_t getTimeFunction , MQTTEventCallback_t userCallback , const MQTTFixedBuffer_t * pNetworkBuffer )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Init`](../net.lm2#L27768):**

```lm2
net\mqtt\coremqtt\MQTT_Init(input_pContext input_pTransportInterface input_getTimeFunction input_userCallback input_pNetworkBuffer)
```

**Реализация C:** [core_mqtt.c:4179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4179)

Источник: [core_mqtt.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-532) · [Адаптер LMX: net.lm2:27749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27749) · [core_mqtt.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-533) · [Адаптер LMX: net.lm2:27749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27749) · [core_mqtt.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:27749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27749) · [core_mqtt.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-468) · [Адаптер LMX: net.lm2:27749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27749) · [core_mqtt.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-475) · [Адаптер LMX: net.lm2:27749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27749) · [core_mqtt.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-469) · [Адаптер LMX: net.lm2:27749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27749) · [core_mqtt.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-473) · [Адаптер LMX: net.lm2:27749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27749)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:533 (coremqtt: MQTT_Init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-533) · [Адаптер LMX: net.lm2:27749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27749)


<a id="method-capi_113d7732d9142bd0"></a>
## `MQTT_InitConnect`

@[declare_mqtt_initconnect]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [in] CONNECT properties, которые требуется инициализировать. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_InitConnect ( MQTTConnectionProperties_t * pConnectProperties )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_InitConnect`](../net.lm2#L29129):**

```lm2
net\mqtt\coremqtt\MQTT_InitConnect(input_pConnectProperties)
```

<a id="worked-capi_113d7732d9142bd0"></a>
**Пример на LMX · `MQTT_InitConnect`**

Вызовем `MQTT_InitConnect` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_InitConnect(pConnectProperties)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt_serializer.c:5011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5011)

Источник: [core_mqtt_serializer.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1981) · [Адаптер LMX: net.lm2:29123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29123) · [core_mqtt_serializer.h:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1982) · [Адаптер LMX: net.lm2:29123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29123) · [core_mqtt_serializer.h:1975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1975) · [Адаптер LMX: net.lm2:29123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29123)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1982 (coremqtt: MQTT_InitConnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1982) · [Адаптер LMX: net.lm2:29123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29123)


<a id="method-capi_415dc71e34f909ca"></a>
## `MQTT_InitRetransmits`

@[declare_mqtt_initretransmits]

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

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_InitRetransmits`](../net.lm2#L27628):**

```lm2
net\mqtt\coremqtt\MQTT_InitRetransmits(input_pContext input_storeFunction input_retrieveFunction input_clearFunction)
```

**Реализация C:** [core_mqtt.c:4313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4313)

Источник: [core_mqtt.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-718) · [Адаптер LMX: net.lm2:27614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27614) · [core_mqtt.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-719) · [Адаптер LMX: net.lm2:27614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27614) · [core_mqtt.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-637) · [Адаптер LMX: net.lm2:27614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27614) · [core_mqtt.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-634) · [Адаптер LMX: net.lm2:27614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27614) · [core_mqtt.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-636) · [Адаптер LMX: net.lm2:27614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27614) · [core_mqtt.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-635) · [Адаптер LMX: net.lm2:27614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27614)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:719 (coremqtt: MQTT_InitRetransmits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-719) · [Адаптер LMX: net.lm2:27614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27614)


<a id="method-capi_0121c0739081b371"></a>
## `MQTT_InitStatefulQoS`

@[declare_mqtt_initstatefulqos]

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

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_InitStatefulQoS`](../net.lm2#L27656):**

```lm2
net\mqtt\coremqtt\MQTT_InitStatefulQoS(input_pContext input_pOutgoingPublishRecords input_outgoingPublishCount input_pIncomingPublishRecords input_incomingPublishCount input_pAckPropsBuf input_ackPropsBufLength)
```

**Реализация C:** [core_mqtt.c:4242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4242)

Источник: [core_mqtt.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-619) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633) · [core_mqtt.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-620) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633) · [core_mqtt.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-555) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633) · [core_mqtt.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-552) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633) · [core_mqtt.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633) · [core_mqtt.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633) · [core_mqtt.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-545) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633) · [core_mqtt.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-550) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633) · [core_mqtt.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-546) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:620 (coremqtt: MQTT_InitStatefulQoS)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-620) · [Адаптер LMX: net.lm2:27633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27633)


<a id="method-capi_629031c47f1f59fa"></a>
## `MQTT_MatchTopic`

Вспомогательная function, определяющая соответствие переданного фильтра темы и имени темы спецификации протокола MQTT 5.0 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pTopicName` | `const: @char` | [in] Имя темы для проверки. |
| `topicNameLength` | `const: size_t` | [in] Длина имени темы. |
| `pTopicFilter` | `const: @char` | [in] Фильтр тем, который необходимо проверить. |
| `topicFilterLength` | `const: size_t` | [in] Длина фильтра тем. |
| `pIsMatch` | `@native_bool` | [out] Если сопоставление выполнено без ошибок, то есть если return value является MQTTSuccess, тогда и только тогда значение в этом parameter является действительным и обновляется. В таком случае, если фильтр темы и имя темы совпадают, этому значению присваивается значение true; в противном случае, если совпадений нет, ему присваивается значение false. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_MatchTopic ( const char * pTopicName , const size_t topicNameLength , const char * pTopicFilter , const size_t topicFilterLength , bool * pIsMatch )
```

**Результат:** Возвращает одно из следующих значений:
- #MQTTBadParameter, если какой-либо из входных parameter недействителен.
- #MQTTSuccess, если операция сопоставления была выполнена.

Пример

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

**Форма вызова [`MQTT_MatchTopic`](../net.lm2#L27581):**

```lm2
net\mqtt\coremqtt\MQTT_MatchTopic(input_pTopicName input_topicNameLength input_pTopicFilter input_topicFilterLength input_pIsMatch)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. API предполагает, что переданное имя темы действительно и соответствует требованиям спецификации MQTT 5.0 . Недопустимые имена тем (например, содержащие подстановочные знаки) не следует передавать в function.
Кроме того, API проверяет правильность фильтра темы для подстановочных знаков, только если переданное имя темы и фильтр темы не имеют точного совпадения string.

Примечание. Как указано в разделе MQTT 5.0 4.7.1 , уровень темы может быть пустым, и
подстановочный знак '#' также соответствует родительскому уровню. Например, "sport/" соответствует "sport/+" и "+/+", а "sport" соответствует "sport/#".

</details>

**Реализация C:** [core_mqtt.c:5222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5222)

Источник: [core_mqtt.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1383) · [Адаптер LMX: net.lm2:27561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27561) · [core_mqtt.h:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1431) · [Адаптер LMX: net.lm2:27561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27561)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1431 (coremqtt: MQTT_MatchTopic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1431) · [Адаптер LMX: net.lm2:27561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27561)

<a id="scenario-more_systems_mqtt_topic_filter"></a>
**Проверить фильтры подписки MQTT**

Сравним тему home/kitchen/temp с фильтрами подписки. Знак + заменяет один уровень темы, а # — оставшуюся часть пути.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/control_extra_coremqtt.lm2"

MoreSystemsMqttTopicFilter:
    return: int
    run:
        native_bool: matches := 0
        Standard\assert(net\mqtt\coremqtt\MQTT_MatchTopic("home/kitchen/temp" 17 "home/+/temp" 11 @matches) = MqttNative\MQTTSuccess() && matches)
        Standard\assert(net\mqtt\coremqtt\MQTT_MatchTopic("home/kitchen/temp" 17 "home/#" 6 @matches) = MqttNative\MQTTSuccess() && matches)
        Standard\assert(net\mqtt\coremqtt\MQTT_MatchTopic("home/kitchen/temp" 17 "home/+/humidity" 15 @matches) = MqttNative\MQTTSuccess() && matches = 0)
        Standard\assert(net\mqtt\coremqtt\MQTT_MatchTopic("office/kitchen/temp" 19 "home/#" 6 @matches) = MqttNative\MQTTSuccess() && matches = 0)
        Standard\puts("MQTT filters: 2 matches, 2 nonmatches")
        return: 0
```

Фильтры home/+/temp и home/# подходят. home/+/humidity и другой корневой уровень не подходят.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mqtt_topic_filter.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mqtt_topic_filter.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_a331a14a130a92ab"></a>
## `MQTT_Ping`

@[declare_mqtt_ping]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context с установленным соединением. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Ping ( MQTTContext_t * pContext )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Ping`](../net.lm2#L29140):**

```lm2
net\mqtt\coremqtt\MQTT_Ping(input_pContext)
```

**Реализация C:** [core_mqtt.c:4904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4904)

Источник: [core_mqtt.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1094) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134) · [core_mqtt.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1095) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134) · [core_mqtt.h:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1084) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1095 (coremqtt: MQTT_Ping)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1095) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134)


<a id="method-capi_c7d4d4533a225913"></a>
## `MQTT_ProcessIncomingPacketTypeAndLength`

@[declare_mqtt_processincomingpackettypeandlength]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pBuffer` | `const: @uint8_t` | [in] Buffer с raw data для обработки. |
| `pIndex` | `const: @size_t` | [in] Pointer на index конца доступных raw data внутри buffer. |
| `pIncomingPacket` | `@MQTTPacketInfo_t` | [out] Структура для полей входящего packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ProcessIncomingPacketTypeAndLength ( const uint8_t * pBuffer , const size_t * pIndex , MQTTPacketInfo_t * pIncomingPacket )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ProcessIncomingPacketTypeAndLength`](../net.lm2#L27596):**

```lm2
net\mqtt\coremqtt\MQTT_ProcessIncomingPacketTypeAndLength(input_pBuffer input_pIndex input_pIncomingPacket)
```

**Реализация C:** [core_mqtt_serializer.c:4953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4953)

Источник: [core_mqtt_serializer.h:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1948) · [Адаптер LMX: net.lm2:27586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27586) · [core_mqtt_serializer.h:1949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1949) · [Адаптер LMX: net.lm2:27586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27586) · [core_mqtt_serializer.h:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1937) · [Адаптер LMX: net.lm2:27586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27586) · [core_mqtt_serializer.h:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1940) · [Адаптер LMX: net.lm2:27586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27586) · [core_mqtt_serializer.h:1938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1938) · [Адаптер LMX: net.lm2:27586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27586)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1949 (coremqtt: MQTT_ProcessIncomingPacketTypeAndLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1949) · [Адаптер LMX: net.lm2:27586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27586)


<a id="method-capi_1a5922107cc84476"></a>
## `MQTT_ProcessLoop`

@[declare_mqtt_processloop]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context с установленным соединением. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ProcessLoop ( MQTTContext_t * pContext )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ProcessLoop`](../net.lm2#L29146):**

```lm2
net\mqtt\coremqtt\MQTT_ProcessLoop(input_pContext)
```

**Реализация C:** [core_mqtt.c:5140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5140)

Источник: [core_mqtt.h:1293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1293) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134) · [core_mqtt.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1294) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134) · [core_mqtt.h:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1236) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1294 (coremqtt: MQTT_ProcessLoop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1294) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134)


<a id="method-capi_e77f66c41ce981fa"></a>
## `MQTT_Publish`

@[declare_mqtt_publish]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Publish ( MQTTContext_t * pContext , const MQTTPublishInfo_t * pPublishInfo , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Publish`](../net.lm2#L27715):**

```lm2
net\mqtt\coremqtt\MQTT_Publish(input_pContext input_pPublishInfo input_packetId input_pPropertyBuilder)
```

**Реализация C:** [core_mqtt.c:4731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4731)

Источник: [core_mqtt.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1052) · [Адаптер LMX: net.lm2:27703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27703) · [core_mqtt.h:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1053) · [Адаптер LMX: net.lm2:27703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27703) · [core_mqtt.h:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-985) · [Адаптер LMX: net.lm2:27703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27703) · [core_mqtt.h:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-988) · [Адаптер LMX: net.lm2:27703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27703) · [core_mqtt.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-986) · [Адаптер LMX: net.lm2:27703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27703) · [core_mqtt.h:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-987) · [Адаптер LMX: net.lm2:27703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27703)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1053 (coremqtt: MQTT_Publish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1053) · [Адаптер LMX: net.lm2:27703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27703)


<a id="method-capi_c7ab69fbaf6e928b"></a>
## `MQTT_PublishToResend`

@[declare_mqtt_publishtoresend]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pCursor` | `@MQTTStateCursor_t` | [in,out] Index, с которого начинается поиск. |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t MQTT_PublishToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`MQTT_PublishToResend`](../net.lm2#L28129):**

```lm2
net\mqtt\coremqtt\MQTT_PublishToResend(input_pMqttContext input_pCursor)
```

**Реализация C:** [core_mqtt_state.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1120)

Источник: [core_mqtt_state.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-283) · [Адаптер LMX: net.lm2:28121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28121) · [core_mqtt_state.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-284) · [Адаптер LMX: net.lm2:28121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28121) · [core_mqtt_state.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-226) · [Адаптер LMX: net.lm2:28121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28121) · [core_mqtt_state.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-225) · [Адаптер LMX: net.lm2:28121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:284 (coremqtt: MQTT_PublishToResend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-284) · [Адаптер LMX: net.lm2:28121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28121)


<a id="method-capi_33f9218425ddcd0c"></a>
## `MQTT_PubrelToResend`

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pCursor` | `@MQTTStateCursor_t` | [in,out] Index, с которого начинается поиск. |
| `pState` | `@MQTTPublishState_t` | [out] State, указывающий на необходимость отправить PUBREL packet. |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t MQTT_PubrelToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor , MQTTPublishState_t * pState )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`MQTT_PubrelToResend`](../net.lm2#L28144):**

```lm2
net\mqtt\coremqtt\MQTT_PubrelToResend(input_pMqttContext input_pCursor input_pState)
```

**Реализация C:** [core_mqtt_state.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1084)

Источник: [core_mqtt_state.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-208) · [Адаптер LMX: net.lm2:28134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28134) · [core_mqtt_state.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-212) · [Адаптер LMX: net.lm2:28134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28134) · [core_mqtt_state.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-204) · [Адаптер LMX: net.lm2:28134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28134) · [core_mqtt_state.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-203) · [Адаптер LMX: net.lm2:28134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28134) · [core_mqtt_state.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-205) · [Адаптер LMX: net.lm2:28134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28134)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:212 (coremqtt: MQTT_PubrelToResend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-212) · [Адаптер LMX: net.lm2:28134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28134)


<a id="method-capi_0d2932f6e9ac996c"></a>
## `MQTT_ReceiveLoop`

@[declare_mqtt_receiveloop]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context с установленным соединением. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ReceiveLoop ( MQTTContext_t * pContext )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ReceiveLoop`](../net.lm2#L29152):**

```lm2
net\mqtt\coremqtt\MQTT_ReceiveLoop(input_pContext)
```

**Реализация C:** [core_mqtt.c:5167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5167)

Источник: [core_mqtt.h:1368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1368) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134) · [core_mqtt.h:1369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1369) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134) · [core_mqtt.h:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1305) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1369 (coremqtt: MQTT_ReceiveLoop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1369) · [Адаптер LMX: net.lm2:29134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29134)


<a id="method-capi_e79566c946346920"></a>
## `MQTT_RemoveStateRecord`

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] ID PUBLISH packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_RemoveStateRecord ( const MQTTContext_t * pMqttContext , uint16_t packetId )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_RemoveStateRecord`](../net.lm2#L28169):**

```lm2
net\mqtt\coremqtt\MQTT_RemoveStateRecord(input_pMqttContext input_packetId)
```

**Реализация C:** [core_mqtt_state.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-954)

Источник: [core_mqtt_state.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:28161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28161) · [core_mqtt_state.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-143) · [Адаптер LMX: net.lm2:28161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28161) · [core_mqtt_state.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-133) · [Адаптер LMX: net.lm2:28161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28161) · [core_mqtt_state.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:28161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:143 (coremqtt: MQTT_RemoveStateRecord)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-143) · [Адаптер LMX: net.lm2:28161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28161)


<a id="method-capi_25cd881128422a01"></a>
## `MQTT_ReserveState`

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] ID PUBLISH packet. |
| `qos` | `MQTTQoS_t` | [in] 1 или 2. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ReserveState ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTQoS_t qos )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ReserveState`](../net.lm2#L28203):**

```lm2
net\mqtt\coremqtt\MQTT_ReserveState(input_pMqttContext input_packetId input_qos)
```

**Реализация C:** [core_mqtt_state.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-822)

Источник: [core_mqtt_state.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:28193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28193) · [core_mqtt_state.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:28193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28193) · [core_mqtt_state.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:28193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28193) · [core_mqtt_state.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:28193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28193) · [core_mqtt_state.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:28193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28193)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:81 (coremqtt: MQTT_ReserveState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:28193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28193)


<a id="method-capi_444d9d9c84ecc699"></a>
## `MQTT_SerializeAck`

@[declare_mqtt_serializeack]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |
| `packetType` | `uint8_t` | [in] Байт fixed header соответствующего packet по MQTT spec. |
| `packetId` | `uint16_t` | [in] Packet ID публикации. |
| `pAckProperties` | `const: @MQTTPropBuilder_t` | [in] Необязательные properties, добавляемые к ACK packet. |
| `pReasonCode` | `const: @MQTTSuccessFailReasonCode_t` | [in] Необязательный reason code, добавляемый к ACK packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeAck ( const MQTTFixedBuffer_t * pFixedBuffer , uint8_t packetType , uint16_t packetId , const MQTTPropBuilder_t * pAckProperties , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeAck`](../net.lm2#L28241):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeAck(input_pFixedBuffer input_packetType input_packetId input_pAckProperties input_pReasonCode)
```

**Реализация C:** [core_mqtt_serializer.c:4295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4295)

Источник: [core_mqtt_serializer.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1534) · [Адаптер LMX: net.lm2:28227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28227) · [core_mqtt_serializer.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1535) · [Адаптер LMX: net.lm2:28227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28227) · [core_mqtt_serializer.h:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1496) · [Адаптер LMX: net.lm2:28227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28227) · [core_mqtt_serializer.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1492) · [Адаптер LMX: net.lm2:28227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28227) · [core_mqtt_serializer.h:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1497) · [Адаптер LMX: net.lm2:28227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28227) · [core_mqtt_serializer.h:1495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1495) · [Адаптер LMX: net.lm2:28227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28227) · [core_mqtt_serializer.h:1493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1493) · [Адаптер LMX: net.lm2:28227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28227)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1535 (coremqtt: MQTT_SerializeAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1535) · [Адаптер LMX: net.lm2:28227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28227)


<a id="method-capi_a2636d6222da806e"></a>
## `MQTT_SerializeConnect`

@[declare_mqtt_serializeconnect]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pConnectInfo` | `const: @MQTTConnectInfo_t` | [in] Параметры MQTT CONNECT packet. |
| `pWillInfo` | `const: @MQTTPublishInfo_t` | [in] Last Will and Testament; NULL, если он не используется. |
| `pConnectProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT CONNECT properties builder; NULL, если он не используется. |
| `pWillProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT Will properties builder; NULL, если он не используется. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetConnectPacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeConnect ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeConnect`](../net.lm2#L28116):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeConnect(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_remainingLength input_pFixedBuffer)
```

**Реализация C:** [core_mqtt_serializer.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3455)

Источник: [core_mqtt_serializer.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-931) · [Адаптер LMX: net.lm2:28100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28100) · [core_mqtt_serializer.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-932) · [Адаптер LMX: net.lm2:28100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28100) · [core_mqtt_serializer.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-879) · [Адаптер LMX: net.lm2:28100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28100) · [core_mqtt_serializer.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-881) · [Адаптер LMX: net.lm2:28100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28100) · [core_mqtt_serializer.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-884) · [Адаптер LMX: net.lm2:28100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28100) · [core_mqtt_serializer.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-880) · [Адаптер LMX: net.lm2:28100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28100) · [core_mqtt_serializer.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-882) · [Адаптер LMX: net.lm2:28100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28100) · [core_mqtt_serializer.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-883) · [Адаптер LMX: net.lm2:28100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28100)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:932 (coremqtt: MQTT_SerializeConnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-932) · [Адаптер LMX: net.lm2:28100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28100)


<a id="method-capi_9ee650ab19994f55"></a>
## `MQTT_SerializeDisconnect`

@[declare_mqtt_serializedisconnect]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDisconnectProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT v5.0 properties для DISCONNECT packet; NULL, если properties не нужны. |
| `pReasonCode` | `const: @MQTTSuccessFailReasonCode_t` | [in] Reason code завершения соединения MQTT v5.0. При NULL значение pDisconnectProperties также должно быть NULL. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetDisconnectPacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeDisconnect ( const MQTTPropBuilder_t * pDisconnectProperties , const MQTTSuccessFailReasonCode_t * pReasonCode , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeDisconnect`](../net.lm2#L28407):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeDisconnect(input_pDisconnectProperties input_pReasonCode input_remainingLength input_pFixedBuffer)
```

**Реализация C:** [core_mqtt_serializer.c:4476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4476)

Источник: [core_mqtt_serializer.h:1641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1641) · [Адаптер LMX: net.lm2:28392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28392) · [core_mqtt_serializer.h:1642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1642) · [Адаптер LMX: net.lm2:28392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28392) · [core_mqtt_serializer.h:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1594) · [Адаптер LMX: net.lm2:28392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28392) · [core_mqtt_serializer.h:1600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1600) · [Адаптер LMX: net.lm2:28392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28392) · [core_mqtt_serializer.h:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1596) · [Адаптер LMX: net.lm2:28392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28392) · [core_mqtt_serializer.h:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1599) · [Адаптер LMX: net.lm2:28392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28392)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1642 (coremqtt: MQTT_SerializeDisconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1642) · [Адаптер LMX: net.lm2:28392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28392)


<a id="method-capi_27b90dde8054491a"></a>
## `MQTT_SerializeMQTTVec`

@[declare_mqtt_serializemqttvec]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pAllocatedMem` | `@uint8_t` | [in] Memory для serialization данных array MQTTVec. Требуемый размер возвращает MQTT_GetBytesInMQTTVec; NULL не допускается. |
| `pVec` | `const: @MQTTVec_t` | [in] MQTTVec pointer, переданный пользовательскому callback MQTTStorePacketForRetransmit; NULL не допускается. |

```c
void MQTT_SerializeMQTTVec ( uint8_t * pAllocatedMem , const MQTTVec_t * pVec )
```

**Нативный результат:** `void`.

**Форма вызова [`MQTT_SerializeMQTTVec`](../net.lm2#L29088):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeMQTTVec(input_pAllocatedMem input_pVec)
```

**Реализация C:** [core_mqtt.c:5587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5587)

Источник: [core_mqtt.h:1664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1664) · [Адаптер LMX: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29079) · [core_mqtt.h:1665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1665) · [Адаптер LMX: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29079) · [core_mqtt.h:1658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1658) · [Адаптер LMX: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29079) · [core_mqtt.h:1661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1661) · [Адаптер LMX: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29079)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1665 (coremqtt: MQTT_SerializeMQTTVec)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1665) · [Адаптер LMX: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29079)


<a id="method-capi_0689370d10704bef"></a>
## `MQTT_SerializePingreq`

@[declare_mqtt_serializepingreq]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePingreq ( const MQTTFixedBuffer_t * pFixedBuffer )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializePingreq`](../net.lm2#L29184):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePingreq(input_pFixedBuffer)
```

**Реализация C:** [core_mqtt_serializer.c:4582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4582)

Источник: [core_mqtt_serializer.h:1714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1714) · [Адаптер LMX: net.lm2:29178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29178) · [core_mqtt_serializer.h:1715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1715) · [Адаптер LMX: net.lm2:29178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29178) · [core_mqtt_serializer.h:1682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1682) · [Адаптер LMX: net.lm2:29178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29178)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1715 (coremqtt: MQTT_SerializePingreq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1715) · [Адаптер LMX: net.lm2:29178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29178)


<a id="method-capi_6aa76bec08a441b6"></a>
## `MQTT_SerializePublish`

@[declare_mqtt_serializepublish]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `pPublishProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT v5.0 properties для PUBLISH packet; NULL, если properties не нужны. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetPublishPacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublish ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializePublish`](../net.lm2#L28906):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublish(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer)
```

**Реализация C:** [core_mqtt_serializer.c:3981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3981)

Источник: [core_mqtt_serializer.h:1374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1374) · [Адаптер LMX: net.lm2:28891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28891) · [core_mqtt_serializer.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1375) · [Адаптер LMX: net.lm2:28891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28891) · [core_mqtt_serializer.h:1326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1326) · [Адаптер LMX: net.lm2:28891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28891) · [core_mqtt_serializer.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1321) · [Адаптер LMX: net.lm2:28891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28891) · [core_mqtt_serializer.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1322) · [Адаптер LMX: net.lm2:28891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28891) · [core_mqtt_serializer.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1324) · [Адаптер LMX: net.lm2:28891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28891) · [core_mqtt_serializer.h:1325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1325) · [Адаптер LMX: net.lm2:28891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28891)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1375 (coremqtt: MQTT_SerializePublish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1375) · [Адаптер LMX: net.lm2:28891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28891)


<a id="method-capi_ea8ea10bc5c8b4b6"></a>
## `MQTT_SerializePublishHeader`

@[declare_mqtt_serializepublishheader]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `pPublishProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT v5.0 properties для PUBLISH packet; NULL, если properties не нужны. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetPublishPacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |
| `pHeaderSize` | `@size_t` | [out] Размер serialized MQTT PUBLISH header. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublishHeader ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer , size_t * pHeaderSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializePublishHeader`](../net.lm2#L28886):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeader(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer input_pHeaderSize)
```

**Реализация C:** [core_mqtt_serializer.c:4086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4086)

Источник: [core_mqtt_serializer.h:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1479) · [Адаптер LMX: net.lm2:28869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28869) · [core_mqtt_serializer.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1480) · [Адаптер LMX: net.lm2:28869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28869) · [core_mqtt_serializer.h:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1422) · [Адаптер LMX: net.lm2:28869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28869) · [core_mqtt_serializer.h:1423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1423) · [Адаптер LMX: net.lm2:28869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28869) · [core_mqtt_serializer.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1417) · [Адаптер LMX: net.lm2:28869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28869) · [core_mqtt_serializer.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1418) · [Адаптер LMX: net.lm2:28869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28869) · [core_mqtt_serializer.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1420) · [Адаптер LMX: net.lm2:28869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28869) · [core_mqtt_serializer.h:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1421) · [Адаптер LMX: net.lm2:28869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28869)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1480 (coremqtt: MQTT_SerializePublishHeader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1480) · [Адаптер LMX: net.lm2:28869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28869)


<a id="method-capi_938530d19bceb4f7"></a>
## `MQTT_SerializePublishHeaderWithoutTopic`

@[declare_mqtt_serializepublishheaderwithouttopic]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] Параметры MQTT PUBLISH packet. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetPublishPacketSize. |
| `pBuffer` | `@uint8_t` | [out] Buffer для serialization packet. |
| `headerSize` | `@size_t` | [out] Размер serialized MQTT PUBLISH header. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublishHeaderWithoutTopic ( const MQTTPublishInfo_t * pPublishInfo , uint32_t remainingLength , uint8_t * pBuffer , size_t * headerSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializePublishHeaderWithoutTopic`](../net.lm2#L28923):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeaderWithoutTopic(input_pPublishInfo input_remainingLength input_pBuffer input_headerSize)
```

**Реализация C:** [core_mqtt_serializer.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-916)

Источник: [core_mqtt_serializer.h:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1395) · [Адаптер LMX: net.lm2:28911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28911) · [core_mqtt_serializer.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1396) · [Адаптер LMX: net.lm2:28911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28911) · [core_mqtt_serializer.h:1391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1391) · [Адаптер LMX: net.lm2:28911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28911) · [core_mqtt_serializer.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1390) · [Адаптер LMX: net.lm2:28911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28911) · [core_mqtt_serializer.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1388) · [Адаптер LMX: net.lm2:28911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28911) · [core_mqtt_serializer.h:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1389) · [Адаптер LMX: net.lm2:28911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28911)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1396 (coremqtt: MQTT_SerializePublishHeaderWithoutTopic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1396) · [Адаптер LMX: net.lm2:28911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28911)


<a id="method-capi_265485ba9a9cc30f"></a>
## `MQTT_SerializeSubscribe`

@[declare_mqtt_serializesubscribe]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] Список сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `pSubscribeProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT v5.0 properties для SUBSCRIBE packet; NULL, если properties не нужны. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetSubscribePacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer для serialization packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeSubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeSubscribe`](../net.lm2#L28964):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeSubscribe(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
```

**Реализация C:** [core_mqtt_serializer.c:3604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3604)

Источник: [core_mqtt_serializer.h:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1081) · [Адаптер LMX: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947) · [core_mqtt_serializer.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1082) · [Адаптер LMX: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947) · [core_mqtt_serializer.h:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1030) · [Адаптер LMX: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947) · [core_mqtt_serializer.h:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1026) · [Адаптер LMX: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947) · [core_mqtt_serializer.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1024) · [Адаптер LMX: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947) · [core_mqtt_serializer.h:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1028) · [Адаптер LMX: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947) · [core_mqtt_serializer.h:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1029) · [Адаптер LMX: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947) · [core_mqtt_serializer.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1025) · [Адаптер LMX: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1082 (coremqtt: MQTT_SerializeSubscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1082) · [Адаптер LMX: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947)


<a id="method-capi_c4646e035c9f179a"></a>
## `MQTT_SerializeUnsubscribe`

@[declare_mqtt_serializeunsubscribe]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] Список MQTT subscriptions, от которых требуется отписаться. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `pUnsubscribeProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT 5.0 properties для UNSUBSCRIBE packet; NULL, если properties не нужны. |
| `packetId` | `uint16_t` | [in] Packet identifier для UNSUBSCRIBE packet. |
| `remainingLength` | `uint32_t` | [in] Remaining Length, полученный от MQTT_GetUnsubscribePacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer, куда будет записан сериализованный UNSUBSCRIBE packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeUnsubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_SerializeUnsubscribe`](../net.lm2#L28986):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeUnsubscribe(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
```

**Реализация C:** [core_mqtt_serializer.c:3852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3852)

Источник: [core_mqtt_serializer.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1231) · [Адаптер LMX: net.lm2:28968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28968) · [core_mqtt_serializer.h:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1232) · [Адаптер LMX: net.lm2:28968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28968) · [core_mqtt_serializer.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1169) · [Адаптер LMX: net.lm2:28968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28968) · [core_mqtt_serializer.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1164) · [Адаптер LMX: net.lm2:28968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28968) · [core_mqtt_serializer.h:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1166) · [Адаптер LMX: net.lm2:28968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28968) · [core_mqtt_serializer.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1167) · [Адаптер LMX: net.lm2:28968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28968) · [core_mqtt_serializer.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1168) · [Адаптер LMX: net.lm2:28968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28968) · [core_mqtt_serializer.h:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1165) · [Адаптер LMX: net.lm2:28968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28968)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1232 (coremqtt: MQTT_SerializeUnsubscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1232) · [Адаптер LMX: net.lm2:28968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28968)


<a id="method-capi_4d65f54fae9159ac"></a>
## `MQTT_SkipNextProperty`

Пропустите следующее свойство в конструкторе свойств, не извлекая его значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] pointer на построитель свойств, содержащий свойства. |
| `currentIndex` | `@size_t` | [in,out] pointer на текущий index в buffer свойств. В случае успеха обновляется, чтобы указать на следующее свойство. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SkipNextProperty ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex )
```

**Результат:** #MQTTSuccess, если свойство успешно пропущено;
#MQTTBadParameter, если parameter недопустимы, свойство ID неизвестно или данные свойства выходят за пределы buffer;
#MQTTEndOfProperties, если currentIndex уже находится в конце свойств или за ним.

Пример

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

**Форма вызова [`MQTT_SkipNextProperty`](../net.lm2#L28441):**

```lm2
net\mqtt\coremqtt\MQTT_SkipNextProperty(input_pPropertyBuilder input_currentIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function перемещает текущий index за свойство в текущей позиции в buffer свойств. Он проверяет свойство ID и гарантирует, что данные свойства находятся в пределах границ, но не извлекает и не возвращает значение свойства. Это полезно для перебора свойств, когда необходимо извлечь только определенные свойства.

предупреждение: при переборе свойств с #MQTT_GetNextPropertyType вы должны вызывать эту function для любого свойства, которое вы не обрабатываете с помощью function MQTTPropGet_*.
Без этого index не выйдет за пределы необработанного свойства, что приведет к бесконечному циклу.

</details>

**Реализация C:** [core_mqtt_prop_deserializer.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-448)

Источник: [core_mqtt_serializer.h:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2545) · [Адаптер LMX: net.lm2:28429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28429) · [core_mqtt_serializer.h:2611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2611) · [Адаптер LMX: net.lm2:28429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2611 (coremqtt: MQTT_SkipNextProperty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2611) · [Адаптер LMX: net.lm2:28429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28429)


<a id="method-capi_bda955c889a987e4"></a>
## `MQTT_State_strerror`

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `MQTTPublishState_t` | [in] State, который требуется преобразовать в string. |

**Тип результата LMX:** `const: @char`.

```c
const char * MQTT_State_strerror ( MQTTPublishState_t state )
```

**Нативный результат:** `const char *`.

**Форма вызова [`MQTT_State_strerror`](../net.lm2#L27361):**

```lm2
net\mqtt\coremqtt\MQTT_State_strerror(input_state)
```

**Реализация C:** [core_mqtt_state.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1150)

Источник: [core_mqtt_state.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-297) · [Адаптер LMX: net.lm2:27355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27355) · [core_mqtt_state.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:27355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27355) · [core_mqtt_state.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-292) · [Адаптер LMX: net.lm2:27355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27355)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:301 (coremqtt: MQTT_State_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:27355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27355)


<a id="method-capi_e18f22aa6bc5b44f"></a>
## `MQTT_Status_strerror`

@[declare_mqtt_status_strerror]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `status` | `MQTTStatus_t` | [in] Status, который требуется преобразовать в string. |

**Тип результата LMX:** `const: @char`.

```c
const char * MQTT_Status_strerror ( MQTTStatus_t status )
```

**Нативный результат:** `const char *`.

**Форма вызова [`MQTT_Status_strerror`](../net.lm2#L27432):**

```lm2
net\mqtt\coremqtt\MQTT_Status_strerror(input_status)
```

**Реализация C:** [core_mqtt.c:5467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5467)

Источник: [core_mqtt.h:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1633) · [Адаптер LMX: net.lm2:27426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27426) · [core_mqtt.h:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1634) · [Адаптер LMX: net.lm2:27426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27426) · [core_mqtt.h:1629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1629) · [Адаптер LMX: net.lm2:27426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27426)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1634 (coremqtt: MQTT_Status_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1634) · [Адаптер LMX: net.lm2:27426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27426)


<a id="method-capi_03699fb2de384032"></a>
## `MQTT_Subscribe`

@[declare_mqtt_subscribe]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] Array сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов array pSubscriptionList. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Subscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Subscribe`](../net.lm2#L27734):**

```lm2
net\mqtt\coremqtt\MQTT_Subscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
```

**Реализация C:** [core_mqtt.c:4659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4659)

Источник: [core_mqtt.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-972) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-974) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-911) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-916) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-912) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-915) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-913) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:974 (coremqtt: MQTT_Subscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-974) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720)


<a id="method-capi_24bb9501aa341744"></a>
## `MQTT_Unsubscribe`

@[declare_mqtt_unsubscribe]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Инициализированный MQTT context. |
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] Список сведений о MQTT subscriptions. |
| `subscriptionCount` | `size_t` | [in] Число элементов pSubscriptionList. |
| `packetId` | `uint16_t` | [in] Packet ID, полученный от MQTT_GetPacketId. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Properties, отправляемые в исходящем packet. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Unsubscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_Unsubscribe`](../net.lm2#L27744):**

```lm2
net\mqtt\coremqtt\MQTT_Unsubscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
```

**Реализация C:** [core_mqtt.c:4993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4993)

Источник: [core_mqtt.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1168) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1169) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1102) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1106) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1103) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1105) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720) · [core_mqtt.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1104) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1169 (coremqtt: MQTT_Unsubscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1169) · [Адаптер LMX: net.lm2:27720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27720)


<a id="method-capi_bcd4ef9be2a65be0"></a>
## `MQTT_UpdateDuplicatePublishFlag`

@[declare_mqtt_updateduplicatepublishflag]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pHeader` | `@uint8_t` | [in] Buffer с содержимым header. |
| `set` | `native_bool` | [in] При true flag устанавливается, иначе сбрасывается. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateDuplicatePublishFlag ( uint8_t * pHeader , bool set )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_UpdateDuplicatePublishFlag`](../net.lm2#L29074):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateDuplicatePublishFlag(input_pHeader input_set)
```

**Реализация C:** [core_mqtt_serializer.c:4924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4924)

Источник: [core_mqtt_serializer.h:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1963) · [Адаптер LMX: net.lm2:29066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29066) · [core_mqtt_serializer.h:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1964) · [Адаптер LMX: net.lm2:29066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29066) · [core_mqtt_serializer.h:1957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1957) · [Адаптер LMX: net.lm2:29066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29066) · [core_mqtt_serializer.h:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1958) · [Адаптер LMX: net.lm2:29066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29066)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1964 (coremqtt: MQTT_UpdateDuplicatePublishFlag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1964) · [Адаптер LMX: net.lm2:29066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29066)


<a id="method-capi_636a1cb2ae4111e0"></a>
## `MQTT_UpdateStateAck`

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] ID ACK packet. |
| `packetType` | `MQTTPubAckType_t` | [in] Тип ACK packet: PUBACK, PUBREC, PUBREL или PUBCOMP. |
| `opType` | `MQTTStateOperation_t` | [in] Направление: Send или Receive. |
| `pNewState` | `@MQTTPublishState_t` | [out] Обновлённый publish state. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateStateAck ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTPublishState_t * pNewState )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_UpdateStateAck`](../net.lm2#L28188):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStateAck(input_pMqttContext input_packetId input_packetType input_opType input_pNewState)
```

**Реализация C:** [core_mqtt_state.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1002)

Источник: [core_mqtt_state.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-183) · [Адаптер LMX: net.lm2:28174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28174) · [core_mqtt_state.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-187) · [Адаптер LMX: net.lm2:28174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28174) · [core_mqtt_state.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-174) · [Адаптер LMX: net.lm2:28174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28174) · [core_mqtt_state.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-171) · [Адаптер LMX: net.lm2:28174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28174) · [core_mqtt_state.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-175) · [Адаптер LMX: net.lm2:28174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28174) · [core_mqtt_state.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-172) · [Адаптер LMX: net.lm2:28174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28174) · [core_mqtt_state.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-173) · [Адаптер LMX: net.lm2:28174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28174)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:187 (coremqtt: MQTT_UpdateStateAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-187) · [Адаптер LMX: net.lm2:28174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28174)


<a id="method-capi_1e182755fee5f5cd"></a>
## `MQTT_UpdateStatePublish`

DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Инициализированный MQTT context. |
| `packetId` | `uint16_t` | [in] ID PUBLISH packet. |
| `opType` | `MQTTStateOperation_t` | [in] Направление: Send или Receive. |
| `qos` | `MQTTQoS_t` | [in] 0, 1 или 2. |
| `pNewState` | `@MQTTPublishState_t` | [out] Обновлённый publish state. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateStatePublish ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTStateOperation_t opType , MQTTQoS_t qos , MQTTPublishState_t * pNewState )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_UpdateStatePublish`](../net.lm2#L28222):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStatePublish(input_pMqttContext input_packetId input_opType input_qos input_pNewState)
```

**Реализация C:** [core_mqtt_state.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-880)

Источник: [core_mqtt_state.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:28208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28208) · [core_mqtt_state.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:28208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28208) · [core_mqtt_state.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:28208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28208) · [core_mqtt_state.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-108) · [Адаптер LMX: net.lm2:28208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28208) · [core_mqtt_state.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-112) · [Адаптер LMX: net.lm2:28208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28208) · [core_mqtt_state.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-109) · [Адаптер LMX: net.lm2:28208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28208) · [core_mqtt_state.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-111) · [Адаптер LMX: net.lm2:28208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:122 (coremqtt: MQTT_UpdateStatePublish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:28208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28208)


<a id="method-capi_538191ebd0e4a50f"></a>
## `MQTT_ValidateConnectProperties`

@[declare_mqtt_validateconnectproperties]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer на property builder с CONNECT packet properties. |
| `isRequestProblemInfoSet` | `@native_bool` | [out] Установлено ли поле Request Problem Information в properties. |
| `pPacketMaxSizeValue` | `@uint32_t` | [out] Необязательное место записи Maximum Packet Size из properties; NULL, если результат не нужен. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateConnectProperties ( const MQTTPropBuilder_t * pPropertyBuilder , bool * isRequestProblemInfoSet , uint32_t * pPacketMaxSizeValue )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateConnectProperties`](../net.lm2#L28424):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateConnectProperties(input_pPropertyBuilder input_isRequestProblemInfoSet input_pPacketMaxSizeValue)
```

**Реализация C:** [core_mqtt_serializer.c:5434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5434)

Источник: [core_mqtt_serializer.h:2027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2027) · [Адаптер LMX: net.lm2:28412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28412) · [core_mqtt_serializer.h:2028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2028) · [Адаптер LMX: net.lm2:28412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28412) · [core_mqtt_serializer.h:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2020) · [Адаптер LMX: net.lm2:28412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28412) · [core_mqtt_serializer.h:2021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2021) · [Адаптер LMX: net.lm2:28412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28412) · [core_mqtt_serializer.h:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2018) · [Адаптер LMX: net.lm2:28412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28412)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2028 (coremqtt: MQTT_ValidateConnectProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2028) · [Адаптер LMX: net.lm2:28412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28412)


<a id="method-capi_9c32cba12688eeba"></a>
## `MQTT_ValidateDisconnectProperties`

@[declare_mqtt_validatedisconnectproperties]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `connectSessionExpiry` | `uint32_t` | [in] Интервал истечения сессии, указанный в пакете CONNECT. Нужен для проверки того, что интервал в DISCONNECT не отличается от нуля, если connectSessionExpiry равен нулю. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer на property builder с SUBSCRIBE properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateDisconnectProperties ( uint32_t connectSessionExpiry , const MQTTPropBuilder_t * pPropertyBuilder )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateDisconnectProperties`](../net.lm2#L29118):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateDisconnectProperties(input_connectSessionExpiry input_pPropertyBuilder)
```

**Реализация C:** [core_mqtt_serializer.c:5877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5877)

Источник: [core_mqtt_serializer.h:3166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3166) · [Адаптер LMX: net.lm2:29108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29108) · [core_mqtt_serializer.h:3167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3167) · [Адаптер LMX: net.lm2:29108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29108) · [core_mqtt_serializer.h:3157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3157) · [Адаптер LMX: net.lm2:29108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29108) · [core_mqtt_serializer.h:3161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3161) · [Адаптер LMX: net.lm2:29108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29108)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3167 (coremqtt: MQTT_ValidateDisconnectProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3167) · [Адаптер LMX: net.lm2:29108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29108)


<a id="method-capi_d0381a9f9e922e05"></a>
## `MQTT_ValidatePublishAckProperties`

@[declare_mqtt_validatepublishackproperties]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer на property builder с UNSUBSCRIBE properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishAckProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidatePublishAckProperties`](../net.lm2#L29196):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(input_pPropertyBuilder)
```

<a id="worked-capi_d0381a9f9e922e05"></a>
**Пример на LMX · `MQTT_ValidatePublishAckProperties`**

Вызовем `MQTT_ValidatePublishAckProperties` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(pPropertyBuilder)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt_serializer.c:5747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5747)

Источник: [core_mqtt_serializer.h:3094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3094) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189) · [core_mqtt_serializer.h:3095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3095) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189) · [core_mqtt_serializer.h:3089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3089) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3095 (coremqtt: MQTT_ValidatePublishAckProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3095) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189)


<a id="method-capi_b41a2e035354b90f"></a>
## `MQTT_ValidatePublishParams`

@[declare_mqtt_validatepublishparams]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] Параметры MQTT publish packet. |
| `retainAvailable` | `uint8_t` | [in] Разрешает ли server retained messages. |
| `maxQos` | `uint8_t` | [in] Максимальный QoS, поддерживаемый server. |
| `topicAlias` | `uint16_t` | [in] Topic alias из PUBLISH packet. |
| `maxPacketSize` | `uint32_t` | [in] Максимальный размер packet, допускаемый server. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishParams ( const MQTTPublishInfo_t * pPublishInfo , uint8_t retainAvailable , uint8_t maxQos , uint16_t topicAlias , uint32_t maxPacketSize )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidatePublishParams`](../net.lm2#L28942):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishParams(input_pPublishInfo input_retainAvailable input_maxQos input_topicAlias input_maxPacketSize)
```

**Реализация C:** [core_mqtt_serializer.c:5687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5687)

Источник: [core_mqtt_serializer.h:3078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3078) · [Адаптер LMX: net.lm2:28928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28928) · [core_mqtt_serializer.h:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3079) · [Адаптер LMX: net.lm2:28928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28928) · [core_mqtt_serializer.h:3050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3050) · [Адаптер LMX: net.lm2:28928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28928) · [core_mqtt_serializer.h:3048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3048) · [Адаптер LMX: net.lm2:28928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28928) · [core_mqtt_serializer.h:3046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3046) · [Адаптер LMX: net.lm2:28928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28928) · [core_mqtt_serializer.h:3047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3047) · [Адаптер LMX: net.lm2:28928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28928) · [core_mqtt_serializer.h:3049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3049) · [Адаптер LMX: net.lm2:28928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28928)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3079 (coremqtt: MQTT_ValidatePublishParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3079) · [Адаптер LMX: net.lm2:28928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28928)


<a id="method-capi_3be22df7f6a27719"></a>
## `MQTT_ValidatePublishProperties`

@[declare_mqtt_validatepublishproperties]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `serverTopicAliasMax` | `uint16_t` | [in] Максимальное значение topic alias, допускаемое server. |
| `propBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer на структуру property builder. |
| `topicAlias` | `@uint16_t` | [out] Место записи topic alias, если он присутствует. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishProperties ( uint16_t serverTopicAliasMax , const MQTTPropBuilder_t * propBuilder , uint16_t * topicAlias )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidatePublishProperties`](../net.lm2#L29103):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishProperties(input_serverTopicAliasMax input_propBuilder input_topicAlias)
```

**Реализация C:** [core_mqtt_serializer.c:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5586)

Источник: [core_mqtt_serializer.h:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3035) · [Адаптер LMX: net.lm2:29093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29093) · [core_mqtt_serializer.h:3036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3036) · [Адаптер LMX: net.lm2:29093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29093) · [core_mqtt_serializer.h:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3027) · [Адаптер LMX: net.lm2:29093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29093) · [core_mqtt_serializer.h:3026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3026) · [Адаптер LMX: net.lm2:29093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29093) · [core_mqtt_serializer.h:3028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3028) · [Адаптер LMX: net.lm2:29093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29093)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3036 (coremqtt: MQTT_ValidatePublishProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3036) · [Адаптер LMX: net.lm2:29093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29093)


<a id="method-capi_b0dfb4fc79c2b83c"></a>
## `MQTT_ValidateSubscribeProperties`

@[declare_mqtt_validatesubscribeproperties]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `isSubscriptionIdAvailable` | `native_bool` | [in] Boolean, указывающий, поддерживаются ли subscription identifiers. |
| `propBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer на структуру property builder. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateSubscribeProperties ( bool isSubscriptionIdAvailable , const MQTTPropBuilder_t * propBuilder )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateSubscribeProperties`](../net.lm2#L27609):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateSubscribeProperties(input_isSubscriptionIdAvailable input_propBuilder)
```

**Реализация C:** [core_mqtt_serializer.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5489)

Источник: [core_mqtt_serializer.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2476) · [Адаптер LMX: net.lm2:27601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27601) · [core_mqtt_serializer.h:2477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2477) · [Адаптер LMX: net.lm2:27601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27601) · [core_mqtt_serializer.h:2469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2469) · [Адаптер LMX: net.lm2:27601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27601) · [core_mqtt_serializer.h:2470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2470) · [Адаптер LMX: net.lm2:27601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27601)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2477 (coremqtt: MQTT_ValidateSubscribeProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2477) · [Адаптер LMX: net.lm2:27601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-27601)


<a id="method-capi_3e23495357a397c9"></a>
## `MQTT_ValidateUnsubscribeProperties`

@[declare_mqtt_validateunsubscribeproperties]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer на property builder с UNSUBSCRIBE properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateUnsubscribeProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateUnsubscribeProperties`](../net.lm2#L29203):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(input_pPropertyBuilder)
```

<a id="worked-capi_3e23495357a397c9"></a>
**Пример на LMX · `MQTT_ValidateUnsubscribeProperties`**

Вызовем `MQTT_ValidateUnsubscribeProperties` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(pPropertyBuilder)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [core_mqtt_serializer.c:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3796)

Источник: [core_mqtt_serializer.h:3106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3106) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189) · [core_mqtt_serializer.h:3107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3107) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189) · [core_mqtt_serializer.h:3101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3101) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3107 (coremqtt: MQTT_ValidateUnsubscribeProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3107) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189)


<a id="method-capi_de7bafee284594c3"></a>
## `MQTT_ValidateWillProperties`

@[declare_mqtt_validatewillproperties]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer на property builder с Will properties. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateWillProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

**Нативный результат:** `MQTTStatus_t`.

**Форма вызова [`MQTT_ValidateWillProperties`](../net.lm2#L29210):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateWillProperties(input_pPropertyBuilder)
```

**Реализация C:** [core_mqtt_serializer.c:5081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5081)

Источник: [core_mqtt_serializer.h:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2010) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189) · [core_mqtt_serializer.h:2011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2011) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189) · [core_mqtt_serializer.h:2005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2005) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2011 (coremqtt: MQTT_ValidateWillProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2011) · [Адаптер LMX: net.lm2:29189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29189)


<a id="method-capi_67837a5665a0b094"></a>
## `updateContextWithConnectProps`

Обновляет context MQTT свойствами подключения из конструктора свойств.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pPropBuilder` | `const: @MQTTPropBuilder_t` | [in] pointer на построитель свойств, содержащий свойства MQTT. Не должно быть NULL. |
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [out] pointer на structure свойств соединения, которую необходимо обновить. Не должно быть NULL. |

**Тип результата LMX:** `MQTTStatus_t`.

```c
MQTTStatus_t updateContextWithConnectProps ( const MQTTPropBuilder_t * pPropBuilder , MQTTConnectionProperties_t * pConnectProperties )
```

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

**Форма вызова [`updateContextWithConnectProps`](../net.lm2#L28387):**

```lm2
net\mqtt\coremqtt\updateContextWithConnectProps(input_pPropBuilder input_pConnectProperties)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function обрабатывает построитель свойств и обновляет свойства подключения в context MQTT. Он обрабатывает преобразование и проверку свойств из конструктора свойств в structure свойств подключения.

</details>

**Реализация C:** [core_mqtt_serializer.c:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3012)

Источник: [core_mqtt_serializer.h:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2481) · [Адаптер LMX: net.lm2:28375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28375) · [core_mqtt_serializer.h:2517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2517) · [Адаптер LMX: net.lm2:28375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28375)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2517 (coremqtt: updateContextWithConnectProps)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2517) · [Адаптер LMX: net.lm2:28375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28375)
