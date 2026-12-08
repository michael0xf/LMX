# control_extra:coremqtt — method reference

Pinned source version: `5.0.2`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_9590823e0c0b715a"></a>
## `MQTTPropAdd_AuthData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `authData` | `const_char_ptr` | [in] Pointer to the authentication data. |
| `authDataLength` | `size_t` | [in] Length of the authentication data (must be less than 65536). |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_AuthData ( MQTTPropBuilder_t * pPropertyBuilder , const char * authData , size_t authDataLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_authdata]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_AuthData`](../net.lm2#L28033):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthData(input_pPropertyBuilder input_authData input_authDataLength input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-941)

Source: [core_mqtt_serializer.h:2274](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2274) · [core_mqtt_serializer.h:2275](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2275) · [core_mqtt_serializer.h:2263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2263) · [core_mqtt_serializer.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2264) · [core_mqtt_serializer.h:2265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2265) · [core_mqtt_serializer.h:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2262)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_AuthData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2275)


<a id="method-capi_d36690a449e2d66d"></a>
## `MQTTPropAdd_AuthMethod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `authMethod` | `const_char_ptr` | [in] Pointer to the authentication method string. |
| `authMethodLength` | `size_t` | [in] Length of the authentication method string (must be less than 65536). |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_AuthMethod ( MQTTPropBuilder_t * pPropertyBuilder , const char * authMethod , size_t authMethodLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_authmethod]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_AuthMethod`](../net.lm2#L28050):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthMethod(input_pPropertyBuilder input_authMethod input_authMethodLength input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-913)

Source: [core_mqtt_serializer.h:2250](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2250) · [core_mqtt_serializer.h:2251](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2251) · [core_mqtt_serializer.h:2239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2239) · [core_mqtt_serializer.h:2240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2240) · [core_mqtt_serializer.h:2241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2241) · [core_mqtt_serializer.h:2238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2238)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_AuthMethod](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2251)


<a id="method-capi_2a3ca48202837f0b"></a>
## `MQTTPropAdd_ContentType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `contentType` | `const_char_ptr` | [in] Pointer to the content type string. |
| `contentTypeLength` | `size_t` | [in] Length of the content type string (must be less than 65536). |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ContentType ( MQTTPropBuilder_t * pPropertyBuilder , const char * contentType , size_t contentTypeLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_contenttype]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_ContentType`](../net.lm2#L28067):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ContentType(input_pPropertyBuilder input_contentType input_contentTypeLength input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1126)

Source: [core_mqtt_serializer.h:2433](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2433) · [core_mqtt_serializer.h:2434](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2434) · [core_mqtt_serializer.h:2422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2422) · [core_mqtt_serializer.h:2423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2423) · [core_mqtt_serializer.h:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2424) · [core_mqtt_serializer.h:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_ContentType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2434)


<a id="method-capi_d743d891e5e74115"></a>
## `MQTTPropAdd_CorrelationData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `pCorrelationData` | `const_void_ptr` | [in] Pointer to the correlation data. |
| `correlationLength` | `size_t` | [in] Length of the correlation data (must be less than 65536). |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_CorrelationData ( MQTTPropBuilder_t * pPropertyBuilder , const void * pCorrelationData , size_t correlationLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_correlationdata]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_CorrelationData`](../net.lm2#L28119):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_CorrelationData(input_pPropertyBuilder input_pCorrelationData input_correlationLength input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1098)

Source: [core_mqtt_serializer.h:2409](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2409) · [core_mqtt_serializer.h:2410](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2410) · [core_mqtt_serializer.h:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2399) · [core_mqtt_serializer.h:2398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2398) · [core_mqtt_serializer.h:2400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2400) · [core_mqtt_serializer.h:2397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2397)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_CorrelationData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2410)


<a id="method-capi_8ff26d4df14604b6"></a>
## `MQTTPropAdd_MaxPacketSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `maxPacketSize` | `uint32_t` | [in] The maximum packet size the client is willing to accept. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_MaxPacketSize ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t maxPacketSize , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_maxpacketsize]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_MaxPacketSize`](../net.lm2#L28260):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(input_pPropertyBuilder input_maxPacketSize input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-844)

Source: [core_mqtt_serializer.h:2161](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2161) · [core_mqtt_serializer.h:2162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2162) · [core_mqtt_serializer.h:2151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2151) · [core_mqtt_serializer.h:2152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2152) · [core_mqtt_serializer.h:2150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2150)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_MaxPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2162)


<a id="method-capi_2c930bdfdfc96837"></a>
## `MQTTPropAdd_MessageExpiry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `messageExpiry` | `uint32_t` | [in] The message expiry interval in seconds. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_MessageExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t messageExpiry , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_messageexpiry]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_MessageExpiry`](../net.lm2#L28275):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MessageExpiry(input_pPropertyBuilder input_messageExpiry input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1004)

Source: [core_mqtt_serializer.h:2319](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2319) · [core_mqtt_serializer.h:2320](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2320) · [core_mqtt_serializer.h:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2309) · [core_mqtt_serializer.h:2310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2310) · [core_mqtt_serializer.h:2308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2308)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_MessageExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2320)


<a id="method-capi_b7dfa846bf6e3535"></a>
## `MQTTPropAdd_PayloadFormat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `payloadFormat` | `native_bool` | [in] Boolean indicating the payload format (true for UTF-8, false for unspecified bytes). |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_PayloadFormat ( MQTTPropBuilder_t * pPropertyBuilder , bool payloadFormat , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_payloadformat]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_PayloadFormat`](../net.lm2#L28136):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_PayloadFormat(input_pPropertyBuilder input_payloadFormat input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-989)

Source: [core_mqtt_serializer.h:2297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2297) · [core_mqtt_serializer.h:2298](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2298) · [core_mqtt_serializer.h:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2288) · [core_mqtt_serializer.h:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2286) · [core_mqtt_serializer.h:2287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2287)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_PayloadFormat](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2298)


<a id="method-capi_a6358408d2ebaee5"></a>
## `MQTTPropAdd_ReasonString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `pReasonString` | `const_char_ptr` | [in] Pointer to the reason string. |
| `reasonStringLength` | `size_t` | [in] Length of the reason string (must be less than 65536). |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ReasonString ( MQTTPropBuilder_t * pPropertyBuilder , const char * pReasonString , size_t reasonStringLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_reasonstring]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_ReasonString`](../net.lm2#L28084):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReasonString(input_pPropertyBuilder input_pReasonString input_reasonStringLength input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1154)

Source: [core_mqtt_serializer.h:2457](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2457) · [core_mqtt_serializer.h:2458](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2458) · [core_mqtt_serializer.h:2448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2448) · [core_mqtt_serializer.h:2445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2445) · [core_mqtt_serializer.h:2446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2446) · [core_mqtt_serializer.h:2447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2447)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_ReasonString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2458)


<a id="method-capi_2f2fc5cf39ceddfb"></a>
## `MQTTPropAdd_ReceiveMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `receiveMax` | `uint16_t` | [in] The maximum number of QoS 1 and QoS 2 messages allowed to be received simultaneously. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ReceiveMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t receiveMax , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_receivemax]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_ReceiveMax`](../net.lm2#L28214):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReceiveMax(input_pPropertyBuilder input_receiveMax input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-819)

Source: [core_mqtt_serializer.h:2139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2139) · [core_mqtt_serializer.h:2140](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2140) · [core_mqtt_serializer.h:2130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2130) · [core_mqtt_serializer.h:2127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2127) · [core_mqtt_serializer.h:2128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2128)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_ReceiveMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2140)


<a id="method-capi_b537bf9daa59358a"></a>
## `MQTTPropAdd_RequestProbInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `requestProblemInfo` | `native_bool` | [in] Boolean indicating whether problem information is requested. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_RequestProbInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestProblemInfo , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_requestprobinfo]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_RequestProbInfo`](../net.lm2#L28151):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestProbInfo(input_pPropertyBuilder input_requestProblemInfo input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-898)

Source: [core_mqtt_serializer.h:2227](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2227) · [core_mqtt_serializer.h:2228](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2228) · [core_mqtt_serializer.h:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2218) · [core_mqtt_serializer.h:2216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2216) · [core_mqtt_serializer.h:2217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2217)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_RequestProbInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2228)


<a id="method-capi_0e6d8357c5b44597"></a>
## `MQTTPropAdd_RequestRespInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `requestResponseInfo` | `native_bool` | [in] Boolean indicating whether response information is requested. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_RequestRespInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestResponseInfo , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_requestrespinfo]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_RequestRespInfo`](../net.lm2#L28166):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestRespInfo(input_pPropertyBuilder input_requestResponseInfo input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-883)

Source: [core_mqtt_serializer.h:2205](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2205) · [core_mqtt_serializer.h:2206](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2206) · [core_mqtt_serializer.h:2196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2196) · [core_mqtt_serializer.h:2194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2194) · [core_mqtt_serializer.h:2195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2195)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_RequestRespInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2206)


<a id="method-capi_62aad1d266c3c4bf"></a>
## `MQTTPropAdd_ResponseTopic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `responseTopic` | `const_char_ptr` | [in] Pointer to the response topic string. |
| `responseTopicLength` | `size_t` | [in] Length of the response topic string (must be less than 65536). |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ResponseTopic ( MQTTPropBuilder_t * pPropertyBuilder , const char * responseTopic , size_t responseTopicLength , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_responsetopic]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_ResponseTopic`](../net.lm2#L28101):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ResponseTopic(input_pPropertyBuilder input_responseTopic input_responseTopicLength input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1055)

Source: [core_mqtt_serializer.h:2386](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2386) · [core_mqtt_serializer.h:2387](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2387) · [core_mqtt_serializer.h:2377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2377) · [core_mqtt_serializer.h:2374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2374) · [core_mqtt_serializer.h:2375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2375) · [core_mqtt_serializer.h:2376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2376)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_ResponseTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2387)


<a id="method-capi_020adaadf5d8cbec"></a>
## `MQTTPropAdd_SessionExpiry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `sessionExpiry` | `uint32_t` | [in] The Session Expiry Interval in seconds. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for validation. Can be NULL to skip packet type validation. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_SessionExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t sessionExpiry , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_sessionexpiry]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_SessionExpiry`](../net.lm2#L28290):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SessionExpiry(input_pPropertyBuilder input_sessionExpiry input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-805)

Source: [core_mqtt_serializer.h:2116](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2116) · [core_mqtt_serializer.h:2117](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2117) · [core_mqtt_serializer.h:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2108) · [core_mqtt_serializer.h:2106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2106) · [core_mqtt_serializer.h:2107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2107)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_SessionExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2117)


<a id="method-capi_f2eeb239943134d3"></a>
## `MQTTPropAdd_SubscriptionId`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure where the Subscription Identifier will be added. Must not be NULL. |
| `subscriptionId` | `uint32_t` | [in] The Subscription Identifier value to be added. Must be greater than 0. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_SubscriptionId ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t subscriptionId , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_subscriptionid]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_SubscriptionId`](../net.lm2#L28306):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SubscriptionId(input_pPropertyBuilder input_subscriptionId input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-615)

Source: [core_mqtt_serializer.h:2073](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2073) · [core_mqtt_serializer.h:2074](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2074) · [core_mqtt_serializer.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2043) · [core_mqtt_serializer.h:2038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2038) · [core_mqtt_serializer.h:2041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2041)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_SubscriptionId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2074)


<a id="method-capi_ad3351b550a5c591"></a>
## `MQTTPropAdd_TopicAlias`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `topicAlias` | `uint16_t` | [in] The topic alias value. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_TopicAlias ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAlias , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_topicalias]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_TopicAlias`](../net.lm2#L28244):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAlias(input_pPropertyBuilder input_topicAlias input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1030)

Source: [core_mqtt_serializer.h:2363](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2363) · [core_mqtt_serializer.h:2364](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2364) · [core_mqtt_serializer.h:2354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2354) · [core_mqtt_serializer.h:2352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2352) · [core_mqtt_serializer.h:2353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_TopicAlias](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2364)


<a id="method-capi_c776ab01a844035e"></a>
## `MQTTPropAdd_TopicAliasMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `topicAliasMax` | `uint16_t` | [in] The maximum value of topic alias accepted by the client. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_TopicAliasMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAliasMax , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_topicaliasmax]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_TopicAliasMax`](../net.lm2#L28229):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAliasMax(input_pPropertyBuilder input_topicAliasMax input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-869)

Source: [core_mqtt_serializer.h:2183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2183) · [core_mqtt_serializer.h:2184](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2184) · [core_mqtt_serializer.h:2174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2174) · [core_mqtt_serializer.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2172) · [core_mqtt_serializer.h:2173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2173)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_TopicAliasMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2184)


<a id="method-capi_30ec8b5e42c644d0"></a>
## `MQTTPropAdd_UserProp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `userProperty` | `@const_MQTTUserProperty_t` | [in] The User Property to be added. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_UserProp ( MQTTPropBuilder_t * pPropertyBuilder , const MQTTUserProperty_t * userProperty , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_userprop]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_UserProp`](../net.lm2#L28182):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_UserProp(input_pPropertyBuilder input_userProperty input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-694)

Source: [core_mqtt_serializer.h:2095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2095) · [core_mqtt_serializer.h:2096](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2096) · [core_mqtt_serializer.h:2086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2086) · [core_mqtt_serializer.h:2084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2084) · [core_mqtt_serializer.h:2085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2085)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_UserProp](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2096)


<a id="method-capi_5d34096de6257af0"></a>
## `MQTTPropAdd_WillDelayInterval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `willDelayInterval` | `uint32_t` | [in] Will Delay Interval in seconds. |
| `pOptionalMqttPacketType` | `const_uint8_t_ptr` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_WillDelayInterval ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t willDelayInterval , const uint8_t * pOptionalMqttPacketType )
```

@[declare_mqttpropadd_willdelayinterval]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_WillDelayInterval`](../net.lm2#L28321):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_WillDelayInterval(input_pPropertyBuilder input_willDelayInterval input_pOptionalMqttPacketType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_serializer.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1017)

Source: [core_mqtt_serializer.h:2341](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2341) · [core_mqtt_serializer.h:2342](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2342) · [core_mqtt_serializer.h:2332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2332) · [core_mqtt_serializer.h:2330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2330) · [core_mqtt_serializer.h:2331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2331)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_WillDelayInterval](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2342)


<a id="method-capi_4df13b8cc858d3dd"></a>
## `MQTTPropGet_AssignedClientId`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pClientId` | `const_char_ptr_ptr` | [out] Pointer to store the assigned client identifier string. |
| `pClientIdLength` | `@size_t` | [out] Pointer to store the client identifier length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AssignedClientId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pClientId , size_t * pClientIdLength )
```

@[declare_mqttpropget_assignedclientid]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_AssignedClientId`](../net.lm2#L28740):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AssignedClientId(input_pPropertyBuilder input_currentIndex input_pClientId input_pClientIdLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-668)

Source: [core_mqtt_serializer.h:2721](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2721) · [core_mqtt_serializer.h:2722](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2722) · [core_mqtt_serializer.h:2714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2714) · [core_mqtt_serializer.h:2715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2715) · [core_mqtt_serializer.h:2716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2716) · [core_mqtt_serializer.h:2713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2713)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_AssignedClientId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2722)


<a id="method-capi_f5d4a3ead5ec06ac"></a>
## `MQTTPropGet_AuthData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pAuthData` | `const_char_ptr_ptr` | [out] Pointer to store the authentication data. |
| `pAuthDataLen` | `@size_t` | [out] Pointer to store the authentication data length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AuthData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthData , size_t * pAuthDataLen )
```

@[declare_mqttpropget_authdata]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_AuthData`](../net.lm2#L28706):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthData(input_pPropertyBuilder input_currentIndex input_pAuthData input_pAuthDataLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-763)

Source: [core_mqtt_serializer.h:2891](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2891) · [core_mqtt_serializer.h:2892](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2892) · [core_mqtt_serializer.h:2884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2884) · [core_mqtt_serializer.h:2885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2885) · [core_mqtt_serializer.h:2886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2886) · [core_mqtt_serializer.h:2883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2883)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_AuthData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2892)


<a id="method-capi_66dfc5b4549f9771"></a>
## `MQTTPropGet_AuthMethod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pAuthMethod` | `const_char_ptr_ptr` | [out] Pointer to store the authentication method string. |
| `pAuthMethodLen` | `@size_t` | [out] Pointer to store the authentication method length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AuthMethod ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthMethod , size_t * pAuthMethodLen )
```

@[declare_mqttpropget_authmethod]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_AuthMethod`](../net.lm2#L28723):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthMethod(input_pPropertyBuilder input_currentIndex input_pAuthMethod input_pAuthMethodLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-753)

Source: [core_mqtt_serializer.h:2873](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2873) · [core_mqtt_serializer.h:2874](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2874) · [core_mqtt_serializer.h:2866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2866) · [core_mqtt_serializer.h:2867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2867) · [core_mqtt_serializer.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2868) · [core_mqtt_serializer.h:2865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2865)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_AuthMethod](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2874)


<a id="method-capi_1bce9e276fbf2c61"></a>
## `MQTTPropGet_ContentType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder containing the properties. |
| `currentIndex` | `@size_t` | [in,out] Pointer to the current index in the property buffer. Updated to point past the property on success. |
| `pContentType` | `const_char_ptr_ptr` | [out] Pointer to store the extracted Content Type string. |
| `pContentTypeLength` | `@size_t` | [out] Pointer to store the length of the Content Type string. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ContentType ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pContentType , size_t * pContentTypeLength )
```

@[declare_mqttpropget_contenttype]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ContentType`](../net.lm2#L28757):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ContentType(input_pPropertyBuilder input_currentIndex input_pContentType input_pContentTypeLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-872)

Source: [core_mqtt_serializer.h:3014](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3014) · [core_mqtt_serializer.h:3015](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3015) · [core_mqtt_serializer.h:3006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3006) · [core_mqtt_serializer.h:3008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3008) · [core_mqtt_serializer.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3009) · [core_mqtt_serializer.h:3005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3005)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ContentType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3015)


<a id="method-capi_994fcabe5bca3fc0"></a>
## `MQTTPropGet_CorrelationData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pCorrelationData` | `const_char_ptr_ptr` | [out] Pointer to store the correlation data. |
| `pCorrelationDataLength` | `@size_t` | [out] Pointer to store the correlation data length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_CorrelationData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pCorrelationData , size_t * pCorrelationDataLength )
```

@[declare_mqttpropget_correlationdata]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_CorrelationData`](../net.lm2#L28774):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_CorrelationData(input_pPropertyBuilder input_currentIndex input_pCorrelationData input_pCorrelationDataLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-810)

Source: [core_mqtt_serializer.h:2975](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2975) · [core_mqtt_serializer.h:2976](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2976) · [core_mqtt_serializer.h:2968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2968) · [core_mqtt_serializer.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2969) · [core_mqtt_serializer.h:2970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2970) · [core_mqtt_serializer.h:2967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2967)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_CorrelationData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2976)


<a id="method-capi_313dd111494ea9cf"></a>
## `MQTTPropGet_MaxPacketSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pMaxPacketSize` | `@uint32_t` | [out] Pointer to store the maximum packet size in bytes. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MaxPacketSize ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMaxPacketSize )
```

@[declare_mqttpropget_maxpacketsize]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_MaxPacketSize`](../net.lm2#L28935):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxPacketSize(input_pPropertyBuilder input_currentIndex input_pMaxPacketSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-659)

Source: [core_mqtt_serializer.h:2704](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2704) · [core_mqtt_serializer.h:2705](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2705) · [core_mqtt_serializer.h:2698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2698) · [core_mqtt_serializer.h:2699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2699) · [core_mqtt_serializer.h:2697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2697)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_MaxPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2705)


<a id="method-capi_afeb82016f0cac8d"></a>
## `MQTTPropGet_MaxQos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pMaxQos` | `@uint8_t` | [out] Pointer to store the maximum QoS level (0, 1, or 2). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MaxQos ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pMaxQos )
```

@[declare_mqttpropget_maxqos]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_MaxQos`](../net.lm2#L28996):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxQos(input_pPropertyBuilder input_currentIndex input_pMaxQos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-641)

Source: [core_mqtt_serializer.h:2672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2672) · [core_mqtt_serializer.h:2673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2673) · [core_mqtt_serializer.h:2666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2666) · [core_mqtt_serializer.h:2667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2667) · [core_mqtt_serializer.h:2665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2665)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_MaxQos](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2673)


<a id="method-capi_6c4768da95a75b52"></a>
## `MQTTPropGet_MessageExpiryInterval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pMessageExpiry` | `@uint32_t` | [out] Pointer to store the message expiry interval in seconds. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MessageExpiryInterval ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMessageExpiry )
```

@[declare_mqttpropget_messageexpiryinterval]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_MessageExpiryInterval`](../net.lm2#L28950):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MessageExpiryInterval(input_pPropertyBuilder input_currentIndex input_pMessageExpiry)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-782)

Source: [core_mqtt_serializer.h:2924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2924) · [core_mqtt_serializer.h:2925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2925) · [core_mqtt_serializer.h:2918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2918) · [core_mqtt_serializer.h:2919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2919) · [core_mqtt_serializer.h:2917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2917)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_MessageExpiryInterval](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2925)


<a id="method-capi_8b36683648f32e7d"></a>
## `MQTTPropGet_PayloadFormatIndicator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pPayloadFormat` | `@uint8_t` | [out] Pointer to store the payload format indicator (0=unspecified, 1=UTF-8). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_PayloadFormatIndicator ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pPayloadFormat )
```

@[declare_mqttpropget_payloadformatindicator]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_PayloadFormatIndicator`](../net.lm2#L29011):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_PayloadFormatIndicator(input_pPropertyBuilder input_currentIndex input_pPayloadFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-773)

Source: [core_mqtt_serializer.h:2908](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2908) · [core_mqtt_serializer.h:2909](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2909) · [core_mqtt_serializer.h:2902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2902) · [core_mqtt_serializer.h:2903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2903) · [core_mqtt_serializer.h:2901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2901)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_PayloadFormatIndicator](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2909)


<a id="method-capi_af2ceab6c9c14cd1"></a>
## `MQTTPropGet_ReasonString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pReasonString` | `const_char_ptr_ptr` | [out] Pointer to store the reason string. |
| `pReasonStringLength` | `@size_t` | [out] Pointer to store the reason string length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ReasonString ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pReasonString , size_t * pReasonStringLength )
```

@[declare_mqttpropget_reasonstring]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ReasonString`](../net.lm2#L28791):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReasonString(input_pPropertyBuilder input_currentIndex input_pReasonString input_pReasonStringLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-687)

Source: [core_mqtt_serializer.h:2755](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2755) · [core_mqtt_serializer.h:2756](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2756) · [core_mqtt_serializer.h:2748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2748) · [core_mqtt_serializer.h:2747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2747) · [core_mqtt_serializer.h:2749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2749) · [core_mqtt_serializer.h:2750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2750)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ReasonString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2756)


<a id="method-capi_ceb36551d122890d"></a>
## `MQTTPropGet_ReceiveMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pReceiveMax` | `@uint16_t` | [out] Pointer to store the receive maximum value. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ReceiveMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pReceiveMax )
```

@[declare_mqttpropget_receivemax]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ReceiveMax`](../net.lm2#L28874):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReceiveMax(input_pPropertyBuilder input_currentIndex input_pReceiveMax)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-632)

Source: [core_mqtt_serializer.h:2656](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2656) · [core_mqtt_serializer.h:2657](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2657) · [core_mqtt_serializer.h:2650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2650) · [core_mqtt_serializer.h:2649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2649) · [core_mqtt_serializer.h:2651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2651)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ReceiveMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2657)


<a id="method-capi_7085adc8c382cab7"></a>
## `MQTTPropGet_ResponseInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pResponseInfo` | `const_char_ptr_ptr` | [out] Pointer to store the response information string. |
| `pResponseInfoLength` | `@size_t` | [out] Pointer to store the response information length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ResponseInfo ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseInfo , size_t * pResponseInfoLength )
```

@[declare_mqttpropget_responseinfo]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ResponseInfo`](../net.lm2#L28808):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseInfo(input_pPropertyBuilder input_currentIndex input_pResponseInfo input_pResponseInfoLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-733)

Source: [core_mqtt_serializer.h:2837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2837) · [core_mqtt_serializer.h:2838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2838) · [core_mqtt_serializer.h:2830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2830) · [core_mqtt_serializer.h:2829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2829) · [core_mqtt_serializer.h:2831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2831) · [core_mqtt_serializer.h:2832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2832)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ResponseInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2838)


<a id="method-capi_718501402e74148a"></a>
## `MQTTPropGet_ResponseTopic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pResponseTopic` | `const_char_ptr_ptr` | [out] Pointer to store the response topic string. |
| `pResponseTopicLength` | `@size_t` | [out] Pointer to store the response topic length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ResponseTopic ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseTopic , size_t * pResponseTopicLength )
```

@[declare_mqttpropget_responsetopic]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ResponseTopic`](../net.lm2#L28825):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseTopic(input_pPropertyBuilder input_currentIndex input_pResponseTopic input_pResponseTopicLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-800)

Source: [core_mqtt_serializer.h:2957](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2957) · [core_mqtt_serializer.h:2958](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2958) · [core_mqtt_serializer.h:2950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2950) · [core_mqtt_serializer.h:2949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2949) · [core_mqtt_serializer.h:2951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2951) · [core_mqtt_serializer.h:2952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2952)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ResponseTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2958)


<a id="method-capi_4df11d3c4cb3970e"></a>
## `MQTTPropGet_RetainAvailable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pRetainAvailable` | `@uint8_t` | [out] Pointer to store the retain available flag (0 or 1). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_RetainAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pRetainAvailable )
```

@[declare_mqttpropget_retainavailable]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_RetainAvailable`](../net.lm2#L29026):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_RetainAvailable(input_pPropertyBuilder input_currentIndex input_pRetainAvailable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-650)

Source: [core_mqtt_serializer.h:2688](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2688) · [core_mqtt_serializer.h:2689](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2689) · [core_mqtt_serializer.h:2682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2682) · [core_mqtt_serializer.h:2681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2681) · [core_mqtt_serializer.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2683)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_RetainAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2689)


<a id="method-capi_de796e6810948947"></a>
## `MQTTPropGet_ServerKeepAlive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pServerKeepAlive` | `@uint16_t` | [out] Pointer to store the server keep alive interval in seconds. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ServerKeepAlive ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pServerKeepAlive )
```

@[declare_mqttpropget_serverkeepalive]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ServerKeepAlive`](../net.lm2#L28889):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerKeepAlive(input_pPropertyBuilder input_currentIndex input_pServerKeepAlive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-724)

Source: [core_mqtt_serializer.h:2820](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2820) · [core_mqtt_serializer.h:2821](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2821) · [core_mqtt_serializer.h:2814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2814) · [core_mqtt_serializer.h:2813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2813) · [core_mqtt_serializer.h:2815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2815)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ServerKeepAlive](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2821)


<a id="method-capi_fa824fe3a138a975"></a>
## `MQTTPropGet_ServerRef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pServerRef` | `const_char_ptr_ptr` | [out] Pointer to store the server reference string. |
| `pServerRefLength` | `@size_t` | [out] Pointer to store the server reference length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ServerRef ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pServerRef , size_t * pServerRefLength )
```

@[declare_mqttpropget_serverref]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ServerRef`](../net.lm2#L28842):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerRef(input_pPropertyBuilder input_currentIndex input_pServerRef input_pServerRefLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-743)

Source: [core_mqtt_serializer.h:2855](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2855) · [core_mqtt_serializer.h:2856](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2856) · [core_mqtt_serializer.h:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2848) · [core_mqtt_serializer.h:2847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2847) · [core_mqtt_serializer.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2849) · [core_mqtt_serializer.h:2850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2850)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ServerRef](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2856)


<a id="method-capi_37af41d7ad40d16b"></a>
## `MQTTPropGet_SessionExpiry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pSessionExpiry` | `@uint32_t` | [out] Pointer to store the session expiry interval in seconds. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SessionExpiry ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSessionExpiry )
```

@[declare_mqttpropget_sessionexpiry]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_SessionExpiry`](../net.lm2#L28965):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SessionExpiry(input_pPropertyBuilder input_currentIndex input_pSessionExpiry)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-623)

Source: [core_mqtt_serializer.h:2640](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2640) · [core_mqtt_serializer.h:2641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2641) · [core_mqtt_serializer.h:2634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2634) · [core_mqtt_serializer.h:2633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2633) · [core_mqtt_serializer.h:2635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2635)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_SessionExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2641)


<a id="method-capi_223da0a4e30d4087"></a>
## `MQTTPropGet_SharedSubAvailable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pSharedSubAvailable` | `@uint8_t` | [out] Pointer to store the shared subscription available flag (0 or 1). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SharedSubAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSharedSubAvailable )
```

@[declare_mqttpropget_sharedsubavailable]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_SharedSubAvailable`](../net.lm2#L29041):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SharedSubAvailable(input_pPropertyBuilder input_currentIndex input_pSharedSubAvailable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-715)

Source: [core_mqtt_serializer.h:2804](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2804) · [core_mqtt_serializer.h:2805](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2805) · [core_mqtt_serializer.h:2798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2798) · [core_mqtt_serializer.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2797) · [core_mqtt_serializer.h:2799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2799)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_SharedSubAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2805)


<a id="method-capi_aa57318c129bd9f3"></a>
## `MQTTPropGet_SubsIdAvailable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pSubsIdAvailable` | `@uint8_t` | [out] Pointer to store the subscription identifier available flag (0 or 1). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SubsIdAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSubsIdAvailable )
```

@[declare_mqttpropget_subsidavailable]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_SubsIdAvailable`](../net.lm2#L29056):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubsIdAvailable(input_pPropertyBuilder input_currentIndex input_pSubsIdAvailable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-706)

Source: [core_mqtt_serializer.h:2788](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2788) · [core_mqtt_serializer.h:2789](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2789) · [core_mqtt_serializer.h:2782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2782) · [core_mqtt_serializer.h:2781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2781) · [core_mqtt_serializer.h:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2783)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_SubsIdAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2789)


<a id="method-capi_c647db9401085c99"></a>
## `MQTTPropGet_SubscriptionId`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pSubscriptionId` | `@uint32_t` | [out] Pointer to store the subscription identifier (variable byte integer). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SubscriptionId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSubscriptionId )
```

@[declare_mqttpropget_subscriptionid]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_SubscriptionId`](../net.lm2#L28980):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubscriptionId(input_pPropertyBuilder input_currentIndex input_pSubscriptionId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-820)

Source: [core_mqtt_serializer.h:2992](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2992) · [core_mqtt_serializer.h:2993](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2993) · [core_mqtt_serializer.h:2986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2986) · [core_mqtt_serializer.h:2985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2985) · [core_mqtt_serializer.h:2987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2987)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_SubscriptionId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2993)


<a id="method-capi_51b14ea12f0a4d41"></a>
## `MQTTPropGet_TopicAlias`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pTopicAlias` | `@uint16_t` | [out] Pointer to store the topic alias value. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_TopicAlias ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAlias )
```

@[declare_mqttpropget_topicalias]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_TopicAlias`](../net.lm2#L28919):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAlias(input_pPropertyBuilder input_currentIndex input_pTopicAlias)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-791)

Source: [core_mqtt_serializer.h:2940](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2940) · [core_mqtt_serializer.h:2941](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2941) · [core_mqtt_serializer.h:2934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2934) · [core_mqtt_serializer.h:2933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2933) · [core_mqtt_serializer.h:2935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2935)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_TopicAlias](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2941)


<a id="method-capi_50ab2678c1a342fa"></a>
## `MQTTPropGet_TopicAliasMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pTopicAliasMax` | `@uint16_t` | [out] Pointer to store the topic alias maximum value. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_TopicAliasMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAliasMax )
```

@[declare_mqttpropget_topicaliasmax]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_TopicAliasMax`](../net.lm2#L28904):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAliasMax(input_pPropertyBuilder input_currentIndex input_pTopicAliasMax)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-678)

Source: [core_mqtt_serializer.h:2738](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2738) · [core_mqtt_serializer.h:2739](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2739) · [core_mqtt_serializer.h:2732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2732) · [core_mqtt_serializer.h:2731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2731) · [core_mqtt_serializer.h:2733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2733)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_TopicAliasMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2739)


<a id="method-capi_49382cee898c331d"></a>
## `MQTTPropGet_UserProp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pUserProperty` | `@MQTTUserProperty_t` | [out] Pointer to store the user property key-value pair. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_UserProp ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , MQTTUserProperty_t * pUserProperty )
```

@[declare_mqttpropget_userprop]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_UserProp`](../net.lm2#L28858):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_UserProp(input_pPropertyBuilder input_currentIndex input_pUserProperty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-566)

Source: [core_mqtt_serializer.h:2624](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2624) · [core_mqtt_serializer.h:2625](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2625) · [core_mqtt_serializer.h:2618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2618) · [core_mqtt_serializer.h:2617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2617) · [core_mqtt_serializer.h:2619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2619)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_UserProp](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2625)


<a id="method-capi_7bce458e30f97dc3"></a>
## `MQTTPropGet_WildcardId`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pWildcardAvailable` | `@uint8_t` | [out] Pointer to store the wildcard subscription available flag (0 or 1). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_WildcardId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pWildcardAvailable )
```

@[declare_mqttpropget_wildcardid]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_WildcardId`](../net.lm2#L29071):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_WildcardId(input_pPropertyBuilder input_currentIndex input_pWildcardAvailable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-697)

Source: [core_mqtt_serializer.h:2772](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2772) · [core_mqtt_serializer.h:2773](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2773) · [core_mqtt_serializer.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2766) · [core_mqtt_serializer.h:2765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2765) · [core_mqtt_serializer.h:2767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2767)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_WildcardId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2773)


<a id="method-capi_496dc9102fa575a2"></a>
## `MQTTPropertyBuilder_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Property builder to initialize. |
| `buffer` | `@uint8_t` | [in] Buffer to store the properties. |
| `length` | `size_t` | [in] Length of the buffer. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropertyBuilder_Init ( MQTTPropBuilder_t * pPropertyBuilder , uint8_t * buffer , size_t length )
```

@[declare_mqttpropertybuilder_init]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropertyBuilder_Init`](../net.lm2#L28197):**

```lm2
net\mqtt\coremqtt\MQTTPropertyBuilder_Init(input_pPropertyBuilder input_buffer input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5044)

Source: [core_mqtt_serializer.h:1996](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1996) · [core_mqtt_serializer.h:1997](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1997) · [core_mqtt_serializer.h:1989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1989) · [core_mqtt_serializer.h:1990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1990) · [core_mqtt_serializer.h:1988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1988)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropertyBuilder_Init](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1997)


<a id="method-capi_7c8d14d19559ee84"></a>
## `MQTT_CalculateStateAck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packetType` | `MQTTPubAckType_t` | [in] PUBACK, PUBREC, PUBREL, or PUBCOMP. |
| `opType` | `MQTTStateOperation_t` | [in] Send or Receive. |
| `qos` | `MQTTQoS_t` | [in] 1 or 2. |

**LMX result type:** `MQTTPublishState_t`.

```c
MQTTPublishState_t MQTT_CalculateStateAck ( MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTQoS_t qos )
```

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

**Native result:** `MQTTPublishState_t`.

**Call shape [`MQTT_CalculateStateAck`](../net.lm2#L27774):**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStateAck(input_packetType input_opType input_qos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_state.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-654)

Source: [core_mqtt_state.h:158](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L158) · [core_mqtt_state.h:162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L162) · [core_mqtt_state.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L152) · [core_mqtt_state.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L151) · [core_mqtt_state.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L153)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_CalculateStateAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L162)


<a id="method-capi_a4fb5bb74c01c85d"></a>
## `MQTT_CalculateStatePublish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opType` | `MQTTStateOperation_t` | [in] Send or Receive. |
| `qos` | `MQTTQoS_t` | [in] 0, 1, or 2. |

**LMX result type:** `MQTTPublishState_t`.

```c
MQTTPublishState_t MQTT_CalculateStatePublish ( MQTTStateOperation_t opType , MQTTQoS_t qos )
```

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

**Native result:** `MQTTPublishState_t`.

**Call shape [`MQTT_CalculateStatePublish`](../net.lm2#L27787):**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStatePublish(input_opType input_qos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_state.c:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-851)

Source: [core_mqtt_state.h:96](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L96) · [core_mqtt_state.h:100](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L100) · [core_mqtt_state.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L90) · [core_mqtt_state.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_CalculateStatePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L100)


<a id="method-capi_199a2d89cd1ea87e"></a>
## `MQTT_CancelCallback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@const_MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] packet ID corresponding to the outstanding publish. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_CancelCallback ( const MQTTContext_t * pContext , uint16_t packetId )
```

@[declare_mqtt_cancelcallback]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_CancelCallback`](../net.lm2#L28404):**

```lm2
net\mqtt\coremqtt\MQTT_CancelCallback(input_pContext input_packetId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4353)

Source: [core_mqtt.h:1076](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1076) · [core_mqtt.h:1077](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1077) · [core_mqtt.h:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1070) · [core_mqtt.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1071)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_CancelCallback](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1077)


<a id="method-capi_df2fdfdc9ff9f04e"></a>
## `MQTT_CheckConnectStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@const_MQTTContext_t` | [in] Initialized MQTT context. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_CheckConnectStatus ( const MQTTContext_t * pContext )
```

@[declare_mqtt_checkconnectstatus]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_CheckConnectStatus`](../net.lm2#L29420):**

```lm2
net\mqtt\coremqtt\MQTT_CheckConnectStatus(input_pContext)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4385)

Source: [core_mqtt.h:735](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L735) · [core_mqtt.h:736](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L736) · [core_mqtt.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L728)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_CheckConnectStatus](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L736)


<a id="method-capi_9c0abddd63d2f0e4"></a>
## `MQTT_Connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |
| `pConnectInfo` | `@const_MQTTConnectInfo_t` | [in] MQTT CONNECT packet information. |
| `pWillInfo` | `@const_MQTTPublishInfo_t` | [in] Last Will and Testament. Pass NULL if Last Will and Testament is not used. |
| `timeoutMs` | `uint32_t` | [in] Maximum time in milliseconds to wait for a CONNACK packet. A zero timeout makes use of the retries for receiving CONNACK as configured with #MQTT_MAX_CONNACK_RECEIVE_RETRY_COUNT. |
| `pSessionPresent` | `@native_bool` | [out] This value will be set to true if a previous session was present; otherwise it will be set to false. It is only relevant if not establishing a clean session. |
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |
| `pWillPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Will Properties to be sent in the outgoing packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Connect ( MQTTContext_t * pContext , const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , uint32_t timeoutMs , bool * pSessionPresent , MQTTPropBuilder_t * pPropertyBuilder , const MQTTPropBuilder_t * pWillPropertyBuilder )
```

@[declare_mqtt_connect]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Connect`](../net.lm2#L27929):**

```lm2
net\mqtt\coremqtt\MQTT_Connect(input_pContext input_pConnectInfo input_pWillInfo input_timeoutMs input_pSessionPresent input_pPropertyBuilder input_pWillPropertyBuilder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4426)

Source: [core_mqtt.h:897](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L897) · [core_mqtt.h:898](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L898) · [core_mqtt.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L759) · [core_mqtt.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L758) · [core_mqtt.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L765) · [core_mqtt.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L767) · [core_mqtt.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L760) · [core_mqtt.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L766) · [core_mqtt.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L762)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Connect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L898)


<a id="method-capi_9364256606c4f124"></a>
## `MQTT_DeserializeAck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIncomingPacket` | `@const_MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t containing the buffer. |
| `pPacketId` | `@uint16_t` | [out] The packet ID obtained from the buffer. |
| `pReasonCode` | `@MQTTReasonCodeInfo_t` | [out] Struct to store reason code(s) from the acknowledgment packet. Contains the success/failure status of the corresponding request. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] Struct to store the deserialized acknowledgment properties. Will contain any MQTT v5.0 properties included in the ack packet. |
| `pConnectProperties` | `@const_MQTTConnectionProperties_t` | [in] Struct to store the deserialized connect/connack properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeAck ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTReasonCodeInfo_t * pReasonCode , MQTTPropBuilder_t * pPropBuffer , const MQTTConnectionProperties_t * pConnectProperties )
```

@[declare_mqtt_deserializeack]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_DeserializeAck`](../net.lm2#L28583):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeAck(input_pIncomingPacket input_pPacketId input_pReasonCode input_pPropBuffer input_pConnectProperties)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4747)

Source: [core_mqtt_serializer.h:1837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1837) · [core_mqtt_serializer.h:1838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1838) · [core_mqtt_serializer.h:1803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1803) · [core_mqtt_serializer.h:1797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1797) · [core_mqtt_serializer.h:1798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1798) · [core_mqtt_serializer.h:1801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1801) · [core_mqtt_serializer.h:1799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1799)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_DeserializeAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1838)


<a id="method-capi_c2e44f110d6ae810"></a>
## `MQTT_DeserializeConnAck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIncomingPacket` | `@const_MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t containing the buffer. |
| `pSessionPresent` | `@native_bool` | [out] Boolean flag from a CONNACK indicating present session. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] Struct to store the deserialized acknowledgment properties. Will contain any MQTT v5.0 properties included in the ack packet. |
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [in,out] Struct to store the deserialized connect/connack properties. This parameter cannot be NULL. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeConnAck ( const MQTTPacketInfo_t * pIncomingPacket , bool * pSessionPresent , MQTTPropBuilder_t * pPropBuffer , MQTTConnectionProperties_t * pConnectProperties )
```

@[declare_mqtt_deserializeconnack]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_DeserializeConnAck`](../net.lm2#L28507):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeConnAck(input_pIncomingPacket input_pSessionPresent input_pPropBuffer input_pConnectProperties)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4677)

Source: [core_mqtt_serializer.h:1857](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1857) · [core_mqtt_serializer.h:1858](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1858) · [core_mqtt_serializer.h:1852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1852) · [core_mqtt_serializer.h:1848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1848) · [core_mqtt_serializer.h:1850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1850) · [core_mqtt_serializer.h:1849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1849)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_DeserializeConnAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1858)


<a id="method-capi_bd30f87c1b39ba8a"></a>
## `MQTT_DeserializeDisconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPacket` | `@const_MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t containing the buffer. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size allowed by the client. |
| `pDisconnectInfo` | `@MQTTReasonCodeInfo_t` | [out] Struct containing disconnect reason code |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] MQTTPropBuilder_t to store the deserialized properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeDisconnect ( const MQTTPacketInfo_t * pPacket , uint32_t maxPacketSize , MQTTReasonCodeInfo_t * pDisconnectInfo , MQTTPropBuilder_t * pPropBuffer )
```

@[declare_mqtt_deserializedisconnect]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_DeserializeDisconnect`](../net.lm2#L28600):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeDisconnect(input_pPacket input_maxPacketSize input_pDisconnectInfo input_pPropBuffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5952)

Source: [core_mqtt_serializer.h:3208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3208) · [core_mqtt_serializer.h:3209](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3209) · [core_mqtt_serializer.h:3175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3175) · [core_mqtt_serializer.h:3176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3176) · [core_mqtt_serializer.h:3174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3174) · [core_mqtt_serializer.h:3177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3177)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_DeserializeDisconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3209)


<a id="method-capi_69ffa011f7f90bc5"></a>
## `MQTT_DeserializePublish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIncomingPacket` | `@const_MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t containing the buffer. |
| `pPacketId` | `@uint16_t` | [out] The packet ID obtained from the buffer. |
| `pPublishInfo` | `@MQTTPublishInfo_t` | [out] Struct containing information about the publish. |
| `propBuffer` | `@MQTTPropBuilder_t` | [in] Buffer to hold the properties. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size. |
| `topicAliasMax` | `uint16_t` | [in] Maximum topic alias specified in the CONNECT packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializePublish ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTPublishInfo_t * pPublishInfo , MQTTPropBuilder_t * propBuffer , uint32_t maxPacketSize , uint16_t topicAliasMax )
```

@[declare_mqtt_deserializepublish]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_DeserializePublish`](../net.lm2#L28561):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializePublish(input_pIncomingPacket input_pPacketId input_pPublishInfo input_propBuffer input_maxPacketSize input_topicAliasMax)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4625)

Source: [core_mqtt_serializer.h:1785](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1785) · [core_mqtt_serializer.h:1786](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1786) · [core_mqtt_serializer.h:1725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1725) · [core_mqtt_serializer.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1721) · [core_mqtt_serializer.h:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1722) · [core_mqtt_serializer.h:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1723) · [core_mqtt_serializer.h:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1724) · [core_mqtt_serializer.h:1726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1726)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_DeserializePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1786)


<a id="method-capi_8afa7f80f26697ca"></a>
## `MQTT_Disconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized and connected MQTT context. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |
| `pReasonCode` | `@const_MQTTSuccessFailReasonCode_t` | [in] Optional reason code to be sent in the DISCONNECT packet. If NULL, then no reason code is sent. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Disconnect ( MQTTContext_t * pContext , const MQTTPropBuilder_t * pPropertyBuilder , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

@[declare_mqtt_disconnect]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Disconnect`](../net.lm2#L27945):**

```lm2
net\mqtt\coremqtt\MQTT_Disconnect(input_pContext input_pPropertyBuilder input_pReasonCode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5060)

Source: [core_mqtt.h:1222](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1222) · [core_mqtt.h:1223](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1223) · [core_mqtt.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1179) · [core_mqtt.h:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1180) · [core_mqtt.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1181)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Disconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1223)


<a id="method-capi_9a52b004f97be573"></a>
## `MQTT_GetAckPacketSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pRemainingLength` | `@uint32_t` | [out] The remaining length of the packet to be serialized. |
| `pPacketSize` | `@uint32_t` | [out] The size of the packet to be serialized. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size allowed by the server. |
| `ackPropertyLength` | `size_t` | [in] The length of the properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetAckPacketSize ( uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , size_t ackPropertyLength )
```

@[declare_mqtt_getackpacketsize]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetAckPacketSize`](../net.lm2#L29308):**

```lm2
net\mqtt\coremqtt\MQTT_GetAckPacketSize(input_pRemainingLength input_pPacketSize input_maxPacketSize input_ackPropertyLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5808)

Source: [core_mqtt_serializer.h:3147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3147) · [core_mqtt_serializer.h:3148](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3148) · [core_mqtt_serializer.h:3118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3118) · [core_mqtt_serializer.h:3117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3117) · [core_mqtt_serializer.h:3116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3116) · [core_mqtt_serializer.h:3115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3115)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetAckPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3148)


<a id="method-capi_268ae07e5f160dd7"></a>
## `MQTT_GetBytesInMQTTVec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pVec` | `@const_MQTTVec_t` | [in] The #MQTTVec pointer given as input to the user defined #MQTTStorePacketForRetransmit callback function. Must not be NULL. |
| `pOutput` | `@size_t` | [out] The number of bytes in the vector. This value is invalid if the status is not #MQTTSuccess. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetBytesInMQTTVec ( const MQTTVec_t * pVec , size_t * pOutput )
```

@[declare_mqtt_getbytesinmqttvec]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetBytesInMQTTVec`](../net.lm2#L29291):**

```lm2
net\mqtt\coremqtt\MQTT_GetBytesInMQTTVec(input_pVec input_pOutput)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5551)

Source: [core_mqtt.h:1650](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1650) · [core_mqtt.h:1651](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1651) · [core_mqtt.h:1643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1643) · [core_mqtt.h:1641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1641)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetBytesInMQTTVec](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1651)


<a id="method-capi_1c723857b704eeea"></a>
## `MQTT_GetConnectPacketSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pConnectInfo` | `@const_MQTTConnectInfo_t` | [in] MQTT CONNECT packet parameters. |
| `pWillInfo` | `@const_MQTTPublishInfo_t` | [in] Last Will and Testament. Pass NULL if not used. |
| `pConnectProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT CONNECT properties builder. Pass NULL if not used. |
| `pWillProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT Will properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT CONNECT packet. |
| `pPacketSize` | `@uint32_t` | [out] The total size of the MQTT CONNECT packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetConnectPacketSize ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize )
```

@[declare_mqtt_getconnectpacketsize]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetConnectPacketSize`](../net.lm2#L28342):**

```lm2
net\mqtt\coremqtt\MQTT_GetConnectPacketSize(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_pRemainingLength input_pPacketSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3124)

Source: [core_mqtt_serializer.h:860](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L860) · [core_mqtt_serializer.h:861](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L861) · [core_mqtt_serializer.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L812) · [core_mqtt_serializer.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L814) · [core_mqtt_serializer.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L817) · [core_mqtt_serializer.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L816) · [core_mqtt_serializer.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L813) · [core_mqtt_serializer.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L815)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetConnectPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L861)


<a id="method-capi_1c3e6a9551739f29"></a>
## `MQTT_GetDisconnectPacketSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDisconnectProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT DISCONNECT properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT DISCONNECT packet. |
| `pPacketSize` | `@uint32_t` | [out] The size of the MQTT DISCONNECT packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size allowed by the server. |
| `pReasonCode` | `@const_MQTTSuccessFailReasonCode_t` | [in] The reason code for the disconnect. Pass NULL if not used - only valid if the properties are NULL too. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetDisconnectPacketSize ( const MQTTPropBuilder_t * pDisconnectProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

@[declare_mqtt_getdisconnectpacketsize]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetDisconnectPacketSize`](../net.lm2#L29092):**

```lm2
net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(input_pDisconnectProperties input_pRemainingLength input_pPacketSize input_maxPacketSize input_pReasonCode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4365)

Source: [core_mqtt_serializer.h:1579](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1579) · [core_mqtt_serializer.h:1580](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1580) · [core_mqtt_serializer.h:1549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1549) · [core_mqtt_serializer.h:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1545) · [core_mqtt_serializer.h:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1548) · [core_mqtt_serializer.h:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1550) · [core_mqtt_serializer.h:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1547)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetDisconnectPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1580)


<a id="method-capi_507192d317d912c5"></a>
## `MQTT_GetIncomingPacketTypeAndLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `readFunc` | `TransportRecv_t` | [in] Transport layer read function pointer. |
| `pNetworkContext` | `@NetworkContext_t` | [in] The network context pointer provided by the application. |
| `pIncomingPacket` | `@MQTTPacketInfo_t` | [out] Pointer to MQTTPacketInfo_t structure. This is where type, remaining length and packet identifier are stored. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetIncomingPacketTypeAndLength ( TransportRecv_t readFunc , NetworkContext_t * pNetworkContext , MQTTPacketInfo_t * pIncomingPacket )
```

@[declare_mqtt_getincomingpackettypeandlength]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetIncomingPacketTypeAndLength`](../net.lm2#L27803):**

```lm2
net\mqtt\coremqtt\MQTT_GetIncomingPacketTypeAndLength(input_readFunc input_pNetworkContext input_pIncomingPacket)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4859)

Source: [core_mqtt_serializer.h:1924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1924) · [core_mqtt_serializer.h:1925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1925) · [core_mqtt_serializer.h:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1873) · [core_mqtt_serializer.h:1872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1872) · [core_mqtt_serializer.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1871)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetIncomingPacketTypeAndLength](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1925)


<a id="method-capi_b1fbea9814f0582d"></a>
## `MQTT_GetNextPropertyType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Property builder containing the properties. |
| `currentIndex` | `const_size_t_ptr` | [in] Current index in the property builder buffer. |
| `property` | `@uint8_t` | [out] Pointer to store the property type identifier. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetNextPropertyType ( const MQTTPropBuilder_t * pPropertyBuilder , const size_t * currentIndex , uint8_t * property )
```

Get the property type at the current index in the property builder.

This function retrieves the property identifier byte at the specified index
and validates that it is a recognized MQTT v5 property type. The index is
not advanced by this function - use the appropriate MQTTPropGet_* function
to retrieve the property value and advance the index.

**Result:** #MQTTSuccess if property type is retrieved and valid;
#MQTTBadParameter if invalid parameters are passed, index is out of bounds,
or the property type is not recognized.

warning: When iterating through properties in a loop, every property returned
by this function MUST be consumed by either calling the corresponding
MQTTPropGet_* function or #MQTT_SkipNextProperty. Failing to do so will leave
the index unchanged, causing an infinite loop.

**Call shape [`MQTT_GetNextPropertyType`](../net.lm2#L28617):**

```lm2
net\mqtt\coremqtt\MQTT_GetNextPropertyType(input_pPropertyBuilder input_currentIndex input_property)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-386)

Source: [core_mqtt_serializer.h:2520](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2520) · [core_mqtt_serializer.h:2541](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2541)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetNextPropertyType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2541)


<a id="method-capi_587391547ed397fb"></a>
## `MQTT_GetPacketId`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |

**LMX result type:** `uint16_t`.

```c
uint16_t MQTT_GetPacketId ( MQTTContext_t * pContext )
```

@[declare_mqtt_getpacketid]

**Native result:** `uint16_t`.

**Call shape [`MQTT_GetPacketId`](../net.lm2#L29409):**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketId(input_pContext)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5193)

Source: [core_mqtt.h:1379](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1379) · [core_mqtt.h:1380](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1380) · [core_mqtt.h:1375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1375)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetPacketId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1380)


<a id="method-capi_7f8485c0a53372a9"></a>
## `MQTT_GetPacketTypeString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packetType` | `uint8_t` | [in] The MQTT packet type byte to convert. |

**LMX result type:** `const_char_ptr`.

```c
const char * MQTT_GetPacketTypeString ( uint8_t packetType )
```

Get a human-readable string representation of an MQTT packet type.

This function converts an MQTT packet type byte into a corresponding
string representation for debugging and logging purposes.

**Result:** A pointer to a constant string containing the packet type name.
Returns "UNKNOWN" if the packet type is not recognized.

note: The returned string is statically allocated and should not be freed.
note: For PUBLISH packets, the function masks the lower 4 bits (flags) and
returns "PUBLISH" regardless of the QoS, DUP, or RETAIN flag values.

Example

**Upstream example:**

```c
uint8_t packetType = MQTT_PACKET_TYPE_PUBLISH;
const char * packetName = MQTT_GetPacketTypeString( packetType );
printf( "Received packet: %s\n", packetName ); // Prints "Received packet: PUBLISH"
```

Example included in the pinned source documentation; not executed here.

**Call shape [`MQTT_GetPacketTypeString`](../net.lm2#L29481):**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketTypeString(input_packetType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5610)

Source: [core_mqtt.h:1669](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1669) · [core_mqtt.h:1691](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1691)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetPacketTypeString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1691)


<a id="method-capi_f145150c079a04d4"></a>
## `MQTT_GetPingreqPacketSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPacketSize` | `@uint32_t` | [out] The size of the MQTT PINGREQ packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetPingreqPacketSize ( uint32_t * pPacketSize )
```

@[declare_mqtt_getpingreqpacketsize]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetPingreqPacketSize`](../net.lm2#L29468):**

```lm2
net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(input_pPacketSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4562)

Source: [core_mqtt_serializer.h:1672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1672) · [core_mqtt_serializer.h:1673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1673) · [core_mqtt_serializer.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1651)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetPingreqPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1673)


<a id="method-capi_61316868c9086e7e"></a>
## `MQTT_GetPublishPacketSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `pPublishProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT PUBLISH properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT PUBLISH packet. |
| `pPacketSize` | `@uint32_t` | [out] The total size of the MQTT PUBLISH packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size allowed by the server. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetPublishPacketSize ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

@[declare_mqtt_getpublishpacketsize]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetPublishPacketSize`](../net.lm2#L29111):**

```lm2
net\mqtt\coremqtt\MQTT_GetPublishPacketSize(input_pPublishInfo input_pPublishProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3921)

Source: [core_mqtt_serializer.h:1299](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1299) · [core_mqtt_serializer.h:1300](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1300) · [core_mqtt_serializer.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1254) · [core_mqtt_serializer.h:1253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1253) · [core_mqtt_serializer.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1250) · [core_mqtt_serializer.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1251) · [core_mqtt_serializer.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1252)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetPublishPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1300)


<a id="method-capi_3871823bbc064420"></a>
## `MQTT_GetSubAckStatusCodes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubackPacket` | `@const_MQTTPacketInfo_t` | [in] The SUBACK packet whose payload is to be parsed. |
| `pPayloadStart` | `@@uint8_t` | [out] This is populated with the starting address of the payload (or return codes for topic filters) in the SUBACK packet. |
| `pPayloadSize` | `@size_t` | [out] This is populated with the size of the payload in the SUBACK packet. It represents the number of topic filters whose SUBACK status is present in the packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetSubAckStatusCodes ( const MQTTPacketInfo_t * pSubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

@[declare_mqtt_getsubackstatuscodes]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetSubAckStatusCodes`](../net.lm2#L28524):**

```lm2
net\mqtt\coremqtt\MQTT_GetSubAckStatusCodes(input_pSubackPacket input_pPayloadStart input_pPayloadSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5301)

Source: [core_mqtt.h:1544](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1544) · [core_mqtt.h:1545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1545) · [core_mqtt.h:1467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1467) · [core_mqtt.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1465) · [core_mqtt.h:1464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1464)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetSubAckStatusCodes](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1545)


<a id="method-capi_9a79bd3e8d2cd692"></a>
## `MQTT_GetSubscribePacketSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] List of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `pSubscribeProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT SUBSCRIBE properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT SUBSCRIBE packet. |
| `pPacketSize` | `@uint32_t` | [out] The total size of the MQTT SUBSCRIBE packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetSubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

@[declare_mqtt_getsubscribepacketsize]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetSubscribePacketSize`](../net.lm2#L29255):**

```lm2
net\mqtt\coremqtt\MQTT_GetSubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3537)

Source: [core_mqtt_serializer.h:1006](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1006) · [core_mqtt_serializer.h:1007](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1007) · [core_mqtt_serializer.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L958) · [core_mqtt_serializer.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L957) · [core_mqtt_serializer.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L956) · [core_mqtt_serializer.h:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L955) · [core_mqtt_serializer.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L953) · [core_mqtt_serializer.h:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L954)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetSubscribePacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1007)


<a id="method-capi_f53d371c4c9ebf5d"></a>
## `MQTT_GetUnsubAckStatusCodes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUnsubackPacket` | `@const_MQTTPacketInfo_t` | [in] The UNSUBACK packet whose payload is to be parsed. |
| `pPayloadStart` | `@@uint8_t` | [out] This is populated with the starting address of the payload (reason codes for topic filters) in the UNSUBACK packet. |
| `pPayloadSize` | `@size_t` | [out] This is populated with the size of the payload in the UNSUBACK packet. It represents the number of topic filters whose UNSUBACK status is present in the packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetUnsubAckStatusCodes ( const MQTTPacketInfo_t * pUnsubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

@[declare_mqtt_getunsubackstatuscodes]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetUnsubAckStatusCodes`](../net.lm2#L28540):**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubAckStatusCodes(input_pUnsubackPacket input_pPayloadStart input_pPayloadSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5392)

Source: [core_mqtt.h:1620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1620) · [core_mqtt.h:1621](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1621) · [core_mqtt.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1575) · [core_mqtt.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1573) · [core_mqtt.h:1572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1572)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetUnsubAckStatusCodes](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1621)


<a id="method-capi_a7215df37926e9d2"></a>
## `MQTT_GetUnsubscribePacketSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] List of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `pUnsubscribeProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT UNSUBSCRIBE properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT UNSUBSCRIBE packet. |
| `pPacketSize` | `@uint32_t` | [out] The total size of the MQTT UNSUBSCRIBE packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetUnsubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

@[declare_mqtt_getunsubscribepacketsize]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetUnsubscribePacketSize`](../net.lm2#L29276):**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3728)

Source: [core_mqtt_serializer.h:1146](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1146) · [core_mqtt_serializer.h:1147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1147) · [core_mqtt_serializer.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1107) · [core_mqtt_serializer.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1106) · [core_mqtt_serializer.h:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1105) · [core_mqtt_serializer.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1102) · [core_mqtt_serializer.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1104) · [core_mqtt_serializer.h:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1103)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetUnsubscribePacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1147)


<a id="method-capi_9490d2c3e51fdb36"></a>
## `MQTT_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] The context to initialize. |
| `pTransportInterface` | `@const_TransportInterface_t` | [in] The transport interface to use with the context. |
| `getTimeFunction` | `MQTTGetCurrentTimeFunc_t` | [in] The time utility function which can return the amount of time (in milliseconds) elapsed since a given epoch. This function will be used to ensure that timeouts in the API calls are met and keep-alive messages are sent on time. |
| `userCallback` | `MQTTEventCallback_t` | [in] The user callback to use with the context to notify about incoming packet events. |
| `pNetworkBuffer` | `@const_MQTTFixedBuffer_t` | [in] Network buffer provided for the context. This buffer will be used to receive incoming messages from the broker. This buffer must remain valid and in scope for the entire lifetime of the `pContext` and must not be used by another context and/or application. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Init ( MQTTContext_t * pContext , const TransportInterface_t * pTransportInterface , MQTTGetCurrentTimeFunc_t getTimeFunction , MQTTEventCallback_t userCallback , const MQTTFixedBuffer_t * pNetworkBuffer )
```

@[declare_mqtt_init]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Init`](../net.lm2#L28015):**

```lm2
net\mqtt\coremqtt\MQTT_Init(input_pContext input_pTransportInterface input_getTimeFunction input_userCallback input_pNetworkBuffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4179)

Source: [core_mqtt.h:532](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L532) · [core_mqtt.h:533](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L533) · [core_mqtt.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L470) · [core_mqtt.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L468) · [core_mqtt.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L475) · [core_mqtt.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L469) · [core_mqtt.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L473)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Init](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L533)


<a id="method-capi_113d7732d9142bd0"></a>
## `MQTT_InitConnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [in] The connect properties to initialize. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_InitConnect ( MQTTConnectionProperties_t * pConnectProperties )
```

@[declare_mqtt_initconnect]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_InitConnect`](../net.lm2#L29376):**

```lm2
net\mqtt\coremqtt\MQTT_InitConnect(input_pConnectProperties)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5011)

Source: [core_mqtt_serializer.h:1981](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1981) · [core_mqtt_serializer.h:1982](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1982) · [core_mqtt_serializer.h:1975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1975)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_InitConnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1982)


<a id="method-capi_415dc71e34f909ca"></a>
## `MQTT_InitRetransmits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] The context to initialize. |
| `storeFunction` | `MQTTStorePacketForRetransmit` | [in] User defined API used to store outgoing publishes. |
| `retrieveFunction` | `MQTTRetrievePacketForRetransmit` | [in] User defined API used to retreive a copied publish for resend operation. |
| `clearFunction` | `MQTTClearPacketForRetransmit` | [in] User defined API used to clear a particular copied publish packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_InitRetransmits ( MQTTContext_t * pContext , MQTTStorePacketForRetransmit storeFunction , MQTTRetrievePacketForRetransmit retrieveFunction , MQTTClearPacketForRetransmit clearFunction )
```

@[declare_mqtt_initretransmits]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_InitRetransmits`](../net.lm2#L27875):**

```lm2
net\mqtt\coremqtt\MQTT_InitRetransmits(input_pContext input_storeFunction input_retrieveFunction input_clearFunction)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4313)

Source: [core_mqtt.h:718](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L718) · [core_mqtt.h:719](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L719) · [core_mqtt.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L637) · [core_mqtt.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L634) · [core_mqtt.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L636) · [core_mqtt.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L635)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_InitRetransmits](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L719)


<a id="method-capi_0121c0739081b371"></a>
## `MQTT_InitStatefulQoS`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] The context to initialize. |
| `pOutgoingPublishRecords` | `@MQTTPubAckInfo_t` | [in] Pointer to memory which will be used to store state of outgoing publishes. |
| `outgoingPublishCount` | `size_t` | [in] Maximum number of records which can be kept in the memory pointed to by `pOutgoingPublishRecords.` |
| `pIncomingPublishRecords` | `@MQTTPubAckInfo_t` | [in] Pointer to memory which will be used to store state of incoming publishes. |
| `incomingPublishCount` | `size_t` | [in] Maximum number of records which can be kept in the memory pointed to by `pIncomingPublishRecords.` |
| `pAckPropsBuf` | `@uint8_t` | [in] Pointer to memory which will be used to store properties of outgoing publish-ACKS. |
| `ackPropsBufLength` | `size_t` | [in] Length of the buffer pointed to by `pAckPropsBuf.` |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_InitStatefulQoS ( MQTTContext_t * pContext , MQTTPubAckInfo_t * pOutgoingPublishRecords , size_t outgoingPublishCount , MQTTPubAckInfo_t * pIncomingPublishRecords , size_t incomingPublishCount , uint8_t * pAckPropsBuf , size_t ackPropsBufLength )
```

@[declare_mqtt_initstatefulqos]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_InitStatefulQoS`](../net.lm2#L27903):**

```lm2
net\mqtt\coremqtt\MQTT_InitStatefulQoS(input_pContext input_pOutgoingPublishRecords input_outgoingPublishCount input_pIncomingPublishRecords input_incomingPublishCount input_pAckPropsBuf input_ackPropsBufLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4242)

Source: [core_mqtt.h:619](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L619) · [core_mqtt.h:620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L620) · [core_mqtt.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L555) · [core_mqtt.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L552) · [core_mqtt.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L548) · [core_mqtt.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L554) · [core_mqtt.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L545) · [core_mqtt.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L550) · [core_mqtt.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L546)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_InitStatefulQoS](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L620)


<a id="method-capi_629031c47f1f59fa"></a>
## `MQTT_MatchTopic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pTopicName` | `const_char_ptr` | [in] The topic name to check. |
| `topicNameLength` | `const_size_t` | [in] Length of the topic name. |
| `pTopicFilter` | `const_char_ptr` | [in] The topic filter to check. |
| `topicFilterLength` | `const_size_t` | [in] Length of topic filter. |
| `pIsMatch` | `@native_bool` | [out] If the match is performed without any error, that is if the return value is MQTTSuccess, then and only then the value in this parameter is valid and updated. In such a case, if the topic filter and the topic name match, then this value is set to true; otherwise if there is no match then it is set to false. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_MatchTopic ( const char * pTopicName , const size_t topicNameLength , const char * pTopicFilter , const size_t topicFilterLength , bool * pIsMatch )
```

A utility function that determines whether the passed topic filter and topic name match according to the MQTT 5.0 protocol specification.

**Result:** Returns one of the following:
- #MQTTBadParameter, if any of the input parameters is invalid.
- #MQTTSuccess, if the matching operation was performed.

Example

note: The API assumes that the passed topic name is valid to meet the
requirements of the MQTT 5.0 specification. Invalid topic names (for example,
containing wildcard characters) should not be passed to the function.
Also, the API checks validity of topic filter for wildcard characters ONLY if
the passed topic name and topic filter do not have an exact string match.

note: As MQTT 5.0 section 4.7.1 specifies, a topic level can be empty, and
the '#' wildcard also matches the parent level. For example, "sport/" matches
"sport/+" and "+/+", and "sport" matches "sport/#".

**Upstream example:**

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

Example included in the pinned source documentation; not executed here.

**Call shape [`MQTT_MatchTopic`](../net.lm2#L27828):**

```lm2
net\mqtt\coremqtt\MQTT_MatchTopic(input_pTopicName input_topicNameLength input_pTopicFilter input_topicFilterLength input_pIsMatch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5222)

Source: [core_mqtt.h:1383](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1383) · [core_mqtt.h:1431](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1431)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_MatchTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1431)


<a id="method-capi_a331a14a130a92ab"></a>
## `MQTT_Ping`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized and connected MQTT context. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Ping ( MQTTContext_t * pContext )
```

@[declare_mqtt_ping]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Ping`](../net.lm2#L29387):**

```lm2
net\mqtt\coremqtt\MQTT_Ping(input_pContext)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4904)

Source: [core_mqtt.h:1094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1094) · [core_mqtt.h:1095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1095) · [core_mqtt.h:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1084)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Ping](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1095)


<a id="method-capi_c7d4d4533a225913"></a>
## `MQTT_ProcessIncomingPacketTypeAndLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pBuffer` | `const_uint8_t_ptr` | [in] The buffer holding the raw data to be processed |
| `pIndex` | `const_size_t_ptr` | [in] Pointer to the index within the buffer to marking the end of raw data available. |
| `pIncomingPacket` | `@MQTTPacketInfo_t` | [out] Structure used to hold the fields of the incoming packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ProcessIncomingPacketTypeAndLength ( const uint8_t * pBuffer , const size_t * pIndex , MQTTPacketInfo_t * pIncomingPacket )
```

@[declare_mqtt_processincomingpackettypeandlength]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ProcessIncomingPacketTypeAndLength`](../net.lm2#L27843):**

```lm2
net\mqtt\coremqtt\MQTT_ProcessIncomingPacketTypeAndLength(input_pBuffer input_pIndex input_pIncomingPacket)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4953)

Source: [core_mqtt_serializer.h:1948](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1948) · [core_mqtt_serializer.h:1949](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1949) · [core_mqtt_serializer.h:1937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1937) · [core_mqtt_serializer.h:1940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1940) · [core_mqtt_serializer.h:1938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1938)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ProcessIncomingPacketTypeAndLength](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1949)


<a id="method-capi_1a5922107cc84476"></a>
## `MQTT_ProcessLoop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized and connected MQTT context. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ProcessLoop ( MQTTContext_t * pContext )
```

@[declare_mqtt_processloop]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ProcessLoop`](../net.lm2#L29393):**

```lm2
net\mqtt\coremqtt\MQTT_ProcessLoop(input_pContext)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5140)

Source: [core_mqtt.h:1293](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1293) · [core_mqtt.h:1294](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1294) · [core_mqtt.h:1236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ProcessLoop](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1294)


<a id="method-capi_e77f66c41ce981fa"></a>
## `MQTT_Publish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Publish ( MQTTContext_t * pContext , const MQTTPublishInfo_t * pPublishInfo , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_publish]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Publish`](../net.lm2#L27962):**

```lm2
net\mqtt\coremqtt\MQTT_Publish(input_pContext input_pPublishInfo input_packetId input_pPropertyBuilder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4731)

Source: [core_mqtt.h:1052](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1052) · [core_mqtt.h:1053](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1053) · [core_mqtt.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L985) · [core_mqtt.h:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L988) · [core_mqtt.h:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L986) · [core_mqtt.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L987)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Publish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1053)


<a id="method-capi_c7ab69fbaf6e928b"></a>
## `MQTT_PublishToResend`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Initialized MQTT context. |
| `pCursor` | `@MQTTStateCursor_t` | [in,out] Index at which to start searching. |

**LMX result type:** `uint16_t`.

```c
uint16_t MQTT_PublishToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor )
```

@[declare_mqtt_publishtoresend]

**Native result:** `uint16_t`.

**Call shape [`MQTT_PublishToResend`](../net.lm2#L28376):**

```lm2
net\mqtt\coremqtt\MQTT_PublishToResend(input_pMqttContext input_pCursor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_state.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1120)

Source: [core_mqtt_state.h:283](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L283) · [core_mqtt_state.h:284](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L284) · [core_mqtt_state.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L226) · [core_mqtt_state.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_PublishToResend](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L284)


<a id="method-capi_33f9218425ddcd0c"></a>
## `MQTT_PubrelToResend`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Initialized MQTT context. |
| `pCursor` | `@MQTTStateCursor_t` | [in,out] Index at which to start searching. |
| `pState` | `@MQTTPublishState_t` | [out] State indicating that PUBREL packet need to be sent. |

**LMX result type:** `uint16_t`.

```c
uint16_t MQTT_PubrelToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor , MQTTPublishState_t * pState )
```

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

**Native result:** `uint16_t`.

**Call shape [`MQTT_PubrelToResend`](../net.lm2#L28391):**

```lm2
net\mqtt\coremqtt\MQTT_PubrelToResend(input_pMqttContext input_pCursor input_pState)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_state.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1084)

Source: [core_mqtt_state.h:208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L208) · [core_mqtt_state.h:212](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L212) · [core_mqtt_state.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L204) · [core_mqtt_state.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L203) · [core_mqtt_state.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L205)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_PubrelToResend](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L212)


<a id="method-capi_0d2932f6e9ac996c"></a>
## `MQTT_ReceiveLoop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized and connected MQTT context. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ReceiveLoop ( MQTTContext_t * pContext )
```

@[declare_mqtt_receiveloop]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ReceiveLoop`](../net.lm2#L29399):**

```lm2
net\mqtt\coremqtt\MQTT_ReceiveLoop(input_pContext)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5167)

Source: [core_mqtt.h:1368](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1368) · [core_mqtt.h:1369](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1369) · [core_mqtt.h:1305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1305)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ReceiveLoop](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1369)


<a id="method-capi_e79566c946346920"></a>
## `MQTT_RemoveStateRecord`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] ID of the PUBLISH packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_RemoveStateRecord ( const MQTTContext_t * pMqttContext , uint16_t packetId )
```

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_RemoveStateRecord`](../net.lm2#L28416):**

```lm2
net\mqtt\coremqtt\MQTT_RemoveStateRecord(input_pMqttContext input_packetId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_state.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-954)

Source: [core_mqtt_state.h:139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L139) · [core_mqtt_state.h:143](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L143) · [core_mqtt_state.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L133) · [core_mqtt_state.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L134)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_RemoveStateRecord](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L143)


<a id="method-capi_25cd881128422a01"></a>
## `MQTT_ReserveState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] The ID of the publish packet. |
| `qos` | `MQTTQoS_t` | [in] 1 or 2. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ReserveState ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTQoS_t qos )
```

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ReserveState`](../net.lm2#L28450):**

```lm2
net\mqtt\coremqtt\MQTT_ReserveState(input_pMqttContext input_packetId input_qos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_state.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-822)

Source: [core_mqtt_state.h:77](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L77) · [core_mqtt_state.h:81](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L81) · [core_mqtt_state.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L70) · [core_mqtt_state.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L71) · [core_mqtt_state.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L72)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ReserveState](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L81)


<a id="method-capi_444d9d9c84ecc699"></a>
## `MQTT_SerializeAck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |
| `packetType` | `uint8_t` | [in] Byte of the corresponding packet fixed header per the MQTT spec. |
| `packetId` | `uint16_t` | [in] Packet ID of the publish. |
| `pAckProperties` | `@const_MQTTPropBuilder_t` | [in] Optional properties to be added to the ACK packet. |
| `pReasonCode` | `@const_MQTTSuccessFailReasonCode_t` | [in] Optional reason code to be added to the ACK packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeAck ( const MQTTFixedBuffer_t * pFixedBuffer , uint8_t packetType , uint16_t packetId , const MQTTPropBuilder_t * pAckProperties , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

@[declare_mqtt_serializeack]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeAck`](../net.lm2#L28488):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeAck(input_pFixedBuffer input_packetType input_packetId input_pAckProperties input_pReasonCode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4295)

Source: [core_mqtt_serializer.h:1534](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1534) · [core_mqtt_serializer.h:1535](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1535) · [core_mqtt_serializer.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1496) · [core_mqtt_serializer.h:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1492) · [core_mqtt_serializer.h:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1497) · [core_mqtt_serializer.h:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1495) · [core_mqtt_serializer.h:1493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1493)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1535)


<a id="method-capi_a2636d6222da806e"></a>
## `MQTT_SerializeConnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pConnectInfo` | `@const_MQTTConnectInfo_t` | [in] MQTT CONNECT packet parameters. |
| `pWillInfo` | `@const_MQTTPublishInfo_t` | [in] Last Will and Testament. Pass NULL if not used. |
| `pConnectProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT CONNECT properties builder. Pass NULL if not used. |
| `pWillProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT Will properties builder. Pass NULL if not used. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetConnectPacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeConnect ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializeconnect]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeConnect`](../net.lm2#L28363):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeConnect(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_remainingLength input_pFixedBuffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3455)

Source: [core_mqtt_serializer.h:931](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L931) · [core_mqtt_serializer.h:932](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L932) · [core_mqtt_serializer.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L879) · [core_mqtt_serializer.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L881) · [core_mqtt_serializer.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L884) · [core_mqtt_serializer.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L880) · [core_mqtt_serializer.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L882) · [core_mqtt_serializer.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L883)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeConnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L932)


<a id="method-capi_9ee650ab19994f55"></a>
## `MQTT_SerializeDisconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDisconnectProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT v5.0 properties for the DISCONNECT packet. Can be NULL if no properties are needed. |
| `pReasonCode` | `@const_MQTTSuccessFailReasonCode_t` | [in] The reason code for the disconnect. For MQTT v5.0, this indicates why the connection is being terminated. If this is NULL, then the pDisconnectProperties must be NULL as well. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetDisconnectPacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeDisconnect ( const MQTTPropBuilder_t * pDisconnectProperties , const MQTTSuccessFailReasonCode_t * pReasonCode , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializedisconnect]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeDisconnect`](../net.lm2#L28654):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeDisconnect(input_pDisconnectProperties input_pReasonCode input_remainingLength input_pFixedBuffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4476)

Source: [core_mqtt_serializer.h:1641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1641) · [core_mqtt_serializer.h:1642](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1642) · [core_mqtt_serializer.h:1594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1594) · [core_mqtt_serializer.h:1600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1600) · [core_mqtt_serializer.h:1596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1596) · [core_mqtt_serializer.h:1599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1599)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeDisconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1642)


<a id="method-capi_27b90dde8054491a"></a>
## `MQTT_SerializeMQTTVec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pAllocatedMem` | `@uint8_t` | [in] Memory in which to serialize the data in the #MQTTVec array. It must be of size provided by MQTT_GetBytesInMQTTVec( const MQTTVec_t * pVec, size_t * pOutput ). Must not be NULL. |
| `pVec` | `@const_MQTTVec_t` | [in] The #MQTTVec pointer given as input to the user defined #MQTTStorePacketForRetransmit callback function. Must not be NULL. |

```c
void MQTT_SerializeMQTTVec ( uint8_t * pAllocatedMem , const MQTTVec_t * pVec )
```

@[declare_mqtt_serializemqttvec]

**Native result:** `void`.

**Call shape [`MQTT_SerializeMQTTVec`](../net.lm2#L29335):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeMQTTVec(input_pAllocatedMem input_pVec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5587)

Source: [core_mqtt.h:1664](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1664) · [core_mqtt.h:1665](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1665) · [core_mqtt.h:1658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1658) · [core_mqtt.h:1661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1661)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeMQTTVec](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1665)


<a id="method-capi_0689370d10704bef"></a>
## `MQTT_SerializePingreq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePingreq ( const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializepingreq]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializePingreq`](../net.lm2#L29431):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePingreq(input_pFixedBuffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4582)

Source: [core_mqtt_serializer.h:1714](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1714) · [core_mqtt_serializer.h:1715](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1715) · [core_mqtt_serializer.h:1682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1682)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializePingreq](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1715)


<a id="method-capi_6aa76bec08a441b6"></a>
## `MQTT_SerializePublish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `pPublishProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT v5.0 properties for the PUBLISH packet. Can be NULL if no properties are needed. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetPublishPacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublish ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializepublish]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializePublish`](../net.lm2#L29153):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublish(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3981)

Source: [core_mqtt_serializer.h:1374](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1374) · [core_mqtt_serializer.h:1375](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1375) · [core_mqtt_serializer.h:1326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1326) · [core_mqtt_serializer.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1321) · [core_mqtt_serializer.h:1322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1322) · [core_mqtt_serializer.h:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1324) · [core_mqtt_serializer.h:1325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1325)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1375)


<a id="method-capi_ea8ea10bc5c8b4b6"></a>
## `MQTT_SerializePublishHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `pPublishProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT v5.0 properties for the PUBLISH packet. Can be NULL if no properties are needed. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetPublishPacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |
| `pHeaderSize` | `@size_t` | [out] Size of the serialized MQTT PUBLISH header. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublishHeader ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer , size_t * pHeaderSize )
```

@[declare_mqtt_serializepublishheader]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializePublishHeader`](../net.lm2#L29133):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeader(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer input_pHeaderSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4086)

Source: [core_mqtt_serializer.h:1479](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1479) · [core_mqtt_serializer.h:1480](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1480) · [core_mqtt_serializer.h:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1422) · [core_mqtt_serializer.h:1423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1423) · [core_mqtt_serializer.h:1417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1417) · [core_mqtt_serializer.h:1418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1418) · [core_mqtt_serializer.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1420) · [core_mqtt_serializer.h:1421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializePublishHeader](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1480)


<a id="method-capi_938530d19bceb4f7"></a>
## `MQTT_SerializePublishHeaderWithoutTopic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetPublishPacketSize. |
| `pBuffer` | `@uint8_t` | [out] Buffer for packet serialization. |
| `headerSize` | `@size_t` | [out] Size of the serialized MQTT PUBLISH header. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublishHeaderWithoutTopic ( const MQTTPublishInfo_t * pPublishInfo , uint32_t remainingLength , uint8_t * pBuffer , size_t * headerSize )
```

@[declare_mqtt_serializepublishheaderwithouttopic]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializePublishHeaderWithoutTopic`](../net.lm2#L29170):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeaderWithoutTopic(input_pPublishInfo input_remainingLength input_pBuffer input_headerSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-916)

Source: [core_mqtt_serializer.h:1395](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1395) · [core_mqtt_serializer.h:1396](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1396) · [core_mqtt_serializer.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1391) · [core_mqtt_serializer.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1390) · [core_mqtt_serializer.h:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1388) · [core_mqtt_serializer.h:1389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1389)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializePublishHeaderWithoutTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1396)


<a id="method-capi_265485ba9a9cc30f"></a>
## `MQTT_SerializeSubscribe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] List of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `pSubscribeProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT v5.0 properties for the SUBSCRIBE packet. Can be NULL if no properties are needed. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetSubscribePacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeSubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializesubscribe]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeSubscribe`](../net.lm2#L29211):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeSubscribe(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3604)

Source: [core_mqtt_serializer.h:1081](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1081) · [core_mqtt_serializer.h:1082](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1082) · [core_mqtt_serializer.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1030) · [core_mqtt_serializer.h:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1026) · [core_mqtt_serializer.h:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1024) · [core_mqtt_serializer.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1028) · [core_mqtt_serializer.h:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1029) · [core_mqtt_serializer.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1025)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeSubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1082)


<a id="method-capi_c4646e035c9f179a"></a>
## `MQTT_SerializeUnsubscribe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] List of MQTT subscription info to unsubscribe from. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `pUnsubscribeProperties` | `@const_MQTTPropBuilder_t` | [in] MQTT 5.0 properties for the UNSUBSCRIBE packet. Can be NULL if no properties are needed. |
| `packetId` | `uint16_t` | [in] Packet identifier used for the UNSUBSCRIBE packet. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetUnsubscribePacketSize. |
| `pFixedBuffer` | `@const_MQTTFixedBuffer_t` | [out] Buffer where the serialized UNSUBSCRIBE packet will be written. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeUnsubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

@[declare_mqtt_serializeunsubscribe]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeUnsubscribe`](../net.lm2#L29233):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeUnsubscribe(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3852)

Source: [core_mqtt_serializer.h:1231](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1231) · [core_mqtt_serializer.h:1232](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1232) · [core_mqtt_serializer.h:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1169) · [core_mqtt_serializer.h:1164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1164) · [core_mqtt_serializer.h:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1166) · [core_mqtt_serializer.h:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1167) · [core_mqtt_serializer.h:1168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1168) · [core_mqtt_serializer.h:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeUnsubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1232)


<a id="method-capi_4d65f54fae9159ac"></a>
## `MQTT_SkipNextProperty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder containing the properties. |
| `currentIndex` | `@size_t` | [in,out] Pointer to the current index in the property buffer. On success, updated to point to the next property. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SkipNextProperty ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex )
```

Skip the next property in the property builder without extracting its value.

This function advances the current index past the property at the current position
in the property buffer. It validates the property ID and ensures the property data
is within bounds, but does not extract or return the property value. This is useful
for iterating through properties when only specific properties need to be extracted.

**Result:** #MQTTSuccess if the property is successfully skipped;
#MQTTBadParameter if parameters are invalid, property ID is unknown, or
the property data extends beyond the buffer bounds;
#MQTTEndOfProperties if currentIndex is already at or past the end of properties.

Example

warning: When iterating through properties with #MQTT_GetNextPropertyType, you MUST
call this function for any property you do not handle with a MQTTPropGet_* function.
Without this, the index will not advance past the unhandled property, resulting in
an infinite loop.

**Upstream example:**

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

Example included in the pinned source documentation; not executed here.

**Call shape [`MQTT_SkipNextProperty`](../net.lm2#L28688):**

```lm2
net\mqtt\coremqtt\MQTT_SkipNextProperty(input_pPropertyBuilder input_currentIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_prop_deserializer.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-448)

Source: [core_mqtt_serializer.h:2545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2545) · [core_mqtt_serializer.h:2611](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2611)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SkipNextProperty](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2611)


<a id="method-capi_bda955c889a987e4"></a>
## `MQTT_State_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `MQTTPublishState_t` | [in] The state to convert to a string. |

**LMX result type:** `const_char_ptr`.

```c
const char * MQTT_State_strerror ( MQTTPublishState_t state )
```

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

**Native result:** `const char *`.

**Call shape [`MQTT_State_strerror`](../net.lm2#L27528):**

```lm2
net\mqtt\coremqtt\MQTT_State_strerror(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_state.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1150)

Source: [core_mqtt_state.h:297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L297) · [core_mqtt_state.h:301](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L301) · [core_mqtt_state.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L292)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_State_strerror](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L301)


<a id="method-capi_e18f22aa6bc5b44f"></a>
## `MQTT_Status_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `status` | `MQTTStatus_t` | [in] The status to convert to a string. |

**LMX result type:** `const_char_ptr`.

```c
const char * MQTT_Status_strerror ( MQTTStatus_t status )
```

@[declare_mqtt_status_strerror]

**Native result:** `const char *`.

**Call shape [`MQTT_Status_strerror`](../net.lm2#L27599):**

```lm2
net\mqtt\coremqtt\MQTT_Status_strerror(input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:5467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5467)

Source: [core_mqtt.h:1633](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1633) · [core_mqtt.h:1634](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1634) · [core_mqtt.h:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1629)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Status_strerror](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1634)


<a id="method-capi_03699fb2de384032"></a>
## `MQTT_Subscribe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] Array of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in @ pSubscriptionList array. |
| `packetId` | `uint16_t` | [in] Packet ID generated by #MQTT_GetPacketId. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Subscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_subscribe]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Subscribe`](../net.lm2#L27981):**

```lm2
net\mqtt\coremqtt\MQTT_Subscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4659)

Source: [core_mqtt.h:972](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L972) · [core_mqtt.h:974](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L974) · [core_mqtt.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L911) · [core_mqtt.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L916) · [core_mqtt.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L912) · [core_mqtt.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L915) · [core_mqtt.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L913)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Subscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L974)


<a id="method-capi_24bb9501aa341744"></a>
## `MQTT_Unsubscribe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |
| `pSubscriptionList` | `@const_MQTTSubscribeInfo_t` | [in] List of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Unsubscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_unsubscribe]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Unsubscribe`](../net.lm2#L27991):**

```lm2
net\mqtt\coremqtt\MQTT_Unsubscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt.c:4993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4993)

Source: [core_mqtt.h:1168](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1168) · [core_mqtt.h:1169](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1169) · [core_mqtt.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1102) · [core_mqtt.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1106) · [core_mqtt.h:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1103) · [core_mqtt.h:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1105) · [core_mqtt.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1104)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Unsubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1169)


<a id="method-capi_bcd4ef9be2a65be0"></a>
## `MQTT_UpdateDuplicatePublishFlag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pHeader` | `@uint8_t` | [in] The buffer holding the header content |
| `set` | `native_bool` | [in] If true then the flag will be set else cleared |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateDuplicatePublishFlag ( uint8_t * pHeader , bool set )
```

@[declare_mqtt_updateduplicatepublishflag]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_UpdateDuplicatePublishFlag`](../net.lm2#L29321):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateDuplicatePublishFlag(input_pHeader input_set)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:4924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4924)

Source: [core_mqtt_serializer.h:1963](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1963) · [core_mqtt_serializer.h:1964](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1964) · [core_mqtt_serializer.h:1957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1957) · [core_mqtt_serializer.h:1958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1958)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_UpdateDuplicatePublishFlag](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1964)


<a id="method-capi_636a1cb2ae4111e0"></a>
## `MQTT_UpdateStateAck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] ID of the ack packet. |
| `packetType` | `MQTTPubAckType_t` | [in] PUBACK, PUBREC, PUBREL, or PUBCOMP. |
| `opType` | `MQTTStateOperation_t` | [in] Send or Receive. |
| `pNewState` | `@MQTTPublishState_t` | [out] Updated state of the publish. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateStateAck ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTPublishState_t * pNewState )
```

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_UpdateStateAck`](../net.lm2#L28435):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStateAck(input_pMqttContext input_packetId input_packetType input_opType input_pNewState)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_state.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1002)

Source: [core_mqtt_state.h:183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L183) · [core_mqtt_state.h:187](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L187) · [core_mqtt_state.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L174) · [core_mqtt_state.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L171) · [core_mqtt_state.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L175) · [core_mqtt_state.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L172) · [core_mqtt_state.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L173)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_UpdateStateAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L187)


<a id="method-capi_1e182755fee5f5cd"></a>
## `MQTT_UpdateStatePublish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `@const_MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] ID of the PUBLISH packet. |
| `opType` | `MQTTStateOperation_t` | [in] Send or Receive. |
| `qos` | `MQTTQoS_t` | [in] 0, 1, or 2. |
| `pNewState` | `@MQTTPublishState_t` | [out] Updated state of the publish. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateStatePublish ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTStateOperation_t opType , MQTTQoS_t qos , MQTTPublishState_t * pNewState )
```

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_UpdateStatePublish`](../net.lm2#L28469):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStatePublish(input_pMqttContext input_packetId input_opType input_qos input_pNewState)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_state.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-880)

Source: [core_mqtt_state.h:118](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L118) · [core_mqtt_state.h:122](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L122) · [core_mqtt_state.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L110) · [core_mqtt_state.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L108) · [core_mqtt_state.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L112) · [core_mqtt_state.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L109) · [core_mqtt_state.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_UpdateStatePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L122)


<a id="method-capi_538191ebd0e4a50f"></a>
## `MQTT_ValidateConnectProperties`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing connect packet properties. |
| `isRequestProblemInfoSet` | `@native_bool` | [out] Whether the request problem info field is set in the properties. |
| `pPacketMaxSizeValue` | `@uint32_t` | [out] Optional pointer to get the Maximum Packet Size from the properties. If not required, NULL can be passed. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateConnectProperties ( const MQTTPropBuilder_t * pPropertyBuilder , bool * isRequestProblemInfoSet , uint32_t * pPacketMaxSizeValue )
```

@[declare_mqtt_validateconnectproperties]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateConnectProperties`](../net.lm2#L28671):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateConnectProperties(input_pPropertyBuilder input_isRequestProblemInfoSet input_pPacketMaxSizeValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5434)

Source: [core_mqtt_serializer.h:2027](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2027) · [core_mqtt_serializer.h:2028](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2028) · [core_mqtt_serializer.h:2020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2020) · [core_mqtt_serializer.h:2021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2021) · [core_mqtt_serializer.h:2018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2018)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateConnectProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2028)


<a id="method-capi_9c32cba12688eeba"></a>
## `MQTT_ValidateDisconnectProperties`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `connectSessionExpiry` | `uint32_t` | [in] The session expiry interval that was specified in the CONNECT packet. Used to validate that the DISCONNECT session expiry is not non-zero while connectSessionExpiry is zero. |
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing subscribe properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateDisconnectProperties ( uint32_t connectSessionExpiry , const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validatedisconnectproperties]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateDisconnectProperties`](../net.lm2#L29365):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateDisconnectProperties(input_connectSessionExpiry input_pPropertyBuilder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5877)

Source: [core_mqtt_serializer.h:3166](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3166) · [core_mqtt_serializer.h:3167](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3167) · [core_mqtt_serializer.h:3157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3157) · [core_mqtt_serializer.h:3161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateDisconnectProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3167)


<a id="method-capi_d0381a9f9e922e05"></a>
## `MQTT_ValidatePublishAckProperties`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing unsubscribe properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishAckProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validatepublishackproperties]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidatePublishAckProperties`](../net.lm2#L29443):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(input_pPropertyBuilder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5747)

Source: [core_mqtt_serializer.h:3094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3094) · [core_mqtt_serializer.h:3095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3095) · [core_mqtt_serializer.h:3089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3089)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidatePublishAckProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3095)


<a id="method-capi_b41a2e035354b90f"></a>
## `MQTT_ValidatePublishParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `@const_MQTTPublishInfo_t` | [in] MQTT publish packet parameters. |
| `retainAvailable` | `uint8_t` | [in] Whether server allows retain or not. |
| `maxQos` | `uint8_t` | [in] Maximum QoS supported by the server. |
| `topicAlias` | `uint16_t` | [in] Topic alias in the PUBLISH packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size allowed by the server. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishParams ( const MQTTPublishInfo_t * pPublishInfo , uint8_t retainAvailable , uint8_t maxQos , uint16_t topicAlias , uint32_t maxPacketSize )
```

@[declare_mqtt_validatepublishparams]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidatePublishParams`](../net.lm2#L29189):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishParams(input_pPublishInfo input_retainAvailable input_maxQos input_topicAlias input_maxPacketSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5687)

Source: [core_mqtt_serializer.h:3078](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3078) · [core_mqtt_serializer.h:3079](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3079) · [core_mqtt_serializer.h:3050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3050) · [core_mqtt_serializer.h:3048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3048) · [core_mqtt_serializer.h:3046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3046) · [core_mqtt_serializer.h:3047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3047) · [core_mqtt_serializer.h:3049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3049)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidatePublishParams](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3079)


<a id="method-capi_3be22df7f6a27719"></a>
## `MQTT_ValidatePublishProperties`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `serverTopicAliasMax` | `uint16_t` | [in] Maximum topic alias value allowed by the server. |
| `propBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder structure. |
| `topicAlias` | `@uint16_t` | [out] Pointer to store the topic alias value if present. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishProperties ( uint16_t serverTopicAliasMax , const MQTTPropBuilder_t * propBuilder , uint16_t * topicAlias )
```

@[declare_mqtt_validatepublishproperties]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidatePublishProperties`](../net.lm2#L29350):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishProperties(input_serverTopicAliasMax input_propBuilder input_topicAlias)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5586)

Source: [core_mqtt_serializer.h:3035](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3035) · [core_mqtt_serializer.h:3036](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3036) · [core_mqtt_serializer.h:3027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3027) · [core_mqtt_serializer.h:3026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3026) · [core_mqtt_serializer.h:3028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3028)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidatePublishProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3036)


<a id="method-capi_b0dfb4fc79c2b83c"></a>
## `MQTT_ValidateSubscribeProperties`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `isSubscriptionIdAvailable` | `native_bool` | [in] Boolean indicating if subscription identifiers are supported. |
| `propBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder structure. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateSubscribeProperties ( bool isSubscriptionIdAvailable , const MQTTPropBuilder_t * propBuilder )
```

@[declare_mqtt_validatesubscribeproperties]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateSubscribeProperties`](../net.lm2#L27856):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateSubscribeProperties(input_isSubscriptionIdAvailable input_propBuilder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5489)

Source: [core_mqtt_serializer.h:2476](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2476) · [core_mqtt_serializer.h:2477](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2477) · [core_mqtt_serializer.h:2469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2469) · [core_mqtt_serializer.h:2470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2470)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateSubscribeProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2477)


<a id="method-capi_3e23495357a397c9"></a>
## `MQTT_ValidateUnsubscribeProperties`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing unsubscribe properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateUnsubscribeProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validateunsubscribeproperties]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateUnsubscribeProperties`](../net.lm2#L29450):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(input_pPropertyBuilder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3796)

Source: [core_mqtt_serializer.h:3106](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3106) · [core_mqtt_serializer.h:3107](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3107) · [core_mqtt_serializer.h:3101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3101)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateUnsubscribeProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3107)


<a id="method-capi_de7bafee284594c3"></a>
## `MQTT_ValidateWillProperties`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing will properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateWillProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

@[declare_mqtt_validatewillproperties]

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateWillProperties`](../net.lm2#L29457):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateWillProperties(input_pPropertyBuilder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:5081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5081)

Source: [core_mqtt_serializer.h:2010](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2010) · [core_mqtt_serializer.h:2011](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2011) · [core_mqtt_serializer.h:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2005)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateWillProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2011)


<a id="method-capi_67837a5665a0b094"></a>
## `updateContextWithConnectProps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropBuilder` | `@const_MQTTPropBuilder_t` | [in] Pointer to the property builder containing MQTT properties. Must not be NULL. |
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [out] Pointer to the connection properties structure to be updated. Must not be NULL. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t updateContextWithConnectProps ( const MQTTPropBuilder_t * pPropBuilder , MQTTConnectionProperties_t * pConnectProperties )
```

Updates the MQTT context with connect properties from the property builder.

This function processes the property builder and updates the connect properties
in the MQTT context. It handles the conversion and validation of properties from
the property builder to the connect properties structure.

**Result:** Returns one of the following:
- #MQTTSuccess if properties were successfully updated
- #MQTTBadParameter, MQTTBadResponse if invalid parameters are passed

Example

**Upstream example:**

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

Example included in the pinned source documentation; not executed here.

**Call shape [`updateContextWithConnectProps`](../net.lm2#L28634):**

```lm2
net\mqtt\coremqtt\updateContextWithConnectProps(input_pPropBuilder input_pConnectProperties)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [core_mqtt_serializer.c:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3012)

Source: [core_mqtt_serializer.h:2481](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2481) · [core_mqtt_serializer.h:2517](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2517)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: updateContextWithConnectProps](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2517)
