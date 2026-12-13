# control_extra:coremqtt — method reference

Pinned source version: `5.0.2`. License: MIT.

<a id="example"></a>
## LMX example · `MQTT_GetPacketId`

A new MQTT session starts with packet identifier 1. Request an identifier for an outgoing message.

```lm2
PacketNumber:
    @net\mqtt\coremqtt\MQTTContext_t: session
    return: uint16_t
    run:
        return: net\mqtt\coremqtt\MQTT_GetPacketId(session)
```

The method returns 1 and advances the session counter. The next call on the same session gives 2.

[`MQTT_GetPacketId`](#method-capi_587391547ed397fb)

## Practical examples

- [Match MQTT subscription filters](#scenario-more_systems_mqtt_topic_filter)

## Function examples

[`MQTTPropAdd_AuthData`](#worked-capi_9590823e0c0b715a) · [`MQTTPropAdd_MaxPacketSize`](#worked-capi_8ff26d4df14604b6) · [`MQTTPropertyBuilder_Init`](#worked-capi_496dc9102fa575a2) · [`MQTT_CancelCallback`](#worked-capi_199a2d89cd1ea87e)

[`MQTT_CheckConnectStatus`](#worked-capi_df2fdfdc9ff9f04e) · [`MQTT_GetDisconnectPacketSize`](#worked-capi_1c3e6a9551739f29) · [`MQTT_GetPingreqPacketSize`](#worked-capi_f145150c079a04d4) · [`MQTT_GetPublishPacketSize`](#worked-capi_61316868c9086e7e)

[`MQTT_InitConnect`](#worked-capi_113d7732d9142bd0) · [`MQTT_ValidatePublishAckProperties`](#worked-capi_d0381a9f9e922e05) · [`MQTT_ValidateUnsubscribeProperties`](#worked-capi_3e23495357a397c9)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_9590823e0c0b715a"></a>
## `MQTTPropAdd_AuthData`

@[declare_mqttpropadd_authdata]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `authData` | `const: @char` | [in] Pointer to the authentication data. |
| `authDataLength` | `size_t` | [in] Length of the authentication data (must be less than 65536). |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_AuthData ( MQTTPropBuilder_t * pPropertyBuilder , const char * authData , size_t authDataLength , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_AuthData`](../net.lm2#L28587):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthData(input_pPropertyBuilder input_authData input_authDataLength input_pOptionalMqttPacketType)
```

<a id="worked-capi_9590823e0c0b715a"></a>
**LMX example · `MQTTPropAdd_AuthData`**

Call `MQTTPropAdd_AuthData` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTTPropAdd_AuthData(pPropertyBuilder authData authDataLength pOptionalMqttPacketType)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt_prop_serializer.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-941)

Source: [core_mqtt_serializer.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2274) · [LMX adapter: net.lm2:28574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574) · [core_mqtt_serializer.h:2275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2275) · [LMX adapter: net.lm2:28574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574) · [core_mqtt_serializer.h:2263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2263) · [LMX adapter: net.lm2:28574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574) · [core_mqtt_serializer.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2264) · [LMX adapter: net.lm2:28574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574) · [core_mqtt_serializer.h:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2265) · [LMX adapter: net.lm2:28574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574) · [core_mqtt_serializer.h:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2262) · [LMX adapter: net.lm2:28574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2275 (coremqtt: MQTTPropAdd_AuthData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2275) · [LMX adapter: net.lm2:28574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574)


<a id="method-capi_d36690a449e2d66d"></a>
## `MQTTPropAdd_AuthMethod`

@[declare_mqttpropadd_authmethod]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `authMethod` | `const: @char` | [in] Pointer to the authentication method string. |
| `authMethodLength` | `size_t` | [in] Length of the authentication method string (must be less than 65536). |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_AuthMethod ( MQTTPropBuilder_t * pPropertyBuilder , const char * authMethod , size_t authMethodLength , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_AuthMethod`](../net.lm2#L28604):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_AuthMethod(input_pPropertyBuilder input_authMethod input_authMethodLength input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-913)

Source: [core_mqtt_serializer.h:2250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2250) · [LMX adapter: net.lm2:28591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591) · [core_mqtt_serializer.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2251) · [LMX adapter: net.lm2:28591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591) · [core_mqtt_serializer.h:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2239) · [LMX adapter: net.lm2:28591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591) · [core_mqtt_serializer.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2240) · [LMX adapter: net.lm2:28591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591) · [core_mqtt_serializer.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2241) · [LMX adapter: net.lm2:28591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591) · [core_mqtt_serializer.h:2238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2238) · [LMX adapter: net.lm2:28591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2251 (coremqtt: MQTTPropAdd_AuthMethod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2251) · [LMX adapter: net.lm2:28591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591)


<a id="method-capi_2a3ca48202837f0b"></a>
## `MQTTPropAdd_ContentType`

@[declare_mqttpropadd_contenttype]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `contentType` | `const: @char` | [in] Pointer to the content type string. |
| `contentTypeLength` | `size_t` | [in] Length of the content type string (must be less than 65536). |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ContentType ( MQTTPropBuilder_t * pPropertyBuilder , const char * contentType , size_t contentTypeLength , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_ContentType`](../net.lm2#L28621):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ContentType(input_pPropertyBuilder input_contentType input_contentTypeLength input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1126)

Source: [core_mqtt_serializer.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2433) · [LMX adapter: net.lm2:28608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608) · [core_mqtt_serializer.h:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2434) · [LMX adapter: net.lm2:28608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608) · [core_mqtt_serializer.h:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2422) · [LMX adapter: net.lm2:28608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608) · [core_mqtt_serializer.h:2423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2423) · [LMX adapter: net.lm2:28608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608) · [core_mqtt_serializer.h:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2424) · [LMX adapter: net.lm2:28608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608) · [core_mqtt_serializer.h:2421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2421) · [LMX adapter: net.lm2:28608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2434 (coremqtt: MQTTPropAdd_ContentType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2434) · [LMX adapter: net.lm2:28608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608)


<a id="method-capi_d743d891e5e74115"></a>
## `MQTTPropAdd_CorrelationData`

@[declare_mqttpropadd_correlationdata]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `pCorrelationData` | `const: @` | [in] Pointer to the correlation data. |
| `correlationLength` | `size_t` | [in] Length of the correlation data (must be less than 65536). |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_CorrelationData ( MQTTPropBuilder_t * pPropertyBuilder , const void * pCorrelationData , size_t correlationLength , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_CorrelationData`](../net.lm2#L28673):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_CorrelationData(input_pPropertyBuilder input_pCorrelationData input_correlationLength input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1098)

Source: [core_mqtt_serializer.h:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2409) · [LMX adapter: net.lm2:28660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660) · [core_mqtt_serializer.h:2410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2410) · [LMX adapter: net.lm2:28660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660) · [core_mqtt_serializer.h:2399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2399) · [LMX adapter: net.lm2:28660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660) · [core_mqtt_serializer.h:2398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2398) · [LMX adapter: net.lm2:28660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660) · [core_mqtt_serializer.h:2400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2400) · [LMX adapter: net.lm2:28660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660) · [core_mqtt_serializer.h:2397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2397) · [LMX adapter: net.lm2:28660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2410 (coremqtt: MQTTPropAdd_CorrelationData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2410) · [LMX adapter: net.lm2:28660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660)


<a id="method-capi_8ff26d4df14604b6"></a>
## `MQTTPropAdd_MaxPacketSize`

@[declare_mqttpropadd_maxpacketsize]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `maxPacketSize` | `uint32_t` | [in] The maximum packet size the client is willing to accept. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_MaxPacketSize ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t maxPacketSize , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_MaxPacketSize`](../net.lm2#L28814):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(input_pPropertyBuilder input_maxPacketSize input_pOptionalMqttPacketType)
```

<a id="worked-capi_8ff26d4df14604b6"></a>
**LMX example · `MQTTPropAdd_MaxPacketSize`**

Call `MQTTPropAdd_MaxPacketSize` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(pPropertyBuilder maxPacketSize pOptionalMqttPacketType)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt_prop_serializer.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-844)

Source: [core_mqtt_serializer.h:2161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2161) · [LMX adapter: net.lm2:28803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28803) · [core_mqtt_serializer.h:2162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2162) · [LMX adapter: net.lm2:28803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28803) · [core_mqtt_serializer.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2151) · [LMX adapter: net.lm2:28803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28803) · [core_mqtt_serializer.h:2152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2152) · [LMX adapter: net.lm2:28803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28803) · [core_mqtt_serializer.h:2150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2150) · [LMX adapter: net.lm2:28803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28803)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2162 (coremqtt: MQTTPropAdd_MaxPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2162) · [LMX adapter: net.lm2:28803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28803)


<a id="method-capi_2c930bdfdfc96837"></a>
## `MQTTPropAdd_MessageExpiry`

@[declare_mqttpropadd_messageexpiry]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `messageExpiry` | `uint32_t` | [in] The message expiry interval in seconds. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_MessageExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t messageExpiry , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_MessageExpiry`](../net.lm2#L28829):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_MessageExpiry(input_pPropertyBuilder input_messageExpiry input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1004)

Source: [core_mqtt_serializer.h:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2319) · [LMX adapter: net.lm2:28818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28818) · [core_mqtt_serializer.h:2320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2320) · [LMX adapter: net.lm2:28818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28818) · [core_mqtt_serializer.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2309) · [LMX adapter: net.lm2:28818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28818) · [core_mqtt_serializer.h:2310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2310) · [LMX adapter: net.lm2:28818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28818) · [core_mqtt_serializer.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2308) · [LMX adapter: net.lm2:28818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28818)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2320 (coremqtt: MQTTPropAdd_MessageExpiry)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2320) · [LMX adapter: net.lm2:28818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28818)


<a id="method-capi_b7dfa846bf6e3535"></a>
## `MQTTPropAdd_PayloadFormat`

@[declare_mqttpropadd_payloadformat]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `payloadFormat` | `native_bool` | [in] Boolean indicating the payload format (true for UTF-8, false for unspecified bytes). |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_PayloadFormat ( MQTTPropBuilder_t * pPropertyBuilder , bool payloadFormat , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_PayloadFormat`](../net.lm2#L28690):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_PayloadFormat(input_pPropertyBuilder input_payloadFormat input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-989)

Source: [core_mqtt_serializer.h:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2297) · [LMX adapter: net.lm2:28678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28678) · [core_mqtt_serializer.h:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2298) · [LMX adapter: net.lm2:28678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28678) · [core_mqtt_serializer.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2288) · [LMX adapter: net.lm2:28678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28678) · [core_mqtt_serializer.h:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2286) · [LMX adapter: net.lm2:28678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28678) · [core_mqtt_serializer.h:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2287) · [LMX adapter: net.lm2:28678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28678)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2298 (coremqtt: MQTTPropAdd_PayloadFormat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2298) · [LMX adapter: net.lm2:28678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28678)


<a id="method-capi_a6358408d2ebaee5"></a>
## `MQTTPropAdd_ReasonString`

@[declare_mqttpropadd_reasonstring]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `pReasonString` | `const: @char` | [in] Pointer to the reason string. |
| `reasonStringLength` | `size_t` | [in] Length of the reason string (must be less than 65536). |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ReasonString ( MQTTPropBuilder_t * pPropertyBuilder , const char * pReasonString , size_t reasonStringLength , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_ReasonString`](../net.lm2#L28638):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReasonString(input_pPropertyBuilder input_pReasonString input_reasonStringLength input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1154)

Source: [core_mqtt_serializer.h:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2457) · [LMX adapter: net.lm2:28625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625) · [core_mqtt_serializer.h:2458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2458) · [LMX adapter: net.lm2:28625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625) · [core_mqtt_serializer.h:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2448) · [LMX adapter: net.lm2:28625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625) · [core_mqtt_serializer.h:2445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2445) · [LMX adapter: net.lm2:28625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625) · [core_mqtt_serializer.h:2446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2446) · [LMX adapter: net.lm2:28625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625) · [core_mqtt_serializer.h:2447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2447) · [LMX adapter: net.lm2:28625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2458 (coremqtt: MQTTPropAdd_ReasonString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2458) · [LMX adapter: net.lm2:28625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625)


<a id="method-capi_2f2fc5cf39ceddfb"></a>
## `MQTTPropAdd_ReceiveMax`

@[declare_mqttpropadd_receivemax]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `receiveMax` | `uint16_t` | [in] The maximum number of QoS 1 and QoS 2 messages allowed to be received simultaneously. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ReceiveMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t receiveMax , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_ReceiveMax`](../net.lm2#L28768):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ReceiveMax(input_pPropertyBuilder input_receiveMax input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-819)

Source: [core_mqtt_serializer.h:2139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2139) · [LMX adapter: net.lm2:28756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28756) · [core_mqtt_serializer.h:2140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2140) · [LMX adapter: net.lm2:28756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28756) · [core_mqtt_serializer.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2130) · [LMX adapter: net.lm2:28756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28756) · [core_mqtt_serializer.h:2127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2127) · [LMX adapter: net.lm2:28756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28756) · [core_mqtt_serializer.h:2128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2128) · [LMX adapter: net.lm2:28756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28756)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2140 (coremqtt: MQTTPropAdd_ReceiveMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2140) · [LMX adapter: net.lm2:28756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28756)


<a id="method-capi_b537bf9daa59358a"></a>
## `MQTTPropAdd_RequestProbInfo`

@[declare_mqttpropadd_requestprobinfo]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `requestProblemInfo` | `native_bool` | [in] Boolean indicating whether problem information is requested. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_RequestProbInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestProblemInfo , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_RequestProbInfo`](../net.lm2#L28705):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestProbInfo(input_pPropertyBuilder input_requestProblemInfo input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-898)

Source: [core_mqtt_serializer.h:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2227) · [LMX adapter: net.lm2:28694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28694) · [core_mqtt_serializer.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2228) · [LMX adapter: net.lm2:28694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28694) · [core_mqtt_serializer.h:2218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2218) · [LMX adapter: net.lm2:28694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28694) · [core_mqtt_serializer.h:2216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2216) · [LMX adapter: net.lm2:28694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28694) · [core_mqtt_serializer.h:2217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2217) · [LMX adapter: net.lm2:28694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28694)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2228 (coremqtt: MQTTPropAdd_RequestProbInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2228) · [LMX adapter: net.lm2:28694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28694)


<a id="method-capi_0e6d8357c5b44597"></a>
## `MQTTPropAdd_RequestRespInfo`

@[declare_mqttpropadd_requestrespinfo]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `requestResponseInfo` | `native_bool` | [in] Boolean indicating whether response information is requested. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_RequestRespInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestResponseInfo , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_RequestRespInfo`](../net.lm2#L28720):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_RequestRespInfo(input_pPropertyBuilder input_requestResponseInfo input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-883)

Source: [core_mqtt_serializer.h:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2205) · [LMX adapter: net.lm2:28709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28709) · [core_mqtt_serializer.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2206) · [LMX adapter: net.lm2:28709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28709) · [core_mqtt_serializer.h:2196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2196) · [LMX adapter: net.lm2:28709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28709) · [core_mqtt_serializer.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2194) · [LMX adapter: net.lm2:28709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28709) · [core_mqtt_serializer.h:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2195) · [LMX adapter: net.lm2:28709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28709)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2206 (coremqtt: MQTTPropAdd_RequestRespInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2206) · [LMX adapter: net.lm2:28709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28709)


<a id="method-capi_62aad1d266c3c4bf"></a>
## `MQTTPropAdd_ResponseTopic`

@[declare_mqttpropadd_responsetopic]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `responseTopic` | `const: @char` | [in] Pointer to the response topic string. |
| `responseTopicLength` | `size_t` | [in] Length of the response topic string (must be less than 65536). |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_ResponseTopic ( MQTTPropBuilder_t * pPropertyBuilder , const char * responseTopic , size_t responseTopicLength , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_ResponseTopic`](../net.lm2#L28655):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_ResponseTopic(input_pPropertyBuilder input_responseTopic input_responseTopicLength input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1055)

Source: [core_mqtt_serializer.h:2386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2386) · [LMX adapter: net.lm2:28642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642) · [core_mqtt_serializer.h:2387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2387) · [LMX adapter: net.lm2:28642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642) · [core_mqtt_serializer.h:2377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2377) · [LMX adapter: net.lm2:28642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642) · [core_mqtt_serializer.h:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2374) · [LMX adapter: net.lm2:28642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642) · [core_mqtt_serializer.h:2375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2375) · [LMX adapter: net.lm2:28642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642) · [core_mqtt_serializer.h:2376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2376) · [LMX adapter: net.lm2:28642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2387 (coremqtt: MQTTPropAdd_ResponseTopic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2387) · [LMX adapter: net.lm2:28642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642)


<a id="method-capi_020adaadf5d8cbec"></a>
## `MQTTPropAdd_SessionExpiry`

@[declare_mqttpropadd_sessionexpiry]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `sessionExpiry` | `uint32_t` | [in] The Session Expiry Interval in seconds. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for validation. Can be NULL to skip packet type validation. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_SessionExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t sessionExpiry , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_SessionExpiry`](../net.lm2#L28844):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SessionExpiry(input_pPropertyBuilder input_sessionExpiry input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-805)

Source: [core_mqtt_serializer.h:2116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2116) · [LMX adapter: net.lm2:28833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28833) · [core_mqtt_serializer.h:2117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2117) · [LMX adapter: net.lm2:28833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28833) · [core_mqtt_serializer.h:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2108) · [LMX adapter: net.lm2:28833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28833) · [core_mqtt_serializer.h:2106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2106) · [LMX adapter: net.lm2:28833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28833) · [core_mqtt_serializer.h:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2107) · [LMX adapter: net.lm2:28833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28833)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2117 (coremqtt: MQTTPropAdd_SessionExpiry)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2117) · [LMX adapter: net.lm2:28833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28833)


<a id="method-capi_f2eeb239943134d3"></a>
## `MQTTPropAdd_SubscriptionId`

@[declare_mqttpropadd_subscriptionid]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure where the Subscription Identifier will be added. Must not be NULL. |
| `subscriptionId` | `uint32_t` | [in] The Subscription Identifier value to be added. Must be greater than 0. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_SubscriptionId ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t subscriptionId , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_SubscriptionId`](../net.lm2#L28860):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_SubscriptionId(input_pPropertyBuilder input_subscriptionId input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-615)

Source: [core_mqtt_serializer.h:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2073) · [LMX adapter: net.lm2:28848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28848) · [core_mqtt_serializer.h:2074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2074) · [LMX adapter: net.lm2:28848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28848) · [core_mqtt_serializer.h:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2043) · [LMX adapter: net.lm2:28848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28848) · [core_mqtt_serializer.h:2038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2038) · [LMX adapter: net.lm2:28848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28848) · [core_mqtt_serializer.h:2041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2041) · [LMX adapter: net.lm2:28848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28848)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2074 (coremqtt: MQTTPropAdd_SubscriptionId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2074) · [LMX adapter: net.lm2:28848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28848)


<a id="method-capi_ad3351b550a5c591"></a>
## `MQTTPropAdd_TopicAlias`

@[declare_mqttpropadd_topicalias]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `topicAlias` | `uint16_t` | [in] The topic alias value. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_TopicAlias ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAlias , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_TopicAlias`](../net.lm2#L28798):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAlias(input_pPropertyBuilder input_topicAlias input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1030)

Source: [core_mqtt_serializer.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2363) · [LMX adapter: net.lm2:28787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28787) · [core_mqtt_serializer.h:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2364) · [LMX adapter: net.lm2:28787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28787) · [core_mqtt_serializer.h:2354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2354) · [LMX adapter: net.lm2:28787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28787) · [core_mqtt_serializer.h:2352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2352) · [LMX adapter: net.lm2:28787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28787) · [core_mqtt_serializer.h:2353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2353) · [LMX adapter: net.lm2:28787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28787)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2364 (coremqtt: MQTTPropAdd_TopicAlias)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2364) · [LMX adapter: net.lm2:28787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28787)


<a id="method-capi_c776ab01a844035e"></a>
## `MQTTPropAdd_TopicAliasMax`

@[declare_mqttpropadd_topicaliasmax]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `topicAliasMax` | `uint16_t` | [in] The maximum value of topic alias accepted by the client. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_TopicAliasMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAliasMax , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_TopicAliasMax`](../net.lm2#L28783):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_TopicAliasMax(input_pPropertyBuilder input_topicAliasMax input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-869)

Source: [core_mqtt_serializer.h:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2183) · [LMX adapter: net.lm2:28772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28772) · [core_mqtt_serializer.h:2184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2184) · [LMX adapter: net.lm2:28772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28772) · [core_mqtt_serializer.h:2174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2174) · [LMX adapter: net.lm2:28772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28772) · [core_mqtt_serializer.h:2172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2172) · [LMX adapter: net.lm2:28772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28772) · [core_mqtt_serializer.h:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2173) · [LMX adapter: net.lm2:28772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28772)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2184 (coremqtt: MQTTPropAdd_TopicAliasMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2184) · [LMX adapter: net.lm2:28772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28772)


<a id="method-capi_30ec8b5e42c644d0"></a>
## `MQTTPropAdd_UserProp`

@[declare_mqttpropadd_userprop]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `userProperty` | `const: @MQTTUserProperty_t` | [in] The User Property to be added. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_UserProp ( MQTTPropBuilder_t * pPropertyBuilder , const MQTTUserProperty_t * userProperty , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_UserProp`](../net.lm2#L28736):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_UserProp(input_pPropertyBuilder input_userProperty input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-694)

Source: [core_mqtt_serializer.h:2095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2095) · [LMX adapter: net.lm2:28725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28725) · [core_mqtt_serializer.h:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2096) · [LMX adapter: net.lm2:28725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28725) · [core_mqtt_serializer.h:2086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2086) · [LMX adapter: net.lm2:28725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28725) · [core_mqtt_serializer.h:2084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2084) · [LMX adapter: net.lm2:28725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28725) · [core_mqtt_serializer.h:2085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2085) · [LMX adapter: net.lm2:28725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28725)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2096 (coremqtt: MQTTPropAdd_UserProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2096) · [LMX adapter: net.lm2:28725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28725)


<a id="method-capi_5d34096de6257af0"></a>
## `MQTTPropAdd_WillDelayInterval`

@[declare_mqttpropadd_willdelayinterval]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [out] Pointer to the property builder structure. |
| `willDelayInterval` | `uint32_t` | [in] Will Delay Interval in seconds. |
| `pOptionalMqttPacketType` | `const: @uint8_t` | [in] Optional MQTT packet type for which the property is being added. The function will check whether the given property can be added to the packet type if it is provided. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropAdd_WillDelayInterval ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t willDelayInterval , const uint8_t * pOptionalMqttPacketType )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropAdd_WillDelayInterval`](../net.lm2#L28875):**

```lm2
net\mqtt\coremqtt\MQTTPropAdd_WillDelayInterval(input_pPropertyBuilder input_willDelayInterval input_pOptionalMqttPacketType)
```

**C implementation:** [core_mqtt_prop_serializer.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1017)

Source: [core_mqtt_serializer.h:2341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2341) · [LMX adapter: net.lm2:28864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28864) · [core_mqtt_serializer.h:2342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2342) · [LMX adapter: net.lm2:28864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28864) · [core_mqtt_serializer.h:2332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2332) · [LMX adapter: net.lm2:28864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28864) · [core_mqtt_serializer.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2330) · [LMX adapter: net.lm2:28864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28864) · [core_mqtt_serializer.h:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2331) · [LMX adapter: net.lm2:28864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28864)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2342 (coremqtt: MQTTPropAdd_WillDelayInterval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2342) · [LMX adapter: net.lm2:28864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28864)


<a id="method-capi_4df13b8cc858d3dd"></a>
## `MQTTPropGet_AssignedClientId`

@[declare_mqttpropget_assignedclientid]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pClientId` | `const: @@char` | [out] Pointer to store the assigned client identifier string. |
| `pClientIdLength` | `@size_t` | [out] Pointer to store the client identifier length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AssignedClientId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pClientId , size_t * pClientIdLength )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_AssignedClientId`](../net.lm2#L29291):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AssignedClientId(input_pPropertyBuilder input_currentIndex input_pClientId input_pClientIdLength)
```

**C implementation:** [core_mqtt_prop_deserializer.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-668)

Source: [core_mqtt_serializer.h:2721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2721) · [LMX adapter: net.lm2:29278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278) · [core_mqtt_serializer.h:2722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2722) · [LMX adapter: net.lm2:29278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278) · [core_mqtt_serializer.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2714) · [LMX adapter: net.lm2:29278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278) · [core_mqtt_serializer.h:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2715) · [LMX adapter: net.lm2:29278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278) · [core_mqtt_serializer.h:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2716) · [LMX adapter: net.lm2:29278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278) · [core_mqtt_serializer.h:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2713) · [LMX adapter: net.lm2:29278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2722 (coremqtt: MQTTPropGet_AssignedClientId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2722) · [LMX adapter: net.lm2:29278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278)


<a id="method-capi_f5d4a3ead5ec06ac"></a>
## `MQTTPropGet_AuthData`

@[declare_mqttpropget_authdata]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pAuthData` | `const: @@char` | [out] Pointer to store the authentication data. |
| `pAuthDataLen` | `@size_t` | [out] Pointer to store the authentication data length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AuthData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthData , size_t * pAuthDataLen )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_AuthData`](../net.lm2#L29257):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthData(input_pPropertyBuilder input_currentIndex input_pAuthData input_pAuthDataLen)
```

**C implementation:** [core_mqtt_prop_deserializer.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-763)

Source: [core_mqtt_serializer.h:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2891) · [LMX adapter: net.lm2:29244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244) · [core_mqtt_serializer.h:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2892) · [LMX adapter: net.lm2:29244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244) · [core_mqtt_serializer.h:2884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2884) · [LMX adapter: net.lm2:29244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244) · [core_mqtt_serializer.h:2885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2885) · [LMX adapter: net.lm2:29244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244) · [core_mqtt_serializer.h:2886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2886) · [LMX adapter: net.lm2:29244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244) · [core_mqtt_serializer.h:2883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2883) · [LMX adapter: net.lm2:29244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2892 (coremqtt: MQTTPropGet_AuthData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2892) · [LMX adapter: net.lm2:29244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244)


<a id="method-capi_66dfc5b4549f9771"></a>
## `MQTTPropGet_AuthMethod`

@[declare_mqttpropget_authmethod]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pAuthMethod` | `const: @@char` | [out] Pointer to store the authentication method string. |
| `pAuthMethodLen` | `@size_t` | [out] Pointer to store the authentication method length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_AuthMethod ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthMethod , size_t * pAuthMethodLen )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_AuthMethod`](../net.lm2#L29274):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_AuthMethod(input_pPropertyBuilder input_currentIndex input_pAuthMethod input_pAuthMethodLen)
```

**C implementation:** [core_mqtt_prop_deserializer.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-753)

Source: [core_mqtt_serializer.h:2873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2873) · [LMX adapter: net.lm2:29261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261) · [core_mqtt_serializer.h:2874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2874) · [LMX adapter: net.lm2:29261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261) · [core_mqtt_serializer.h:2866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2866) · [LMX adapter: net.lm2:29261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261) · [core_mqtt_serializer.h:2867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2867) · [LMX adapter: net.lm2:29261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261) · [core_mqtt_serializer.h:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2868) · [LMX adapter: net.lm2:29261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261) · [core_mqtt_serializer.h:2865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2865) · [LMX adapter: net.lm2:29261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2874 (coremqtt: MQTTPropGet_AuthMethod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2874) · [LMX adapter: net.lm2:29261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261)


<a id="method-capi_1bce9e276fbf2c61"></a>
## `MQTTPropGet_ContentType`

@[declare_mqttpropget_contenttype]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder containing the properties. |
| `currentIndex` | `@size_t` | [in,out] Pointer to the current index in the property buffer. Updated to point past the property on success. |
| `pContentType` | `const: @@char` | [out] Pointer to store the extracted Content Type string. |
| `pContentTypeLength` | `@size_t` | [out] Pointer to store the length of the Content Type string. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ContentType ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pContentType , size_t * pContentTypeLength )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ContentType`](../net.lm2#L29308):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ContentType(input_pPropertyBuilder input_currentIndex input_pContentType input_pContentTypeLength)
```

**C implementation:** [core_mqtt_prop_deserializer.c:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-872)

Source: [core_mqtt_serializer.h:3014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3014) · [LMX adapter: net.lm2:29295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295) · [core_mqtt_serializer.h:3015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3015) · [LMX adapter: net.lm2:29295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295) · [core_mqtt_serializer.h:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3006) · [LMX adapter: net.lm2:29295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295) · [core_mqtt_serializer.h:3008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3008) · [LMX adapter: net.lm2:29295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295) · [core_mqtt_serializer.h:3009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3009) · [LMX adapter: net.lm2:29295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295) · [core_mqtt_serializer.h:3005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3005) · [LMX adapter: net.lm2:29295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3015 (coremqtt: MQTTPropGet_ContentType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3015) · [LMX adapter: net.lm2:29295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295)


<a id="method-capi_994fcabe5bca3fc0"></a>
## `MQTTPropGet_CorrelationData`

@[declare_mqttpropget_correlationdata]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pCorrelationData` | `const: @@char` | [out] Pointer to store the correlation data. |
| `pCorrelationDataLength` | `@size_t` | [out] Pointer to store the correlation data length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_CorrelationData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pCorrelationData , size_t * pCorrelationDataLength )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_CorrelationData`](../net.lm2#L29325):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_CorrelationData(input_pPropertyBuilder input_currentIndex input_pCorrelationData input_pCorrelationDataLength)
```

**C implementation:** [core_mqtt_prop_deserializer.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-810)

Source: [core_mqtt_serializer.h:2975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2975) · [LMX adapter: net.lm2:29312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312) · [core_mqtt_serializer.h:2976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2976) · [LMX adapter: net.lm2:29312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312) · [core_mqtt_serializer.h:2968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2968) · [LMX adapter: net.lm2:29312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312) · [core_mqtt_serializer.h:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2969) · [LMX adapter: net.lm2:29312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312) · [core_mqtt_serializer.h:2970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2970) · [LMX adapter: net.lm2:29312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312) · [core_mqtt_serializer.h:2967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2967) · [LMX adapter: net.lm2:29312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2976 (coremqtt: MQTTPropGet_CorrelationData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2976) · [LMX adapter: net.lm2:29312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312)


<a id="method-capi_313dd111494ea9cf"></a>
## `MQTTPropGet_MaxPacketSize`

@[declare_mqttpropget_maxpacketsize]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pMaxPacketSize` | `@uint32_t` | [out] Pointer to store the maximum packet size in bytes. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MaxPacketSize ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMaxPacketSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_MaxPacketSize`](../net.lm2#L29486):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxPacketSize(input_pPropertyBuilder input_currentIndex input_pMaxPacketSize)
```

**C implementation:** [core_mqtt_prop_deserializer.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-659)

Source: [core_mqtt_serializer.h:2704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2704) · [LMX adapter: net.lm2:29475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29475) · [core_mqtt_serializer.h:2705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2705) · [LMX adapter: net.lm2:29475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29475) · [core_mqtt_serializer.h:2698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2698) · [LMX adapter: net.lm2:29475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29475) · [core_mqtt_serializer.h:2699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2699) · [LMX adapter: net.lm2:29475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29475) · [core_mqtt_serializer.h:2697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2697) · [LMX adapter: net.lm2:29475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29475)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2705 (coremqtt: MQTTPropGet_MaxPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2705) · [LMX adapter: net.lm2:29475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29475)


<a id="method-capi_afeb82016f0cac8d"></a>
## `MQTTPropGet_MaxQos`

@[declare_mqttpropget_maxqos]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pMaxQos` | `@uint8_t` | [out] Pointer to store the maximum QoS level (0, 1, or 2). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MaxQos ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pMaxQos )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_MaxQos`](../net.lm2#L29547):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MaxQos(input_pPropertyBuilder input_currentIndex input_pMaxQos)
```

**C implementation:** [core_mqtt_prop_deserializer.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-641)

Source: [core_mqtt_serializer.h:2672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2672) · [LMX adapter: net.lm2:29536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29536) · [core_mqtt_serializer.h:2673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2673) · [LMX adapter: net.lm2:29536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29536) · [core_mqtt_serializer.h:2666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2666) · [LMX adapter: net.lm2:29536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29536) · [core_mqtt_serializer.h:2667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2667) · [LMX adapter: net.lm2:29536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29536) · [core_mqtt_serializer.h:2665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2665) · [LMX adapter: net.lm2:29536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29536)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2673 (coremqtt: MQTTPropGet_MaxQos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2673) · [LMX adapter: net.lm2:29536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29536)


<a id="method-capi_6c4768da95a75b52"></a>
## `MQTTPropGet_MessageExpiryInterval`

@[declare_mqttpropget_messageexpiryinterval]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pMessageExpiry` | `@uint32_t` | [out] Pointer to store the message expiry interval in seconds. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_MessageExpiryInterval ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMessageExpiry )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_MessageExpiryInterval`](../net.lm2#L29501):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_MessageExpiryInterval(input_pPropertyBuilder input_currentIndex input_pMessageExpiry)
```

**C implementation:** [core_mqtt_prop_deserializer.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-782)

Source: [core_mqtt_serializer.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2924) · [LMX adapter: net.lm2:29490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29490) · [core_mqtt_serializer.h:2925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2925) · [LMX adapter: net.lm2:29490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29490) · [core_mqtt_serializer.h:2918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2918) · [LMX adapter: net.lm2:29490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29490) · [core_mqtt_serializer.h:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2919) · [LMX adapter: net.lm2:29490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29490) · [core_mqtt_serializer.h:2917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2917) · [LMX adapter: net.lm2:29490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29490)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2925 (coremqtt: MQTTPropGet_MessageExpiryInterval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2925) · [LMX adapter: net.lm2:29490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29490)


<a id="method-capi_8b36683648f32e7d"></a>
## `MQTTPropGet_PayloadFormatIndicator`

@[declare_mqttpropget_payloadformatindicator]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pPayloadFormat` | `@uint8_t` | [out] Pointer to store the payload format indicator (0=unspecified, 1=UTF-8). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_PayloadFormatIndicator ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pPayloadFormat )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_PayloadFormatIndicator`](../net.lm2#L29562):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_PayloadFormatIndicator(input_pPropertyBuilder input_currentIndex input_pPayloadFormat)
```

**C implementation:** [core_mqtt_prop_deserializer.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-773)

Source: [core_mqtt_serializer.h:2908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2908) · [LMX adapter: net.lm2:29551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29551) · [core_mqtt_serializer.h:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2909) · [LMX adapter: net.lm2:29551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29551) · [core_mqtt_serializer.h:2902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2902) · [LMX adapter: net.lm2:29551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29551) · [core_mqtt_serializer.h:2903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2903) · [LMX adapter: net.lm2:29551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29551) · [core_mqtt_serializer.h:2901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2901) · [LMX adapter: net.lm2:29551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29551)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2909 (coremqtt: MQTTPropGet_PayloadFormatIndicator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2909) · [LMX adapter: net.lm2:29551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29551)


<a id="method-capi_af2ceab6c9c14cd1"></a>
## `MQTTPropGet_ReasonString`

@[declare_mqttpropget_reasonstring]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pReasonString` | `const: @@char` | [out] Pointer to store the reason string. |
| `pReasonStringLength` | `@size_t` | [out] Pointer to store the reason string length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ReasonString ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pReasonString , size_t * pReasonStringLength )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ReasonString`](../net.lm2#L29342):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReasonString(input_pPropertyBuilder input_currentIndex input_pReasonString input_pReasonStringLength)
```

**C implementation:** [core_mqtt_prop_deserializer.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-687)

Source: [core_mqtt_serializer.h:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2755) · [LMX adapter: net.lm2:29329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329) · [core_mqtt_serializer.h:2756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2756) · [LMX adapter: net.lm2:29329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329) · [core_mqtt_serializer.h:2748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2748) · [LMX adapter: net.lm2:29329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329) · [core_mqtt_serializer.h:2747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2747) · [LMX adapter: net.lm2:29329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329) · [core_mqtt_serializer.h:2749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2749) · [LMX adapter: net.lm2:29329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329) · [core_mqtt_serializer.h:2750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2750) · [LMX adapter: net.lm2:29329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2756 (coremqtt: MQTTPropGet_ReasonString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2756) · [LMX adapter: net.lm2:29329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329)


<a id="method-capi_ceb36551d122890d"></a>
## `MQTTPropGet_ReceiveMax`

@[declare_mqttpropget_receivemax]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pReceiveMax` | `@uint16_t` | [out] Pointer to store the receive maximum value. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ReceiveMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pReceiveMax )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ReceiveMax`](../net.lm2#L29425):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ReceiveMax(input_pPropertyBuilder input_currentIndex input_pReceiveMax)
```

**C implementation:** [core_mqtt_prop_deserializer.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-632)

Source: [core_mqtt_serializer.h:2656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2656) · [LMX adapter: net.lm2:29414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29414) · [core_mqtt_serializer.h:2657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2657) · [LMX adapter: net.lm2:29414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29414) · [core_mqtt_serializer.h:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2650) · [LMX adapter: net.lm2:29414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29414) · [core_mqtt_serializer.h:2649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2649) · [LMX adapter: net.lm2:29414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29414) · [core_mqtt_serializer.h:2651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2651) · [LMX adapter: net.lm2:29414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29414)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2657 (coremqtt: MQTTPropGet_ReceiveMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2657) · [LMX adapter: net.lm2:29414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29414)


<a id="method-capi_7085adc8c382cab7"></a>
## `MQTTPropGet_ResponseInfo`

@[declare_mqttpropget_responseinfo]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pResponseInfo` | `const: @@char` | [out] Pointer to store the response information string. |
| `pResponseInfoLength` | `@size_t` | [out] Pointer to store the response information length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ResponseInfo ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseInfo , size_t * pResponseInfoLength )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ResponseInfo`](../net.lm2#L29359):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseInfo(input_pPropertyBuilder input_currentIndex input_pResponseInfo input_pResponseInfoLength)
```

**C implementation:** [core_mqtt_prop_deserializer.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-733)

Source: [core_mqtt_serializer.h:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2837) · [LMX adapter: net.lm2:29346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346) · [core_mqtt_serializer.h:2838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2838) · [LMX adapter: net.lm2:29346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346) · [core_mqtt_serializer.h:2830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2830) · [LMX adapter: net.lm2:29346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346) · [core_mqtt_serializer.h:2829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2829) · [LMX adapter: net.lm2:29346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346) · [core_mqtt_serializer.h:2831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2831) · [LMX adapter: net.lm2:29346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346) · [core_mqtt_serializer.h:2832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2832) · [LMX adapter: net.lm2:29346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2838 (coremqtt: MQTTPropGet_ResponseInfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2838) · [LMX adapter: net.lm2:29346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346)


<a id="method-capi_718501402e74148a"></a>
## `MQTTPropGet_ResponseTopic`

@[declare_mqttpropget_responsetopic]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pResponseTopic` | `const: @@char` | [out] Pointer to store the response topic string. |
| `pResponseTopicLength` | `@size_t` | [out] Pointer to store the response topic length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ResponseTopic ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseTopic , size_t * pResponseTopicLength )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ResponseTopic`](../net.lm2#L29376):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ResponseTopic(input_pPropertyBuilder input_currentIndex input_pResponseTopic input_pResponseTopicLength)
```

**C implementation:** [core_mqtt_prop_deserializer.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-800)

Source: [core_mqtt_serializer.h:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2957) · [LMX adapter: net.lm2:29363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363) · [core_mqtt_serializer.h:2958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2958) · [LMX adapter: net.lm2:29363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363) · [core_mqtt_serializer.h:2950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2950) · [LMX adapter: net.lm2:29363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363) · [core_mqtt_serializer.h:2949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2949) · [LMX adapter: net.lm2:29363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363) · [core_mqtt_serializer.h:2951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2951) · [LMX adapter: net.lm2:29363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363) · [core_mqtt_serializer.h:2952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2952) · [LMX adapter: net.lm2:29363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2958 (coremqtt: MQTTPropGet_ResponseTopic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2958) · [LMX adapter: net.lm2:29363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363)


<a id="method-capi_4df11d3c4cb3970e"></a>
## `MQTTPropGet_RetainAvailable`

@[declare_mqttpropget_retainavailable]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pRetainAvailable` | `@uint8_t` | [out] Pointer to store the retain available flag (0 or 1). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_RetainAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pRetainAvailable )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_RetainAvailable`](../net.lm2#L29577):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_RetainAvailable(input_pPropertyBuilder input_currentIndex input_pRetainAvailable)
```

**C implementation:** [core_mqtt_prop_deserializer.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-650)

Source: [core_mqtt_serializer.h:2688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2688) · [LMX adapter: net.lm2:29566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29566) · [core_mqtt_serializer.h:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2689) · [LMX adapter: net.lm2:29566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29566) · [core_mqtt_serializer.h:2682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2682) · [LMX adapter: net.lm2:29566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29566) · [core_mqtt_serializer.h:2681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2681) · [LMX adapter: net.lm2:29566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29566) · [core_mqtt_serializer.h:2683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2683) · [LMX adapter: net.lm2:29566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29566)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2689 (coremqtt: MQTTPropGet_RetainAvailable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2689) · [LMX adapter: net.lm2:29566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29566)


<a id="method-capi_de796e6810948947"></a>
## `MQTTPropGet_ServerKeepAlive`

@[declare_mqttpropget_serverkeepalive]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pServerKeepAlive` | `@uint16_t` | [out] Pointer to store the server keep alive interval in seconds. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ServerKeepAlive ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pServerKeepAlive )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ServerKeepAlive`](../net.lm2#L29440):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerKeepAlive(input_pPropertyBuilder input_currentIndex input_pServerKeepAlive)
```

**C implementation:** [core_mqtt_prop_deserializer.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-724)

Source: [core_mqtt_serializer.h:2820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2820) · [LMX adapter: net.lm2:29429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29429) · [core_mqtt_serializer.h:2821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2821) · [LMX adapter: net.lm2:29429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29429) · [core_mqtt_serializer.h:2814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2814) · [LMX adapter: net.lm2:29429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29429) · [core_mqtt_serializer.h:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2813) · [LMX adapter: net.lm2:29429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29429) · [core_mqtt_serializer.h:2815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2815) · [LMX adapter: net.lm2:29429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29429)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2821 (coremqtt: MQTTPropGet_ServerKeepAlive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2821) · [LMX adapter: net.lm2:29429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29429)


<a id="method-capi_fa824fe3a138a975"></a>
## `MQTTPropGet_ServerRef`

@[declare_mqttpropget_serverref]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pServerRef` | `const: @@char` | [out] Pointer to store the server reference string. |
| `pServerRefLength` | `@size_t` | [out] Pointer to store the server reference length. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_ServerRef ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pServerRef , size_t * pServerRefLength )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_ServerRef`](../net.lm2#L29393):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_ServerRef(input_pPropertyBuilder input_currentIndex input_pServerRef input_pServerRefLength)
```

**C implementation:** [core_mqtt_prop_deserializer.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-743)

Source: [core_mqtt_serializer.h:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2855) · [LMX adapter: net.lm2:29380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380) · [core_mqtt_serializer.h:2856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2856) · [LMX adapter: net.lm2:29380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380) · [core_mqtt_serializer.h:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2848) · [LMX adapter: net.lm2:29380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380) · [core_mqtt_serializer.h:2847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2847) · [LMX adapter: net.lm2:29380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380) · [core_mqtt_serializer.h:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2849) · [LMX adapter: net.lm2:29380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380) · [core_mqtt_serializer.h:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2850) · [LMX adapter: net.lm2:29380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2856 (coremqtt: MQTTPropGet_ServerRef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2856) · [LMX adapter: net.lm2:29380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380)


<a id="method-capi_37af41d7ad40d16b"></a>
## `MQTTPropGet_SessionExpiry`

@[declare_mqttpropget_sessionexpiry]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pSessionExpiry` | `@uint32_t` | [out] Pointer to store the session expiry interval in seconds. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SessionExpiry ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSessionExpiry )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_SessionExpiry`](../net.lm2#L29516):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SessionExpiry(input_pPropertyBuilder input_currentIndex input_pSessionExpiry)
```

**C implementation:** [core_mqtt_prop_deserializer.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-623)

Source: [core_mqtt_serializer.h:2640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2640) · [LMX adapter: net.lm2:29505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29505) · [core_mqtt_serializer.h:2641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2641) · [LMX adapter: net.lm2:29505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29505) · [core_mqtt_serializer.h:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2634) · [LMX adapter: net.lm2:29505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29505) · [core_mqtt_serializer.h:2633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2633) · [LMX adapter: net.lm2:29505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29505) · [core_mqtt_serializer.h:2635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2635) · [LMX adapter: net.lm2:29505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29505)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2641 (coremqtt: MQTTPropGet_SessionExpiry)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2641) · [LMX adapter: net.lm2:29505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29505)


<a id="method-capi_223da0a4e30d4087"></a>
## `MQTTPropGet_SharedSubAvailable`

@[declare_mqttpropget_sharedsubavailable]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pSharedSubAvailable` | `@uint8_t` | [out] Pointer to store the shared subscription available flag (0 or 1). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SharedSubAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSharedSubAvailable )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_SharedSubAvailable`](../net.lm2#L29592):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SharedSubAvailable(input_pPropertyBuilder input_currentIndex input_pSharedSubAvailable)
```

**C implementation:** [core_mqtt_prop_deserializer.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-715)

Source: [core_mqtt_serializer.h:2804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2804) · [LMX adapter: net.lm2:29581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29581) · [core_mqtt_serializer.h:2805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2805) · [LMX adapter: net.lm2:29581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29581) · [core_mqtt_serializer.h:2798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2798) · [LMX adapter: net.lm2:29581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29581) · [core_mqtt_serializer.h:2797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2797) · [LMX adapter: net.lm2:29581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29581) · [core_mqtt_serializer.h:2799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2799) · [LMX adapter: net.lm2:29581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29581)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2805 (coremqtt: MQTTPropGet_SharedSubAvailable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2805) · [LMX adapter: net.lm2:29581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29581)


<a id="method-capi_aa57318c129bd9f3"></a>
## `MQTTPropGet_SubsIdAvailable`

@[declare_mqttpropget_subsidavailable]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pSubsIdAvailable` | `@uint8_t` | [out] Pointer to store the subscription identifier available flag (0 or 1). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SubsIdAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSubsIdAvailable )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_SubsIdAvailable`](../net.lm2#L29607):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubsIdAvailable(input_pPropertyBuilder input_currentIndex input_pSubsIdAvailable)
```

**C implementation:** [core_mqtt_prop_deserializer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-706)

Source: [core_mqtt_serializer.h:2788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2788) · [LMX adapter: net.lm2:29596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29596) · [core_mqtt_serializer.h:2789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2789) · [LMX adapter: net.lm2:29596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29596) · [core_mqtt_serializer.h:2782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2782) · [LMX adapter: net.lm2:29596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29596) · [core_mqtt_serializer.h:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2781) · [LMX adapter: net.lm2:29596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29596) · [core_mqtt_serializer.h:2783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2783) · [LMX adapter: net.lm2:29596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29596)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2789 (coremqtt: MQTTPropGet_SubsIdAvailable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2789) · [LMX adapter: net.lm2:29596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29596)


<a id="method-capi_c647db9401085c99"></a>
## `MQTTPropGet_SubscriptionId`

@[declare_mqttpropget_subscriptionid]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pSubscriptionId` | `@uint32_t` | [out] Pointer to store the subscription identifier (variable byte integer). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_SubscriptionId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSubscriptionId )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_SubscriptionId`](../net.lm2#L29531):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_SubscriptionId(input_pPropertyBuilder input_currentIndex input_pSubscriptionId)
```

**C implementation:** [core_mqtt_prop_deserializer.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-820)

Source: [core_mqtt_serializer.h:2992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2992) · [LMX adapter: net.lm2:29520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29520) · [core_mqtt_serializer.h:2993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2993) · [LMX adapter: net.lm2:29520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29520) · [core_mqtt_serializer.h:2986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2986) · [LMX adapter: net.lm2:29520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29520) · [core_mqtt_serializer.h:2985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2985) · [LMX adapter: net.lm2:29520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29520) · [core_mqtt_serializer.h:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2987) · [LMX adapter: net.lm2:29520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29520)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2993 (coremqtt: MQTTPropGet_SubscriptionId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2993) · [LMX adapter: net.lm2:29520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29520)


<a id="method-capi_51b14ea12f0a4d41"></a>
## `MQTTPropGet_TopicAlias`

@[declare_mqttpropget_topicalias]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pTopicAlias` | `@uint16_t` | [out] Pointer to store the topic alias value. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_TopicAlias ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAlias )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_TopicAlias`](../net.lm2#L29470):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAlias(input_pPropertyBuilder input_currentIndex input_pTopicAlias)
```

**C implementation:** [core_mqtt_prop_deserializer.c:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-791)

Source: [core_mqtt_serializer.h:2940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2940) · [LMX adapter: net.lm2:29459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29459) · [core_mqtt_serializer.h:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2941) · [LMX adapter: net.lm2:29459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29459) · [core_mqtt_serializer.h:2934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2934) · [LMX adapter: net.lm2:29459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29459) · [core_mqtt_serializer.h:2933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2933) · [LMX adapter: net.lm2:29459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29459) · [core_mqtt_serializer.h:2935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2935) · [LMX adapter: net.lm2:29459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29459)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2941 (coremqtt: MQTTPropGet_TopicAlias)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2941) · [LMX adapter: net.lm2:29459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29459)


<a id="method-capi_50ab2678c1a342fa"></a>
## `MQTTPropGet_TopicAliasMax`

@[declare_mqttpropget_topicaliasmax]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pTopicAliasMax` | `@uint16_t` | [out] Pointer to store the topic alias maximum value. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_TopicAliasMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAliasMax )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_TopicAliasMax`](../net.lm2#L29455):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_TopicAliasMax(input_pPropertyBuilder input_currentIndex input_pTopicAliasMax)
```

**C implementation:** [core_mqtt_prop_deserializer.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-678)

Source: [core_mqtt_serializer.h:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2738) · [LMX adapter: net.lm2:29444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29444) · [core_mqtt_serializer.h:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2739) · [LMX adapter: net.lm2:29444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29444) · [core_mqtt_serializer.h:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2732) · [LMX adapter: net.lm2:29444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29444) · [core_mqtt_serializer.h:2731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2731) · [LMX adapter: net.lm2:29444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29444) · [core_mqtt_serializer.h:2733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2733) · [LMX adapter: net.lm2:29444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29444)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2739 (coremqtt: MQTTPropGet_TopicAliasMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2739) · [LMX adapter: net.lm2:29444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29444)


<a id="method-capi_49382cee898c331d"></a>
## `MQTTPropGet_UserProp`

@[declare_mqttpropget_userprop]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pUserProperty` | `@MQTTUserProperty_t` | [out] Pointer to store the user property key-value pair. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_UserProp ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , MQTTUserProperty_t * pUserProperty )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_UserProp`](../net.lm2#L29409):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_UserProp(input_pPropertyBuilder input_currentIndex input_pUserProperty)
```

**C implementation:** [core_mqtt_prop_deserializer.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-566)

Source: [core_mqtt_serializer.h:2624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2624) · [LMX adapter: net.lm2:29398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29398) · [core_mqtt_serializer.h:2625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2625) · [LMX adapter: net.lm2:29398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29398) · [core_mqtt_serializer.h:2618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2618) · [LMX adapter: net.lm2:29398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29398) · [core_mqtt_serializer.h:2617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2617) · [LMX adapter: net.lm2:29398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29398) · [core_mqtt_serializer.h:2619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2619) · [LMX adapter: net.lm2:29398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29398)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2625 (coremqtt: MQTTPropGet_UserProp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2625) · [LMX adapter: net.lm2:29398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29398)


<a id="method-capi_7bce458e30f97dc3"></a>
## `MQTTPropGet_WildcardId`

@[declare_mqttpropget_wildcardid]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder to get property from. |
| `currentIndex` | `@size_t` | [in,out] Current index in the property builder buffer. Updated to next property on success. |
| `pWildcardAvailable` | `@uint8_t` | [out] Pointer to store the wildcard subscription available flag (0 or 1). |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTTPropGet_WildcardId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pWildcardAvailable )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropGet_WildcardId`](../net.lm2#L29622):**

```lm2
net\mqtt\coremqtt\MQTTPropGet_WildcardId(input_pPropertyBuilder input_currentIndex input_pWildcardAvailable)
```

**C implementation:** [core_mqtt_prop_deserializer.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-697)

Source: [core_mqtt_serializer.h:2772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2772) · [LMX adapter: net.lm2:29611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29611) · [core_mqtt_serializer.h:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2773) · [LMX adapter: net.lm2:29611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29611) · [core_mqtt_serializer.h:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2766) · [LMX adapter: net.lm2:29611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29611) · [core_mqtt_serializer.h:2765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2765) · [LMX adapter: net.lm2:29611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29611) · [core_mqtt_serializer.h:2767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2767) · [LMX adapter: net.lm2:29611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29611)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2773 (coremqtt: MQTTPropGet_WildcardId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2773) · [LMX adapter: net.lm2:29611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29611)


<a id="method-capi_496dc9102fa575a2"></a>
## `MQTTPropertyBuilder_Init`

@[declare_mqttpropertybuilder_init]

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

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTTPropertyBuilder_Init`](../net.lm2#L28751):**

```lm2
net\mqtt\coremqtt\MQTTPropertyBuilder_Init(input_pPropertyBuilder input_buffer input_length)
```

<a id="worked-capi_496dc9102fa575a2"></a>
**LMX example · `MQTTPropertyBuilder_Init`**

Call `MQTTPropertyBuilder_Init` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTTPropertyBuilder_Init(pPropertyBuilder buffer length)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt_serializer.c:5044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5044)

Source: [core_mqtt_serializer.h:1996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1996) · [LMX adapter: net.lm2:28741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28741) · [core_mqtt_serializer.h:1997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1997) · [LMX adapter: net.lm2:28741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28741) · [core_mqtt_serializer.h:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1989) · [LMX adapter: net.lm2:28741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28741) · [core_mqtt_serializer.h:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1990) · [LMX adapter: net.lm2:28741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28741) · [core_mqtt_serializer.h:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1988) · [LMX adapter: net.lm2:28741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28741)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1997 (coremqtt: MQTTPropertyBuilder_Init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1997) · [LMX adapter: net.lm2:28741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28741)


<a id="method-capi_7c8d14d19559ee84"></a>
## `MQTT_CalculateStateAck`

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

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

**Native result:** `MQTTPublishState_t`.

**Call shape [`MQTT_CalculateStateAck`](../net.lm2#L28328):**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStateAck(input_packetType input_opType input_qos)
```

**C implementation:** [core_mqtt_state.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-654)

Source: [core_mqtt_state.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-158) · [LMX adapter: net.lm2:28318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28318) · [core_mqtt_state.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-162) · [LMX adapter: net.lm2:28318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28318) · [core_mqtt_state.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-152) · [LMX adapter: net.lm2:28318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28318) · [core_mqtt_state.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-151) · [LMX adapter: net.lm2:28318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28318) · [core_mqtt_state.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-153) · [LMX adapter: net.lm2:28318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28318)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:162 (coremqtt: MQTT_CalculateStateAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-162) · [LMX adapter: net.lm2:28318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28318)


<a id="method-capi_a4fb5bb74c01c85d"></a>
## `MQTT_CalculateStatePublish`

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opType` | `MQTTStateOperation_t` | [in] Send or Receive. |
| `qos` | `MQTTQoS_t` | [in] 0, 1, or 2. |

**LMX result type:** `MQTTPublishState_t`.

```c
MQTTPublishState_t MQTT_CalculateStatePublish ( MQTTStateOperation_t opType , MQTTQoS_t qos )
```

**Native result:** `MQTTPublishState_t`.

**Call shape [`MQTT_CalculateStatePublish`](../net.lm2#L28341):**

```lm2
net\mqtt\coremqtt\MQTT_CalculateStatePublish(input_opType input_qos)
```

**C implementation:** [core_mqtt_state.c:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-851)

Source: [core_mqtt_state.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-96) · [LMX adapter: net.lm2:28333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28333) · [core_mqtt_state.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-100) · [LMX adapter: net.lm2:28333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28333) · [core_mqtt_state.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-90) · [LMX adapter: net.lm2:28333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28333) · [core_mqtt_state.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-91) · [LMX adapter: net.lm2:28333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:100 (coremqtt: MQTT_CalculateStatePublish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-100) · [LMX adapter: net.lm2:28333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28333)


<a id="method-capi_199a2d89cd1ea87e"></a>
## `MQTT_CancelCallback`

@[declare_mqtt_cancelcallback]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `const: @MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] packet ID corresponding to the outstanding publish. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_CancelCallback ( const MQTTContext_t * pContext , uint16_t packetId )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_CancelCallback`](../net.lm2#L28955):**

```lm2
net\mqtt\coremqtt\MQTT_CancelCallback(input_pContext input_packetId)
```

<a id="worked-capi_199a2d89cd1ea87e"></a>
**LMX example · `MQTT_CancelCallback`**

Call `MQTT_CancelCallback` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_CancelCallback(pContext packetId)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt.c:4353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4353)

Source: [core_mqtt.h:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1076) · [LMX adapter: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28947) · [core_mqtt.h:1077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1077) · [LMX adapter: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28947) · [core_mqtt.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1070) · [LMX adapter: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28947) · [core_mqtt.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1071) · [LMX adapter: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28947)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1077 (coremqtt: MQTT_CancelCallback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1077) · [LMX adapter: net.lm2:28947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28947)


<a id="method-capi_df2fdfdc9ff9f04e"></a>
## `MQTT_CheckConnectStatus`

@[declare_mqtt_checkconnectstatus]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `const: @MQTTContext_t` | [in] Initialized MQTT context. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_CheckConnectStatus ( const MQTTContext_t * pContext )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_CheckConnectStatus`](../net.lm2#L29965):**

```lm2
net\mqtt\coremqtt\MQTT_CheckConnectStatus(input_pContext)
```

<a id="worked-capi_df2fdfdc9ff9f04e"></a>
**LMX example · `MQTT_CheckConnectStatus`**

Call `MQTT_CheckConnectStatus` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_CheckConnectStatus(pContext)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt.c:4385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4385)

Source: [core_mqtt.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-735) · [LMX adapter: net.lm2:29959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29959) · [core_mqtt.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-736) · [LMX adapter: net.lm2:29959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29959) · [core_mqtt.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-728) · [LMX adapter: net.lm2:29959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29959)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:736 (coremqtt: MQTT_CheckConnectStatus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-736) · [LMX adapter: net.lm2:29959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29959)


<a id="method-capi_9c0abddd63d2f0e4"></a>
## `MQTT_Connect`

@[declare_mqtt_connect]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |
| `pConnectInfo` | `const: @MQTTConnectInfo_t` | [in] MQTT CONNECT packet information. |
| `pWillInfo` | `const: @MQTTPublishInfo_t` | [in] Last Will and Testament. Pass NULL if Last Will and Testament is not used. |
| `timeoutMs` | `uint32_t` | [in] Maximum time in milliseconds to wait for a CONNACK packet. A zero timeout makes use of the retries for receiving CONNACK as configured with #MQTT_MAX_CONNACK_RECEIVE_RETRY_COUNT. |
| `pSessionPresent` | `@native_bool` | [out] This value will be set to true if a previous session was present; otherwise it will be set to false. It is only relevant if not establishing a clean session. |
| `pPropertyBuilder` | `@MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |
| `pWillPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Will Properties to be sent in the outgoing packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Connect ( MQTTContext_t * pContext , const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , uint32_t timeoutMs , bool * pSessionPresent , MQTTPropBuilder_t * pPropertyBuilder , const MQTTPropBuilder_t * pWillPropertyBuilder )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Connect`](../net.lm2#L28483):**

```lm2
net\mqtt\coremqtt\MQTT_Connect(input_pContext input_pConnectInfo input_pWillInfo input_timeoutMs input_pSessionPresent input_pPropertyBuilder input_pWillPropertyBuilder)
```

**C implementation:** [core_mqtt.c:4426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4426)

Source: [core_mqtt.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-897) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462) · [core_mqtt.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-898) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462) · [core_mqtt.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-759) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462) · [core_mqtt.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-758) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462) · [core_mqtt.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-765) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462) · [core_mqtt.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-767) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462) · [core_mqtt.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-760) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462) · [core_mqtt.h:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-766) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462) · [core_mqtt.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-762) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:898 (coremqtt: MQTT_Connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-898) · [LMX adapter: net.lm2:28462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462)


<a id="method-capi_9364256606c4f124"></a>
## `MQTT_DeserializeAck`

@[declare_mqtt_deserializeack]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIncomingPacket` | `const: @MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t containing the buffer. |
| `pPacketId` | `@uint16_t` | [out] The packet ID obtained from the buffer. |
| `pReasonCode` | `@MQTTReasonCodeInfo_t` | [out] Struct to store reason code(s) from the acknowledgment packet. Contains the success/failure status of the corresponding request. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] Struct to store the deserialized acknowledgment properties. Will contain any MQTT v5.0 properties included in the ack packet. |
| `pConnectProperties` | `const: @MQTTConnectionProperties_t` | [in] Struct to store the deserialized connect/connack properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeAck ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTReasonCodeInfo_t * pReasonCode , MQTTPropBuilder_t * pPropBuffer , const MQTTConnectionProperties_t * pConnectProperties )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_DeserializeAck`](../net.lm2#L29134):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeAck(input_pIncomingPacket input_pPacketId input_pReasonCode input_pPropBuffer input_pConnectProperties)
```

**C implementation:** [core_mqtt_serializer.c:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4747)

Source: [core_mqtt_serializer.h:1837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1837) · [LMX adapter: net.lm2:29117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117) · [core_mqtt_serializer.h:1838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1838) · [LMX adapter: net.lm2:29117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117) · [core_mqtt_serializer.h:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1803) · [LMX adapter: net.lm2:29117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117) · [core_mqtt_serializer.h:1797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1797) · [LMX adapter: net.lm2:29117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117) · [core_mqtt_serializer.h:1798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1798) · [LMX adapter: net.lm2:29117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117) · [core_mqtt_serializer.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1801) · [LMX adapter: net.lm2:29117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117) · [core_mqtt_serializer.h:1799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1799) · [LMX adapter: net.lm2:29117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1838 (coremqtt: MQTT_DeserializeAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1838) · [LMX adapter: net.lm2:29117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117)


<a id="method-capi_c2e44f110d6ae810"></a>
## `MQTT_DeserializeConnAck`

@[declare_mqtt_deserializeconnack]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIncomingPacket` | `const: @MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t containing the buffer. |
| `pSessionPresent` | `@native_bool` | [out] Boolean flag from a CONNACK indicating present session. |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] Struct to store the deserialized acknowledgment properties. Will contain any MQTT v5.0 properties included in the ack packet. |
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [in,out] Struct to store the deserialized connect/connack properties. This parameter cannot be NULL. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeConnAck ( const MQTTPacketInfo_t * pIncomingPacket , bool * pSessionPresent , MQTTPropBuilder_t * pPropBuffer , MQTTConnectionProperties_t * pConnectProperties )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_DeserializeConnAck`](../net.lm2#L29058):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeConnAck(input_pIncomingPacket input_pSessionPresent input_pPropBuffer input_pConnectProperties)
```

**C implementation:** [core_mqtt_serializer.c:4677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4677)

Source: [core_mqtt_serializer.h:1857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1857) · [LMX adapter: net.lm2:29044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044) · [core_mqtt_serializer.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1858) · [LMX adapter: net.lm2:29044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044) · [core_mqtt_serializer.h:1852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1852) · [LMX adapter: net.lm2:29044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044) · [core_mqtt_serializer.h:1848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1848) · [LMX adapter: net.lm2:29044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044) · [core_mqtt_serializer.h:1850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1850) · [LMX adapter: net.lm2:29044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044) · [core_mqtt_serializer.h:1849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1849) · [LMX adapter: net.lm2:29044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1858 (coremqtt: MQTT_DeserializeConnAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1858) · [LMX adapter: net.lm2:29044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044)


<a id="method-capi_bd30f87c1b39ba8a"></a>
## `MQTT_DeserializeDisconnect`

@[declare_mqtt_deserializedisconnect]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPacket` | `const: @MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t containing the buffer. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size allowed by the client. |
| `pDisconnectInfo` | `@MQTTReasonCodeInfo_t` | [out] Struct containing disconnect reason code |
| `pPropBuffer` | `@MQTTPropBuilder_t` | [out] MQTTPropBuilder_t to store the deserialized properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializeDisconnect ( const MQTTPacketInfo_t * pPacket , uint32_t maxPacketSize , MQTTReasonCodeInfo_t * pDisconnectInfo , MQTTPropBuilder_t * pPropBuffer )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_DeserializeDisconnect`](../net.lm2#L29151):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializeDisconnect(input_pPacket input_maxPacketSize input_pDisconnectInfo input_pPropBuffer)
```

**C implementation:** [core_mqtt_serializer.c:5952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5952)

Source: [core_mqtt_serializer.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3208) · [LMX adapter: net.lm2:29139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139) · [core_mqtt_serializer.h:3209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3209) · [LMX adapter: net.lm2:29139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139) · [core_mqtt_serializer.h:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3175) · [LMX adapter: net.lm2:29139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139) · [core_mqtt_serializer.h:3176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3176) · [LMX adapter: net.lm2:29139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139) · [core_mqtt_serializer.h:3174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3174) · [LMX adapter: net.lm2:29139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139) · [core_mqtt_serializer.h:3177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3177) · [LMX adapter: net.lm2:29139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3209 (coremqtt: MQTT_DeserializeDisconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3209) · [LMX adapter: net.lm2:29139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139)


<a id="method-capi_69ffa011f7f90bc5"></a>
## `MQTT_DeserializePublish`

@[declare_mqtt_deserializepublish]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIncomingPacket` | `const: @MQTTPacketInfo_t` | [in] #MQTTPacketInfo_t containing the buffer. |
| `pPacketId` | `@uint16_t` | [out] The packet ID obtained from the buffer. |
| `pPublishInfo` | `@MQTTPublishInfo_t` | [out] Struct containing information about the publish. |
| `propBuffer` | `@MQTTPropBuilder_t` | [in] Buffer to hold the properties. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size. |
| `topicAliasMax` | `uint16_t` | [in] Maximum topic alias specified in the CONNECT packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_DeserializePublish ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTPublishInfo_t * pPublishInfo , MQTTPropBuilder_t * propBuffer , uint32_t maxPacketSize , uint16_t topicAliasMax )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_DeserializePublish`](../net.lm2#L29112):**

```lm2
net\mqtt\coremqtt\MQTT_DeserializePublish(input_pIncomingPacket input_pPacketId input_pPublishInfo input_propBuffer input_maxPacketSize input_topicAliasMax)
```

**C implementation:** [core_mqtt_serializer.c:4625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4625)

Source: [core_mqtt_serializer.h:1785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1785) · [LMX adapter: net.lm2:29096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096) · [core_mqtt_serializer.h:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1786) · [LMX adapter: net.lm2:29096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096) · [core_mqtt_serializer.h:1725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1725) · [LMX adapter: net.lm2:29096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096) · [core_mqtt_serializer.h:1721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1721) · [LMX adapter: net.lm2:29096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096) · [core_mqtt_serializer.h:1722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1722) · [LMX adapter: net.lm2:29096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096) · [core_mqtt_serializer.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1723) · [LMX adapter: net.lm2:29096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096) · [core_mqtt_serializer.h:1724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1724) · [LMX adapter: net.lm2:29096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096) · [core_mqtt_serializer.h:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1726) · [LMX adapter: net.lm2:29096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1786 (coremqtt: MQTT_DeserializePublish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1786) · [LMX adapter: net.lm2:29096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096)


<a id="method-capi_8afa7f80f26697ca"></a>
## `MQTT_Disconnect`

@[declare_mqtt_disconnect]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized and connected MQTT context. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |
| `pReasonCode` | `const: @MQTTSuccessFailReasonCode_t` | [in] Optional reason code to be sent in the DISCONNECT packet. If NULL, then no reason code is sent. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Disconnect ( MQTTContext_t * pContext , const MQTTPropBuilder_t * pPropertyBuilder , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Disconnect`](../net.lm2#L28499):**

```lm2
net\mqtt\coremqtt\MQTT_Disconnect(input_pContext input_pPropertyBuilder input_pReasonCode)
```

**C implementation:** [core_mqtt.c:5060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5060)

Source: [core_mqtt.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1222) · [LMX adapter: net.lm2:28488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28488) · [core_mqtt.h:1223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1223) · [LMX adapter: net.lm2:28488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28488) · [core_mqtt.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1179) · [LMX adapter: net.lm2:28488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28488) · [core_mqtt.h:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1180) · [LMX adapter: net.lm2:28488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28488) · [core_mqtt.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1181) · [LMX adapter: net.lm2:28488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28488)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1223 (coremqtt: MQTT_Disconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1223) · [LMX adapter: net.lm2:28488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28488)


<a id="method-capi_9a52b004f97be573"></a>
## `MQTT_GetAckPacketSize`

@[declare_mqtt_getackpacketsize]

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

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetAckPacketSize`](../net.lm2#L29853):**

```lm2
net\mqtt\coremqtt\MQTT_GetAckPacketSize(input_pRemainingLength input_pPacketSize input_maxPacketSize input_ackPropertyLength)
```

**C implementation:** [core_mqtt_serializer.c:5808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5808)

Source: [core_mqtt_serializer.h:3147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3147) · [LMX adapter: net.lm2:29842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842) · [core_mqtt_serializer.h:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3148) · [LMX adapter: net.lm2:29842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842) · [core_mqtt_serializer.h:3118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3118) · [LMX adapter: net.lm2:29842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842) · [core_mqtt_serializer.h:3117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3117) · [LMX adapter: net.lm2:29842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842) · [core_mqtt_serializer.h:3116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3116) · [LMX adapter: net.lm2:29842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842) · [core_mqtt_serializer.h:3115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3115) · [LMX adapter: net.lm2:29842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3148 (coremqtt: MQTT_GetAckPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3148) · [LMX adapter: net.lm2:29842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842)


<a id="method-capi_268ae07e5f160dd7"></a>
## `MQTT_GetBytesInMQTTVec`

@[declare_mqtt_getbytesinmqttvec]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pVec` | `const: @MQTTVec_t` | [in] The #MQTTVec pointer given as input to the user defined #MQTTStorePacketForRetransmit callback function. Must not be NULL. |
| `pOutput` | `@size_t` | [out] The number of bytes in the vector. This value is invalid if the status is not #MQTTSuccess. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetBytesInMQTTVec ( const MQTTVec_t * pVec , size_t * pOutput )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetBytesInMQTTVec`](../net.lm2#L29837):**

```lm2
net\mqtt\coremqtt\MQTT_GetBytesInMQTTVec(input_pVec input_pOutput)
```

**C implementation:** [core_mqtt.c:5551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5551)

Source: [core_mqtt.h:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1650) · [LMX adapter: net.lm2:29827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29827) · [core_mqtt.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1651) · [LMX adapter: net.lm2:29827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29827) · [core_mqtt.h:1643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1643) · [LMX adapter: net.lm2:29827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29827) · [core_mqtt.h:1641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1641) · [LMX adapter: net.lm2:29827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29827)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1651 (coremqtt: MQTT_GetBytesInMQTTVec)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1651) · [LMX adapter: net.lm2:29827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29827)


<a id="method-capi_1c723857b704eeea"></a>
## `MQTT_GetConnectPacketSize`

@[declare_mqtt_getconnectpacketsize]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pConnectInfo` | `const: @MQTTConnectInfo_t` | [in] MQTT CONNECT packet parameters. |
| `pWillInfo` | `const: @MQTTPublishInfo_t` | [in] Last Will and Testament. Pass NULL if not used. |
| `pConnectProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT CONNECT properties builder. Pass NULL if not used. |
| `pWillProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT Will properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT CONNECT packet. |
| `pPacketSize` | `@uint32_t` | [out] The total size of the MQTT CONNECT packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetConnectPacketSize ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetConnectPacketSize`](../net.lm2#L28894):**

```lm2
net\mqtt\coremqtt\MQTT_GetConnectPacketSize(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_pRemainingLength input_pPacketSize)
```

**C implementation:** [core_mqtt_serializer.c:3124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3124)

Source: [core_mqtt_serializer.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-860) · [LMX adapter: net.lm2:28880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880) · [core_mqtt_serializer.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-861) · [LMX adapter: net.lm2:28880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880) · [core_mqtt_serializer.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-812) · [LMX adapter: net.lm2:28880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880) · [core_mqtt_serializer.h:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-814) · [LMX adapter: net.lm2:28880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880) · [core_mqtt_serializer.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-817) · [LMX adapter: net.lm2:28880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880) · [core_mqtt_serializer.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-816) · [LMX adapter: net.lm2:28880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880) · [core_mqtt_serializer.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-813) · [LMX adapter: net.lm2:28880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880) · [core_mqtt_serializer.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-815) · [LMX adapter: net.lm2:28880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:861 (coremqtt: MQTT_GetConnectPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-861) · [LMX adapter: net.lm2:28880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880)


<a id="method-capi_1c3e6a9551739f29"></a>
## `MQTT_GetDisconnectPacketSize`

@[declare_mqtt_getdisconnectpacketsize]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDisconnectProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT DISCONNECT properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT DISCONNECT packet. |
| `pPacketSize` | `@uint32_t` | [out] The size of the MQTT DISCONNECT packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size allowed by the server. |
| `pReasonCode` | `const: @MQTTSuccessFailReasonCode_t` | [in] The reason code for the disconnect. Pass NULL if not used - only valid if the properties are NULL too. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetDisconnectPacketSize ( const MQTTPropBuilder_t * pDisconnectProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetDisconnectPacketSize`](../net.lm2#L29642):**

```lm2
net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(input_pDisconnectProperties input_pRemainingLength input_pPacketSize input_maxPacketSize input_pReasonCode)
```

<a id="worked-capi_1c3e6a9551739f29"></a>
**LMX example · `MQTT_GetDisconnectPacketSize`**

Call `MQTT_GetDisconnectPacketSize` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(pDisconnectProperties pRemainingLength pPacketSize maxPacketSize pReasonCode)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt_serializer.c:4365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4365)

Source: [core_mqtt_serializer.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1579) · [LMX adapter: net.lm2:29627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627) · [core_mqtt_serializer.h:1580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1580) · [LMX adapter: net.lm2:29627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627) · [core_mqtt_serializer.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1549) · [LMX adapter: net.lm2:29627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627) · [core_mqtt_serializer.h:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1545) · [LMX adapter: net.lm2:29627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627) · [core_mqtt_serializer.h:1548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1548) · [LMX adapter: net.lm2:29627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627) · [core_mqtt_serializer.h:1550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1550) · [LMX adapter: net.lm2:29627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627) · [core_mqtt_serializer.h:1547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1547) · [LMX adapter: net.lm2:29627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1580 (coremqtt: MQTT_GetDisconnectPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1580) · [LMX adapter: net.lm2:29627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627)


<a id="method-capi_507192d317d912c5"></a>
## `MQTT_GetIncomingPacketTypeAndLength`

@[declare_mqtt_getincomingpackettypeandlength]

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

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetIncomingPacketTypeAndLength`](../net.lm2#L28357):**

```lm2
net\mqtt\coremqtt\MQTT_GetIncomingPacketTypeAndLength(input_readFunc input_pNetworkContext input_pIncomingPacket)
```

**C implementation:** [core_mqtt_serializer.c:4859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4859)

Source: [core_mqtt_serializer.h:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1924) · [LMX adapter: net.lm2:28346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28346) · [core_mqtt_serializer.h:1925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1925) · [LMX adapter: net.lm2:28346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28346) · [core_mqtt_serializer.h:1873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1873) · [LMX adapter: net.lm2:28346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28346) · [core_mqtt_serializer.h:1872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1872) · [LMX adapter: net.lm2:28346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28346) · [core_mqtt_serializer.h:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1871) · [LMX adapter: net.lm2:28346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28346)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1925 (coremqtt: MQTT_GetIncomingPacketTypeAndLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1925) · [LMX adapter: net.lm2:28346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28346)


<a id="method-capi_b1fbea9814f0582d"></a>
## `MQTT_GetNextPropertyType`

Get the property type at the current index in the property builder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Property builder containing the properties. |
| `currentIndex` | `const: @size_t` | [in] Current index in the property builder buffer. |
| `property` | `@uint8_t` | [out] Pointer to store the property type identifier. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetNextPropertyType ( const MQTTPropBuilder_t * pPropertyBuilder , const size_t * currentIndex , uint8_t * property )
```

**Result:** #MQTTSuccess if property type is retrieved and valid;
#MQTTBadParameter if invalid parameters are passed, index is out of bounds,
or the property type is not recognized.

**Call shape [`MQTT_GetNextPropertyType`](../net.lm2#L29168):**

```lm2
net\mqtt\coremqtt\MQTT_GetNextPropertyType(input_pPropertyBuilder input_currentIndex input_property)
```

<details>
<summary>Details from the library documentation</summary>

This function retrieves the property identifier byte at the specified index
and validates that it is a recognized MQTT v5 property type. The index is
not advanced by this function - use the appropriate MQTTPropGet_* function
to retrieve the property value and advance the index.

warning: When iterating through properties in a loop, every property returned
by this function MUST be consumed by either calling the corresponding
MQTTPropGet_* function or #MQTT_SkipNextProperty. Failing to do so will leave
the index unchanged, causing an infinite loop.

</details>

**C implementation:** [core_mqtt_prop_deserializer.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-386)

Source: [core_mqtt_serializer.h:2520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2520) · [LMX adapter: net.lm2:29156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29156) · [core_mqtt_serializer.h:2541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2541) · [LMX adapter: net.lm2:29156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29156)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2541 (coremqtt: MQTT_GetNextPropertyType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2541) · [LMX adapter: net.lm2:29156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29156)


<a id="method-capi_587391547ed397fb"></a>
## `MQTT_GetPacketId`

@[declare_mqtt_getpacketid]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |

**LMX result type:** `uint16_t`.

```c
uint16_t MQTT_GetPacketId ( MQTTContext_t * pContext )
```

**Native result:** `uint16_t`.

**Call shape [`MQTT_GetPacketId`](../net.lm2#L29954):**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketId(input_pContext)
```

**C implementation:** [core_mqtt.c:5193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5193)

Source: [core_mqtt.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1379) · [LMX adapter: net.lm2:29948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29948) · [core_mqtt.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1380) · [LMX adapter: net.lm2:29948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29948) · [core_mqtt.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1375) · [LMX adapter: net.lm2:29948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29948)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1380 (coremqtt: MQTT_GetPacketId)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1380) · [LMX adapter: net.lm2:29948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29948)


<a id="method-capi_7f8485c0a53372a9"></a>
## `MQTT_GetPacketTypeString`

Get a human-readable string representation of an MQTT packet type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packetType` | `uint8_t` | [in] The MQTT packet type byte to convert. |

**LMX result type:** `const: @char`.

```c
const char * MQTT_GetPacketTypeString ( uint8_t packetType )
```

**Result:** A pointer to a constant string containing the packet type name.
Returns "UNKNOWN" if the packet type is not recognized.

**Upstream example:**

```c
uint8_t packetType = MQTT_PACKET_TYPE_PUBLISH;
const char * packetName = MQTT_GetPacketTypeString( packetType );
printf( "Received packet: %s\n", packetName ); // Prints "Received packet: PUBLISH"
```

**Call shape [`MQTT_GetPacketTypeString`](../net.lm2#L30026):**

```lm2
net\mqtt\coremqtt\MQTT_GetPacketTypeString(input_packetType)
```

<details>
<summary>Details from the library documentation</summary>

This function converts an MQTT packet type byte into a corresponding
string representation for debugging and logging purposes.

note: The returned string is statically allocated and should not be freed.
note: For PUBLISH packets, the function masks the lower 4 bits (flags) and
returns "PUBLISH" regardless of the QoS, DUP, or RETAIN flag values.

Example

</details>

**C implementation:** [core_mqtt.c:5610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5610)

Source: [core_mqtt.h:1669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1669) · [LMX adapter: net.lm2:30018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30018) · [core_mqtt.h:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1691) · [LMX adapter: net.lm2:30018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30018)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1691 (coremqtt: MQTT_GetPacketTypeString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1691) · [LMX adapter: net.lm2:30018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30018)


<a id="method-capi_f145150c079a04d4"></a>
## `MQTT_GetPingreqPacketSize`

@[declare_mqtt_getpingreqpacketsize]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPacketSize` | `@uint32_t` | [out] The size of the MQTT PINGREQ packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetPingreqPacketSize ( uint32_t * pPacketSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetPingreqPacketSize`](../net.lm2#L30013):**

```lm2
net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(input_pPacketSize)
```

<a id="worked-capi_f145150c079a04d4"></a>
**LMX example · `MQTT_GetPingreqPacketSize`**

Call `MQTT_GetPingreqPacketSize` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(pPacketSize)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt_serializer.c:4562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4562)

Source: [core_mqtt_serializer.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1672) · [LMX adapter: net.lm2:30007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30007) · [core_mqtt_serializer.h:1673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1673) · [LMX adapter: net.lm2:30007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30007) · [core_mqtt_serializer.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1651) · [LMX adapter: net.lm2:30007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30007)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1673 (coremqtt: MQTT_GetPingreqPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1673) · [LMX adapter: net.lm2:30007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30007)


<a id="method-capi_61316868c9086e7e"></a>
## `MQTT_GetPublishPacketSize`

@[declare_mqtt_getpublishpacketsize]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `pPublishProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT PUBLISH properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT PUBLISH packet. |
| `pPacketSize` | `@uint32_t` | [out] The total size of the MQTT PUBLISH packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size allowed by the server. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetPublishPacketSize ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetPublishPacketSize`](../net.lm2#L29660):**

```lm2
net\mqtt\coremqtt\MQTT_GetPublishPacketSize(input_pPublishInfo input_pPublishProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

<a id="worked-capi_61316868c9086e7e"></a>
**LMX example · `MQTT_GetPublishPacketSize`**

Call `MQTT_GetPublishPacketSize` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_GetPublishPacketSize(pPublishInfo pPublishProperties pRemainingLength pPacketSize maxPacketSize)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt_serializer.c:3921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3921)

Source: [core_mqtt_serializer.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1299) · [LMX adapter: net.lm2:29647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647) · [core_mqtt_serializer.h:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1300) · [LMX adapter: net.lm2:29647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647) · [core_mqtt_serializer.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1254) · [LMX adapter: net.lm2:29647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647) · [core_mqtt_serializer.h:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1253) · [LMX adapter: net.lm2:29647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647) · [core_mqtt_serializer.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1250) · [LMX adapter: net.lm2:29647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647) · [core_mqtt_serializer.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1251) · [LMX adapter: net.lm2:29647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647) · [core_mqtt_serializer.h:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1252) · [LMX adapter: net.lm2:29647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1300 (coremqtt: MQTT_GetPublishPacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1300) · [LMX adapter: net.lm2:29647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647)


<a id="method-capi_3871823bbc064420"></a>
## `MQTT_GetSubAckStatusCodes`

@[declare_mqtt_getsubackstatuscodes]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubackPacket` | `const: @MQTTPacketInfo_t` | [in] The SUBACK packet whose payload is to be parsed. |
| `pPayloadStart` | `@@uint8_t` | [out] This is populated with the starting address of the payload (or return codes for topic filters) in the SUBACK packet. |
| `pPayloadSize` | `@size_t` | [out] This is populated with the size of the payload in the SUBACK packet. It represents the number of topic filters whose SUBACK status is present in the packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetSubAckStatusCodes ( const MQTTPacketInfo_t * pSubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetSubAckStatusCodes`](../net.lm2#L29075):**

```lm2
net\mqtt\coremqtt\MQTT_GetSubAckStatusCodes(input_pSubackPacket input_pPayloadStart input_pPayloadSize)
```

**C implementation:** [core_mqtt.c:5301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5301)

Source: [core_mqtt.h:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1544) · [LMX adapter: net.lm2:29063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29063) · [core_mqtt.h:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1545) · [LMX adapter: net.lm2:29063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29063) · [core_mqtt.h:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1467) · [LMX adapter: net.lm2:29063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29063) · [core_mqtt.h:1465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1465) · [LMX adapter: net.lm2:29063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29063) · [core_mqtt.h:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1464) · [LMX adapter: net.lm2:29063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29063)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1545 (coremqtt: MQTT_GetSubAckStatusCodes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1545) · [LMX adapter: net.lm2:29063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29063)


<a id="method-capi_9a79bd3e8d2cd692"></a>
## `MQTT_GetSubscribePacketSize`

@[declare_mqtt_getsubscribepacketsize]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] List of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `pSubscribeProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT SUBSCRIBE properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT SUBSCRIBE packet. |
| `pPacketSize` | `@uint32_t` | [out] The total size of the MQTT SUBSCRIBE packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetSubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetSubscribePacketSize`](../net.lm2#L29802):**

```lm2
net\mqtt\coremqtt\MQTT_GetSubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

**C implementation:** [core_mqtt_serializer.c:3537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3537)

Source: [core_mqtt_serializer.h:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1006) · [LMX adapter: net.lm2:29786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786) · [core_mqtt_serializer.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1007) · [LMX adapter: net.lm2:29786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786) · [core_mqtt_serializer.h:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-958) · [LMX adapter: net.lm2:29786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786) · [core_mqtt_serializer.h:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-957) · [LMX adapter: net.lm2:29786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786) · [core_mqtt_serializer.h:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-956) · [LMX adapter: net.lm2:29786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786) · [core_mqtt_serializer.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-955) · [LMX adapter: net.lm2:29786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786) · [core_mqtt_serializer.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-953) · [LMX adapter: net.lm2:29786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786) · [core_mqtt_serializer.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-954) · [LMX adapter: net.lm2:29786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1007 (coremqtt: MQTT_GetSubscribePacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1007) · [LMX adapter: net.lm2:29786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786)


<a id="method-capi_f53d371c4c9ebf5d"></a>
## `MQTT_GetUnsubAckStatusCodes`

@[declare_mqtt_getunsubackstatuscodes]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pUnsubackPacket` | `const: @MQTTPacketInfo_t` | [in] The UNSUBACK packet whose payload is to be parsed. |
| `pPayloadStart` | `@@uint8_t` | [out] This is populated with the starting address of the payload (reason codes for topic filters) in the UNSUBACK packet. |
| `pPayloadSize` | `@size_t` | [out] This is populated with the size of the payload in the UNSUBACK packet. It represents the number of topic filters whose UNSUBACK status is present in the packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetUnsubAckStatusCodes ( const MQTTPacketInfo_t * pUnsubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetUnsubAckStatusCodes`](../net.lm2#L29091):**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubAckStatusCodes(input_pUnsubackPacket input_pPayloadStart input_pPayloadSize)
```

**C implementation:** [core_mqtt.c:5392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5392)

Source: [core_mqtt.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1620) · [LMX adapter: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29079) · [core_mqtt.h:1621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1621) · [LMX adapter: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29079) · [core_mqtt.h:1575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1575) · [LMX adapter: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29079) · [core_mqtt.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1573) · [LMX adapter: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29079) · [core_mqtt.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1572) · [LMX adapter: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29079)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1621 (coremqtt: MQTT_GetUnsubAckStatusCodes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1621) · [LMX adapter: net.lm2:29079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29079)


<a id="method-capi_a7215df37926e9d2"></a>
## `MQTT_GetUnsubscribePacketSize`

@[declare_mqtt_getunsubscribepacketsize]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] List of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `pUnsubscribeProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT UNSUBSCRIBE properties builder. Pass NULL if not used. |
| `pRemainingLength` | `@uint32_t` | [out] The Remaining Length of the MQTT UNSUBSCRIBE packet. |
| `pPacketSize` | `@uint32_t` | [out] The total size of the MQTT UNSUBSCRIBE packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_GetUnsubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_GetUnsubscribePacketSize`](../net.lm2#L29822):**

```lm2
net\mqtt\coremqtt\MQTT_GetUnsubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
```

**C implementation:** [core_mqtt_serializer.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3728)

Source: [core_mqtt_serializer.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1146) · [LMX adapter: net.lm2:29806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806) · [core_mqtt_serializer.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1147) · [LMX adapter: net.lm2:29806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806) · [core_mqtt_serializer.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1107) · [LMX adapter: net.lm2:29806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806) · [core_mqtt_serializer.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1106) · [LMX adapter: net.lm2:29806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806) · [core_mqtt_serializer.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1105) · [LMX adapter: net.lm2:29806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806) · [core_mqtt_serializer.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1102) · [LMX adapter: net.lm2:29806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806) · [core_mqtt_serializer.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1104) · [LMX adapter: net.lm2:29806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806) · [core_mqtt_serializer.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1103) · [LMX adapter: net.lm2:29806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1147 (coremqtt: MQTT_GetUnsubscribePacketSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1147) · [LMX adapter: net.lm2:29806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806)


<a id="method-capi_9490d2c3e51fdb36"></a>
## `MQTT_Init`

@[declare_mqtt_init]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] The context to initialize. |
| `pTransportInterface` | `const: @TransportInterface_t` | [in] The transport interface to use with the context. |
| `getTimeFunction` | `MQTTGetCurrentTimeFunc_t` | [in] The time utility function which can return the amount of time (in milliseconds) elapsed since a given epoch. This function will be used to ensure that timeouts in the API calls are met and keep-alive messages are sent on time. |
| `userCallback` | `MQTTEventCallback_t` | [in] The user callback to use with the context to notify about incoming packet events. |
| `pNetworkBuffer` | `const: @MQTTFixedBuffer_t` | [in] Network buffer provided for the context. This buffer will be used to receive incoming messages from the broker. This buffer must remain valid and in scope for the entire lifetime of the `pContext` and must not be used by another context and/or application. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Init ( MQTTContext_t * pContext , const TransportInterface_t * pTransportInterface , MQTTGetCurrentTimeFunc_t getTimeFunction , MQTTEventCallback_t userCallback , const MQTTFixedBuffer_t * pNetworkBuffer )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Init`](../net.lm2#L28569):**

```lm2
net\mqtt\coremqtt\MQTT_Init(input_pContext input_pTransportInterface input_getTimeFunction input_userCallback input_pNetworkBuffer)
```

**C implementation:** [core_mqtt.c:4179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4179)

Source: [core_mqtt.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-532) · [LMX adapter: net.lm2:28550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550) · [core_mqtt.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-533) · [LMX adapter: net.lm2:28550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550) · [core_mqtt.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-470) · [LMX adapter: net.lm2:28550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550) · [core_mqtt.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-468) · [LMX adapter: net.lm2:28550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550) · [core_mqtt.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-475) · [LMX adapter: net.lm2:28550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550) · [core_mqtt.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-469) · [LMX adapter: net.lm2:28550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550) · [core_mqtt.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-473) · [LMX adapter: net.lm2:28550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:533 (coremqtt: MQTT_Init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-533) · [LMX adapter: net.lm2:28550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550)


<a id="method-capi_113d7732d9142bd0"></a>
## `MQTT_InitConnect`

@[declare_mqtt_initconnect]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [in] The connect properties to initialize. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_InitConnect ( MQTTConnectionProperties_t * pConnectProperties )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_InitConnect`](../net.lm2#L29921):**

```lm2
net\mqtt\coremqtt\MQTT_InitConnect(input_pConnectProperties)
```

<a id="worked-capi_113d7732d9142bd0"></a>
**LMX example · `MQTT_InitConnect`**

Call `MQTT_InitConnect` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_InitConnect(pConnectProperties)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt_serializer.c:5011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5011)

Source: [core_mqtt_serializer.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1981) · [LMX adapter: net.lm2:29915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29915) · [core_mqtt_serializer.h:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1982) · [LMX adapter: net.lm2:29915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29915) · [core_mqtt_serializer.h:1975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1975) · [LMX adapter: net.lm2:29915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29915)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1982 (coremqtt: MQTT_InitConnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1982) · [LMX adapter: net.lm2:29915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29915)


<a id="method-capi_415dc71e34f909ca"></a>
## `MQTT_InitRetransmits`

@[declare_mqtt_initretransmits]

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

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_InitRetransmits`](../net.lm2#L28429):**

```lm2
net\mqtt\coremqtt\MQTT_InitRetransmits(input_pContext input_storeFunction input_retrieveFunction input_clearFunction)
```

**C implementation:** [core_mqtt.c:4313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4313)

Source: [core_mqtt.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-718) · [LMX adapter: net.lm2:28415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415) · [core_mqtt.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-719) · [LMX adapter: net.lm2:28415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415) · [core_mqtt.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-637) · [LMX adapter: net.lm2:28415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415) · [core_mqtt.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-634) · [LMX adapter: net.lm2:28415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415) · [core_mqtt.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-636) · [LMX adapter: net.lm2:28415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415) · [core_mqtt.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-635) · [LMX adapter: net.lm2:28415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:719 (coremqtt: MQTT_InitRetransmits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-719) · [LMX adapter: net.lm2:28415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415)


<a id="method-capi_0121c0739081b371"></a>
## `MQTT_InitStatefulQoS`

@[declare_mqtt_initstatefulqos]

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

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_InitStatefulQoS`](../net.lm2#L28457):**

```lm2
net\mqtt\coremqtt\MQTT_InitStatefulQoS(input_pContext input_pOutgoingPublishRecords input_outgoingPublishCount input_pIncomingPublishRecords input_incomingPublishCount input_pAckPropsBuf input_ackPropsBufLength)
```

**C implementation:** [core_mqtt.c:4242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4242)

Source: [core_mqtt.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-619) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434) · [core_mqtt.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-620) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434) · [core_mqtt.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-555) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434) · [core_mqtt.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-552) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434) · [core_mqtt.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-548) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434) · [core_mqtt.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-554) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434) · [core_mqtt.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-545) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434) · [core_mqtt.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-550) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434) · [core_mqtt.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-546) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:620 (coremqtt: MQTT_InitStatefulQoS)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-620) · [LMX adapter: net.lm2:28434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434)


<a id="method-capi_629031c47f1f59fa"></a>
## `MQTT_MatchTopic`

A utility function that determines whether the passed topic filter and topic name match according to the MQTT 5.0 protocol specification.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pTopicName` | `const: @char` | [in] The topic name to check. |
| `topicNameLength` | `const: size_t` | [in] Length of the topic name. |
| `pTopicFilter` | `const: @char` | [in] The topic filter to check. |
| `topicFilterLength` | `const: size_t` | [in] Length of topic filter. |
| `pIsMatch` | `@native_bool` | [out] If the match is performed without any error, that is if the return value is MQTTSuccess, then and only then the value in this parameter is valid and updated. In such a case, if the topic filter and the topic name match, then this value is set to true; otherwise if there is no match then it is set to false. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_MatchTopic ( const char * pTopicName , const size_t topicNameLength , const char * pTopicFilter , const size_t topicFilterLength , bool * pIsMatch )
```

**Result:** Returns one of the following:
- #MQTTBadParameter, if any of the input parameters is invalid.
- #MQTTSuccess, if the matching operation was performed.

Example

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

**Call shape [`MQTT_MatchTopic`](../net.lm2#L28382):**

```lm2
net\mqtt\coremqtt\MQTT_MatchTopic(input_pTopicName input_topicNameLength input_pTopicFilter input_topicFilterLength input_pIsMatch)
```

<details>
<summary>Details from the library documentation</summary>

note: The API assumes that the passed topic name is valid to meet the
requirements of the MQTT 5.0 specification. Invalid topic names (for example,
containing wildcard characters) should not be passed to the function.
Also, the API checks validity of topic filter for wildcard characters ONLY if
the passed topic name and topic filter do not have an exact string match.

note: As MQTT 5.0 section 4.7.1 specifies, a topic level can be empty, and
the '#' wildcard also matches the parent level. For example, "sport/" matches
"sport/+" and "+/+", and "sport" matches "sport/#".

</details>

**C implementation:** [core_mqtt.c:5222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5222)

Source: [core_mqtt.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1383) · [LMX adapter: net.lm2:28362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28362) · [core_mqtt.h:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1431) · [LMX adapter: net.lm2:28362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28362)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1431 (coremqtt: MQTT_MatchTopic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1431) · [LMX adapter: net.lm2:28362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28362)

<a id="scenario-more_systems_mqtt_topic_filter"></a>
**Match MQTT subscription filters**

Compare home/kitchen/temp with subscription filters. A + matches one topic level and # matches the remaining path.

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

The filters home/+/temp and home/# match. home/+/humidity and a different root level do not.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mqtt_topic_filter.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mqtt_topic_filter.lm3&lang=en&ref=main#line-1)


<a id="method-capi_a331a14a130a92ab"></a>
## `MQTT_Ping`

@[declare_mqtt_ping]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized and connected MQTT context. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Ping ( MQTTContext_t * pContext )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Ping`](../net.lm2#L29932):**

```lm2
net\mqtt\coremqtt\MQTT_Ping(input_pContext)
```

**C implementation:** [core_mqtt.c:4904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4904)

Source: [core_mqtt.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1094) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926) · [core_mqtt.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1095) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926) · [core_mqtt.h:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1084) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1095 (coremqtt: MQTT_Ping)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1095) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)


<a id="method-capi_c7d4d4533a225913"></a>
## `MQTT_ProcessIncomingPacketTypeAndLength`

@[declare_mqtt_processincomingpackettypeandlength]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pBuffer` | `const: @uint8_t` | [in] The buffer holding the raw data to be processed |
| `pIndex` | `const: @size_t` | [in] Pointer to the index within the buffer to marking the end of raw data available. |
| `pIncomingPacket` | `@MQTTPacketInfo_t` | [out] Structure used to hold the fields of the incoming packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ProcessIncomingPacketTypeAndLength ( const uint8_t * pBuffer , const size_t * pIndex , MQTTPacketInfo_t * pIncomingPacket )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ProcessIncomingPacketTypeAndLength`](../net.lm2#L28397):**

```lm2
net\mqtt\coremqtt\MQTT_ProcessIncomingPacketTypeAndLength(input_pBuffer input_pIndex input_pIncomingPacket)
```

**C implementation:** [core_mqtt_serializer.c:4953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4953)

Source: [core_mqtt_serializer.h:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1948) · [LMX adapter: net.lm2:28387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28387) · [core_mqtt_serializer.h:1949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1949) · [LMX adapter: net.lm2:28387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28387) · [core_mqtt_serializer.h:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1937) · [LMX adapter: net.lm2:28387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28387) · [core_mqtt_serializer.h:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1940) · [LMX adapter: net.lm2:28387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28387) · [core_mqtt_serializer.h:1938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1938) · [LMX adapter: net.lm2:28387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28387)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1949 (coremqtt: MQTT_ProcessIncomingPacketTypeAndLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1949) · [LMX adapter: net.lm2:28387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28387)


<a id="method-capi_1a5922107cc84476"></a>
## `MQTT_ProcessLoop`

@[declare_mqtt_processloop]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized and connected MQTT context. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ProcessLoop ( MQTTContext_t * pContext )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ProcessLoop`](../net.lm2#L29938):**

```lm2
net\mqtt\coremqtt\MQTT_ProcessLoop(input_pContext)
```

**C implementation:** [core_mqtt.c:5140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5140)

Source: [core_mqtt.h:1293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1293) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926) · [core_mqtt.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1294) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926) · [core_mqtt.h:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1236) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1294 (coremqtt: MQTT_ProcessLoop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1294) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)


<a id="method-capi_e77f66c41ce981fa"></a>
## `MQTT_Publish`

@[declare_mqtt_publish]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Publish ( MQTTContext_t * pContext , const MQTTPublishInfo_t * pPublishInfo , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Publish`](../net.lm2#L28516):**

```lm2
net\mqtt\coremqtt\MQTT_Publish(input_pContext input_pPublishInfo input_packetId input_pPropertyBuilder)
```

**C implementation:** [core_mqtt.c:4731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4731)

Source: [core_mqtt.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1052) · [LMX adapter: net.lm2:28504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504) · [core_mqtt.h:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1053) · [LMX adapter: net.lm2:28504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504) · [core_mqtt.h:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-985) · [LMX adapter: net.lm2:28504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504) · [core_mqtt.h:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-988) · [LMX adapter: net.lm2:28504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504) · [core_mqtt.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-986) · [LMX adapter: net.lm2:28504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504) · [core_mqtt.h:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-987) · [LMX adapter: net.lm2:28504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1053 (coremqtt: MQTT_Publish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1053) · [LMX adapter: net.lm2:28504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504)


<a id="method-capi_c7ab69fbaf6e928b"></a>
## `MQTT_PublishToResend`

@[declare_mqtt_publishtoresend]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Initialized MQTT context. |
| `pCursor` | `@MQTTStateCursor_t` | [in,out] Index at which to start searching. |

**LMX result type:** `uint16_t`.

```c
uint16_t MQTT_PublishToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor )
```

**Native result:** `uint16_t`.

**Call shape [`MQTT_PublishToResend`](../net.lm2#L28927):**

```lm2
net\mqtt\coremqtt\MQTT_PublishToResend(input_pMqttContext input_pCursor)
```

**C implementation:** [core_mqtt_state.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1120)

Source: [core_mqtt_state.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-283) · [LMX adapter: net.lm2:28919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28919) · [core_mqtt_state.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-284) · [LMX adapter: net.lm2:28919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28919) · [core_mqtt_state.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-226) · [LMX adapter: net.lm2:28919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28919) · [core_mqtt_state.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-225) · [LMX adapter: net.lm2:28919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28919)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:284 (coremqtt: MQTT_PublishToResend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-284) · [LMX adapter: net.lm2:28919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28919)


<a id="method-capi_33f9218425ddcd0c"></a>
## `MQTT_PubrelToResend`

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Initialized MQTT context. |
| `pCursor` | `@MQTTStateCursor_t` | [in,out] Index at which to start searching. |
| `pState` | `@MQTTPublishState_t` | [out] State indicating that PUBREL packet need to be sent. |

**LMX result type:** `uint16_t`.

```c
uint16_t MQTT_PubrelToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor , MQTTPublishState_t * pState )
```

**Native result:** `uint16_t`.

**Call shape [`MQTT_PubrelToResend`](../net.lm2#L28942):**

```lm2
net\mqtt\coremqtt\MQTT_PubrelToResend(input_pMqttContext input_pCursor input_pState)
```

**C implementation:** [core_mqtt_state.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1084)

Source: [core_mqtt_state.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-208) · [LMX adapter: net.lm2:28932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28932) · [core_mqtt_state.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-212) · [LMX adapter: net.lm2:28932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28932) · [core_mqtt_state.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-204) · [LMX adapter: net.lm2:28932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28932) · [core_mqtt_state.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-203) · [LMX adapter: net.lm2:28932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28932) · [core_mqtt_state.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-205) · [LMX adapter: net.lm2:28932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:212 (coremqtt: MQTT_PubrelToResend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-212) · [LMX adapter: net.lm2:28932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28932)


<a id="method-capi_0d2932f6e9ac996c"></a>
## `MQTT_ReceiveLoop`

@[declare_mqtt_receiveloop]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized and connected MQTT context. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ReceiveLoop ( MQTTContext_t * pContext )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ReceiveLoop`](../net.lm2#L29944):**

```lm2
net\mqtt\coremqtt\MQTT_ReceiveLoop(input_pContext)
```

**C implementation:** [core_mqtt.c:5167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5167)

Source: [core_mqtt.h:1368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1368) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926) · [core_mqtt.h:1369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1369) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926) · [core_mqtt.h:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1305) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1369 (coremqtt: MQTT_ReceiveLoop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1369) · [LMX adapter: net.lm2:29926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)


<a id="method-capi_e79566c946346920"></a>
## `MQTT_RemoveStateRecord`

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] ID of the PUBLISH packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_RemoveStateRecord ( const MQTTContext_t * pMqttContext , uint16_t packetId )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_RemoveStateRecord`](../net.lm2#L28967):**

```lm2
net\mqtt\coremqtt\MQTT_RemoveStateRecord(input_pMqttContext input_packetId)
```

**C implementation:** [core_mqtt_state.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-954)

Source: [core_mqtt_state.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-139) · [LMX adapter: net.lm2:28959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28959) · [core_mqtt_state.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-143) · [LMX adapter: net.lm2:28959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28959) · [core_mqtt_state.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-133) · [LMX adapter: net.lm2:28959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28959) · [core_mqtt_state.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-134) · [LMX adapter: net.lm2:28959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28959)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:143 (coremqtt: MQTT_RemoveStateRecord)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-143) · [LMX adapter: net.lm2:28959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28959)


<a id="method-capi_25cd881128422a01"></a>
## `MQTT_ReserveState`

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] The ID of the publish packet. |
| `qos` | `MQTTQoS_t` | [in] 1 or 2. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ReserveState ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTQoS_t qos )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ReserveState`](../net.lm2#L29001):**

```lm2
net\mqtt\coremqtt\MQTT_ReserveState(input_pMqttContext input_packetId input_qos)
```

**C implementation:** [core_mqtt_state.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-822)

Source: [core_mqtt_state.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-77) · [LMX adapter: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28991) · [core_mqtt_state.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-81) · [LMX adapter: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28991) · [core_mqtt_state.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-70) · [LMX adapter: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28991) · [core_mqtt_state.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-71) · [LMX adapter: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28991) · [core_mqtt_state.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-72) · [LMX adapter: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28991)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:81 (coremqtt: MQTT_ReserveState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-81) · [LMX adapter: net.lm2:28991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28991)


<a id="method-capi_444d9d9c84ecc699"></a>
## `MQTT_SerializeAck`

@[declare_mqtt_serializeack]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |
| `packetType` | `uint8_t` | [in] Byte of the corresponding packet fixed header per the MQTT spec. |
| `packetId` | `uint16_t` | [in] Packet ID of the publish. |
| `pAckProperties` | `const: @MQTTPropBuilder_t` | [in] Optional properties to be added to the ACK packet. |
| `pReasonCode` | `const: @MQTTSuccessFailReasonCode_t` | [in] Optional reason code to be added to the ACK packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeAck ( const MQTTFixedBuffer_t * pFixedBuffer , uint8_t packetType , uint16_t packetId , const MQTTPropBuilder_t * pAckProperties , const MQTTSuccessFailReasonCode_t * pReasonCode )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeAck`](../net.lm2#L29039):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeAck(input_pFixedBuffer input_packetType input_packetId input_pAckProperties input_pReasonCode)
```

**C implementation:** [core_mqtt_serializer.c:4295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4295)

Source: [core_mqtt_serializer.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1534) · [LMX adapter: net.lm2:29025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025) · [core_mqtt_serializer.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1535) · [LMX adapter: net.lm2:29025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025) · [core_mqtt_serializer.h:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1496) · [LMX adapter: net.lm2:29025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025) · [core_mqtt_serializer.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1492) · [LMX adapter: net.lm2:29025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025) · [core_mqtt_serializer.h:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1497) · [LMX adapter: net.lm2:29025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025) · [core_mqtt_serializer.h:1495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1495) · [LMX adapter: net.lm2:29025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025) · [core_mqtt_serializer.h:1493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1493) · [LMX adapter: net.lm2:29025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1535 (coremqtt: MQTT_SerializeAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1535) · [LMX adapter: net.lm2:29025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025)


<a id="method-capi_a2636d6222da806e"></a>
## `MQTT_SerializeConnect`

@[declare_mqtt_serializeconnect]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pConnectInfo` | `const: @MQTTConnectInfo_t` | [in] MQTT CONNECT packet parameters. |
| `pWillInfo` | `const: @MQTTPublishInfo_t` | [in] Last Will and Testament. Pass NULL if not used. |
| `pConnectProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT CONNECT properties builder. Pass NULL if not used. |
| `pWillProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT Will properties builder. Pass NULL if not used. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetConnectPacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeConnect ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeConnect`](../net.lm2#L28914):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeConnect(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_remainingLength input_pFixedBuffer)
```

**C implementation:** [core_mqtt_serializer.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3455)

Source: [core_mqtt_serializer.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-931) · [LMX adapter: net.lm2:28899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899) · [core_mqtt_serializer.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-932) · [LMX adapter: net.lm2:28899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899) · [core_mqtt_serializer.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-879) · [LMX adapter: net.lm2:28899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899) · [core_mqtt_serializer.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-881) · [LMX adapter: net.lm2:28899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899) · [core_mqtt_serializer.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-884) · [LMX adapter: net.lm2:28899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899) · [core_mqtt_serializer.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-880) · [LMX adapter: net.lm2:28899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899) · [core_mqtt_serializer.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-882) · [LMX adapter: net.lm2:28899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899) · [core_mqtt_serializer.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-883) · [LMX adapter: net.lm2:28899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:932 (coremqtt: MQTT_SerializeConnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-932) · [LMX adapter: net.lm2:28899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899)


<a id="method-capi_9ee650ab19994f55"></a>
## `MQTT_SerializeDisconnect`

@[declare_mqtt_serializedisconnect]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDisconnectProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT v5.0 properties for the DISCONNECT packet. Can be NULL if no properties are needed. |
| `pReasonCode` | `const: @MQTTSuccessFailReasonCode_t` | [in] The reason code for the disconnect. For MQTT v5.0, this indicates why the connection is being terminated. If this is NULL, then the pDisconnectProperties must be NULL as well. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetDisconnectPacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeDisconnect ( const MQTTPropBuilder_t * pDisconnectProperties , const MQTTSuccessFailReasonCode_t * pReasonCode , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeDisconnect`](../net.lm2#L29205):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeDisconnect(input_pDisconnectProperties input_pReasonCode input_remainingLength input_pFixedBuffer)
```

**C implementation:** [core_mqtt_serializer.c:4476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4476)

Source: [core_mqtt_serializer.h:1641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1641) · [LMX adapter: net.lm2:29190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190) · [core_mqtt_serializer.h:1642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1642) · [LMX adapter: net.lm2:29190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190) · [core_mqtt_serializer.h:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1594) · [LMX adapter: net.lm2:29190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190) · [core_mqtt_serializer.h:1600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1600) · [LMX adapter: net.lm2:29190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190) · [core_mqtt_serializer.h:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1596) · [LMX adapter: net.lm2:29190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190) · [core_mqtt_serializer.h:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1599) · [LMX adapter: net.lm2:29190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1642 (coremqtt: MQTT_SerializeDisconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1642) · [LMX adapter: net.lm2:29190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190)


<a id="method-capi_27b90dde8054491a"></a>
## `MQTT_SerializeMQTTVec`

@[declare_mqtt_serializemqttvec]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pAllocatedMem` | `@uint8_t` | [in] Memory in which to serialize the data in the #MQTTVec array. It must be of size provided by MQTT_GetBytesInMQTTVec( const MQTTVec_t * pVec, size_t * pOutput ). Must not be NULL. |
| `pVec` | `const: @MQTTVec_t` | [in] The #MQTTVec pointer given as input to the user defined #MQTTStorePacketForRetransmit callback function. Must not be NULL. |

```c
void MQTT_SerializeMQTTVec ( uint8_t * pAllocatedMem , const MQTTVec_t * pVec )
```

**Native result:** `void`.

**Call shape [`MQTT_SerializeMQTTVec`](../net.lm2#L29880):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeMQTTVec(input_pAllocatedMem input_pVec)
```

**C implementation:** [core_mqtt.c:5587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5587)

Source: [core_mqtt.h:1664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1664) · [LMX adapter: net.lm2:29871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29871) · [core_mqtt.h:1665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1665) · [LMX adapter: net.lm2:29871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29871) · [core_mqtt.h:1658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1658) · [LMX adapter: net.lm2:29871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29871) · [core_mqtt.h:1661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1661) · [LMX adapter: net.lm2:29871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29871)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1665 (coremqtt: MQTT_SerializeMQTTVec)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1665) · [LMX adapter: net.lm2:29871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29871)


<a id="method-capi_0689370d10704bef"></a>
## `MQTT_SerializePingreq`

@[declare_mqtt_serializepingreq]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePingreq ( const MQTTFixedBuffer_t * pFixedBuffer )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializePingreq`](../net.lm2#L29976):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePingreq(input_pFixedBuffer)
```

**C implementation:** [core_mqtt_serializer.c:4582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4582)

Source: [core_mqtt_serializer.h:1714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1714) · [LMX adapter: net.lm2:29970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29970) · [core_mqtt_serializer.h:1715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1715) · [LMX adapter: net.lm2:29970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29970) · [core_mqtt_serializer.h:1682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1682) · [LMX adapter: net.lm2:29970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29970)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1715 (coremqtt: MQTT_SerializePingreq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1715) · [LMX adapter: net.lm2:29970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29970)


<a id="method-capi_6aa76bec08a441b6"></a>
## `MQTT_SerializePublish`

@[declare_mqtt_serializepublish]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `pPublishProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT v5.0 properties for the PUBLISH packet. Can be NULL if no properties are needed. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetPublishPacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublish ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializePublish`](../net.lm2#L29702):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublish(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer)
```

**C implementation:** [core_mqtt_serializer.c:3981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3981)

Source: [core_mqtt_serializer.h:1374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1374) · [LMX adapter: net.lm2:29687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687) · [core_mqtt_serializer.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1375) · [LMX adapter: net.lm2:29687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687) · [core_mqtt_serializer.h:1326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1326) · [LMX adapter: net.lm2:29687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687) · [core_mqtt_serializer.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1321) · [LMX adapter: net.lm2:29687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687) · [core_mqtt_serializer.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1322) · [LMX adapter: net.lm2:29687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687) · [core_mqtt_serializer.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1324) · [LMX adapter: net.lm2:29687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687) · [core_mqtt_serializer.h:1325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1325) · [LMX adapter: net.lm2:29687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1375 (coremqtt: MQTT_SerializePublish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1375) · [LMX adapter: net.lm2:29687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687)


<a id="method-capi_ea8ea10bc5c8b4b6"></a>
## `MQTT_SerializePublishHeader`

@[declare_mqtt_serializepublishheader]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `pPublishProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT v5.0 properties for the PUBLISH packet. Can be NULL if no properties are needed. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetPublishPacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |
| `pHeaderSize` | `@size_t` | [out] Size of the serialized MQTT PUBLISH header. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublishHeader ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer , size_t * pHeaderSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializePublishHeader`](../net.lm2#L29682):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeader(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer input_pHeaderSize)
```

**C implementation:** [core_mqtt_serializer.c:4086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4086)

Source: [core_mqtt_serializer.h:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1479) · [LMX adapter: net.lm2:29665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665) · [core_mqtt_serializer.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1480) · [LMX adapter: net.lm2:29665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665) · [core_mqtt_serializer.h:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1422) · [LMX adapter: net.lm2:29665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665) · [core_mqtt_serializer.h:1423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1423) · [LMX adapter: net.lm2:29665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665) · [core_mqtt_serializer.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1417) · [LMX adapter: net.lm2:29665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665) · [core_mqtt_serializer.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1418) · [LMX adapter: net.lm2:29665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665) · [core_mqtt_serializer.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1420) · [LMX adapter: net.lm2:29665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665) · [core_mqtt_serializer.h:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1421) · [LMX adapter: net.lm2:29665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1480 (coremqtt: MQTT_SerializePublishHeader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1480) · [LMX adapter: net.lm2:29665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665)


<a id="method-capi_938530d19bceb4f7"></a>
## `MQTT_SerializePublishHeaderWithoutTopic`

@[declare_mqtt_serializepublishheaderwithouttopic]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] MQTT PUBLISH packet parameters. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetPublishPacketSize. |
| `pBuffer` | `@uint8_t` | [out] Buffer for packet serialization. |
| `headerSize` | `@size_t` | [out] Size of the serialized MQTT PUBLISH header. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializePublishHeaderWithoutTopic ( const MQTTPublishInfo_t * pPublishInfo , uint32_t remainingLength , uint8_t * pBuffer , size_t * headerSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializePublishHeaderWithoutTopic`](../net.lm2#L29719):**

```lm2
net\mqtt\coremqtt\MQTT_SerializePublishHeaderWithoutTopic(input_pPublishInfo input_remainingLength input_pBuffer input_headerSize)
```

**C implementation:** [core_mqtt_serializer.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-916)

Source: [core_mqtt_serializer.h:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1395) · [LMX adapter: net.lm2:29707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707) · [core_mqtt_serializer.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1396) · [LMX adapter: net.lm2:29707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707) · [core_mqtt_serializer.h:1391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1391) · [LMX adapter: net.lm2:29707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707) · [core_mqtt_serializer.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1390) · [LMX adapter: net.lm2:29707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707) · [core_mqtt_serializer.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1388) · [LMX adapter: net.lm2:29707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707) · [core_mqtt_serializer.h:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1389) · [LMX adapter: net.lm2:29707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1396 (coremqtt: MQTT_SerializePublishHeaderWithoutTopic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1396) · [LMX adapter: net.lm2:29707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707)


<a id="method-capi_265485ba9a9cc30f"></a>
## `MQTT_SerializeSubscribe`

@[declare_mqtt_serializesubscribe]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] List of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `pSubscribeProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT v5.0 properties for the SUBSCRIBE packet. Can be NULL if no properties are needed. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetSubscribePacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer for packet serialization. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeSubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeSubscribe`](../net.lm2#L29759):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeSubscribe(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
```

**C implementation:** [core_mqtt_serializer.c:3604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3604)

Source: [core_mqtt_serializer.h:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1081) · [LMX adapter: net.lm2:29742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742) · [core_mqtt_serializer.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1082) · [LMX adapter: net.lm2:29742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742) · [core_mqtt_serializer.h:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1030) · [LMX adapter: net.lm2:29742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742) · [core_mqtt_serializer.h:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1026) · [LMX adapter: net.lm2:29742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742) · [core_mqtt_serializer.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1024) · [LMX adapter: net.lm2:29742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742) · [core_mqtt_serializer.h:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1028) · [LMX adapter: net.lm2:29742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742) · [core_mqtt_serializer.h:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1029) · [LMX adapter: net.lm2:29742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742) · [core_mqtt_serializer.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1025) · [LMX adapter: net.lm2:29742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1082 (coremqtt: MQTT_SerializeSubscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1082) · [LMX adapter: net.lm2:29742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742)


<a id="method-capi_c4646e035c9f179a"></a>
## `MQTT_SerializeUnsubscribe`

@[declare_mqtt_serializeunsubscribe]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] List of MQTT subscription info to unsubscribe from. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `pUnsubscribeProperties` | `const: @MQTTPropBuilder_t` | [in] MQTT 5.0 properties for the UNSUBSCRIBE packet. Can be NULL if no properties are needed. |
| `packetId` | `uint16_t` | [in] Packet identifier used for the UNSUBSCRIBE packet. |
| `remainingLength` | `uint32_t` | [in] Remaining Length provided by #MQTT_GetUnsubscribePacketSize. |
| `pFixedBuffer` | `const: @MQTTFixedBuffer_t` | [out] Buffer where the serialized UNSUBSCRIBE packet will be written. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SerializeUnsubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_SerializeUnsubscribe`](../net.lm2#L29781):**

```lm2
net\mqtt\coremqtt\MQTT_SerializeUnsubscribe(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
```

**C implementation:** [core_mqtt_serializer.c:3852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3852)

Source: [core_mqtt_serializer.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1231) · [LMX adapter: net.lm2:29763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763) · [core_mqtt_serializer.h:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1232) · [LMX adapter: net.lm2:29763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763) · [core_mqtt_serializer.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1169) · [LMX adapter: net.lm2:29763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763) · [core_mqtt_serializer.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1164) · [LMX adapter: net.lm2:29763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763) · [core_mqtt_serializer.h:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1166) · [LMX adapter: net.lm2:29763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763) · [core_mqtt_serializer.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1167) · [LMX adapter: net.lm2:29763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763) · [core_mqtt_serializer.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1168) · [LMX adapter: net.lm2:29763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763) · [core_mqtt_serializer.h:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1165) · [LMX adapter: net.lm2:29763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1232 (coremqtt: MQTT_SerializeUnsubscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1232) · [LMX adapter: net.lm2:29763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763)


<a id="method-capi_4d65f54fae9159ac"></a>
## `MQTT_SkipNextProperty`

Skip the next property in the property builder without extracting its value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder containing the properties. |
| `currentIndex` | `@size_t` | [in,out] Pointer to the current index in the property buffer. On success, updated to point to the next property. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_SkipNextProperty ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex )
```

**Result:** #MQTTSuccess if the property is successfully skipped;
#MQTTBadParameter if parameters are invalid, property ID is unknown, or
the property data extends beyond the buffer bounds;
#MQTTEndOfProperties if currentIndex is already at or past the end of properties.

Example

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

**Call shape [`MQTT_SkipNextProperty`](../net.lm2#L29239):**

```lm2
net\mqtt\coremqtt\MQTT_SkipNextProperty(input_pPropertyBuilder input_currentIndex)
```

<details>
<summary>Details from the library documentation</summary>

This function advances the current index past the property at the current position
in the property buffer. It validates the property ID and ensures the property data
is within bounds, but does not extract or return the property value. This is useful
for iterating through properties when only specific properties need to be extracted.

warning: When iterating through properties with #MQTT_GetNextPropertyType, you MUST
call this function for any property you do not handle with a MQTTPropGet_* function.
Without this, the index will not advance past the unhandled property, resulting in
an infinite loop.

</details>

**C implementation:** [core_mqtt_prop_deserializer.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-448)

Source: [core_mqtt_serializer.h:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2545) · [LMX adapter: net.lm2:29227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29227) · [core_mqtt_serializer.h:2611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2611) · [LMX adapter: net.lm2:29227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29227)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2611 (coremqtt: MQTT_SkipNextProperty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2611) · [LMX adapter: net.lm2:29227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29227)


<a id="method-capi_bda955c889a987e4"></a>
## `MQTT_State_strerror`

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `MQTTPublishState_t` | [in] The state to convert to a string. |

**LMX result type:** `const: @char`.

```c
const char * MQTT_State_strerror ( MQTTPublishState_t state )
```

**Native result:** `const char *`.

**Call shape [`MQTT_State_strerror`](../net.lm2#L28134):**

```lm2
net\mqtt\coremqtt\MQTT_State_strerror(input_state)
```

**C implementation:** [core_mqtt_state.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1150)

Source: [core_mqtt_state.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-297) · [LMX adapter: net.lm2:28128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28128) · [core_mqtt_state.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-301) · [LMX adapter: net.lm2:28128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28128) · [core_mqtt_state.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-292) · [LMX adapter: net.lm2:28128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28128)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:301 (coremqtt: MQTT_State_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-301) · [LMX adapter: net.lm2:28128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28128)


<a id="method-capi_e18f22aa6bc5b44f"></a>
## `MQTT_Status_strerror`

@[declare_mqtt_status_strerror]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `status` | `MQTTStatus_t` | [in] The status to convert to a string. |

**LMX result type:** `const: @char`.

```c
const char * MQTT_Status_strerror ( MQTTStatus_t status )
```

**Native result:** `const char *`.

**Call shape [`MQTT_Status_strerror`](../net.lm2#L28217):**

```lm2
net\mqtt\coremqtt\MQTT_Status_strerror(input_status)
```

**C implementation:** [core_mqtt.c:5467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5467)

Source: [core_mqtt.h:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1633) · [LMX adapter: net.lm2:28211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28211) · [core_mqtt.h:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1634) · [LMX adapter: net.lm2:28211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28211) · [core_mqtt.h:1629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1629) · [LMX adapter: net.lm2:28211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28211)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1634 (coremqtt: MQTT_Status_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1634) · [LMX adapter: net.lm2:28211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28211)


<a id="method-capi_03699fb2de384032"></a>
## `MQTT_Subscribe`

@[declare_mqtt_subscribe]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] Array of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in @ pSubscriptionList array. |
| `packetId` | `uint16_t` | [in] Packet ID generated by #MQTT_GetPacketId. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Subscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Subscribe`](../net.lm2#L28535):**

```lm2
net\mqtt\coremqtt\MQTT_Subscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
```

**C implementation:** [core_mqtt.c:4659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4659)

Source: [core_mqtt.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-972) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-974) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-911) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-916) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-912) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-915) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-913) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:974 (coremqtt: MQTT_Subscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-974) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521)


<a id="method-capi_24bb9501aa341744"></a>
## `MQTT_Unsubscribe`

@[declare_mqtt_unsubscribe]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pContext` | `@MQTTContext_t` | [in] Initialized MQTT context. |
| `pSubscriptionList` | `const: @MQTTSubscribeInfo_t` | [in] List of MQTT subscription info. |
| `subscriptionCount` | `size_t` | [in] The number of elements in pSubscriptionList. |
| `packetId` | `uint16_t` | [in] packet ID generated by #MQTT_GetPacketId. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Properties to be sent in the outgoing packet. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_Unsubscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_Unsubscribe`](../net.lm2#L28545):**

```lm2
net\mqtt\coremqtt\MQTT_Unsubscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
```

**C implementation:** [core_mqtt.c:4993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4993)

Source: [core_mqtt.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1168) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1169) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1102) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1106) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1103) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1105) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1104) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1169 (coremqtt: MQTT_Unsubscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1169) · [LMX adapter: net.lm2:28521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521)


<a id="method-capi_bcd4ef9be2a65be0"></a>
## `MQTT_UpdateDuplicatePublishFlag`

@[declare_mqtt_updateduplicatepublishflag]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pHeader` | `@uint8_t` | [in] The buffer holding the header content |
| `set` | `native_bool` | [in] If true then the flag will be set else cleared |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateDuplicatePublishFlag ( uint8_t * pHeader , bool set )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_UpdateDuplicatePublishFlag`](../net.lm2#L29866):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateDuplicatePublishFlag(input_pHeader input_set)
```

**C implementation:** [core_mqtt_serializer.c:4924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4924)

Source: [core_mqtt_serializer.h:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1963) · [LMX adapter: net.lm2:29858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29858) · [core_mqtt_serializer.h:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1964) · [LMX adapter: net.lm2:29858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29858) · [core_mqtt_serializer.h:1957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1957) · [LMX adapter: net.lm2:29858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29858) · [core_mqtt_serializer.h:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1958) · [LMX adapter: net.lm2:29858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29858)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1964 (coremqtt: MQTT_UpdateDuplicatePublishFlag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1964) · [LMX adapter: net.lm2:29858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29858)


<a id="method-capi_636a1cb2ae4111e0"></a>
## `MQTT_UpdateStateAck`

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] ID of the ack packet. |
| `packetType` | `MQTTPubAckType_t` | [in] PUBACK, PUBREC, PUBREL, or PUBCOMP. |
| `opType` | `MQTTStateOperation_t` | [in] Send or Receive. |
| `pNewState` | `@MQTTPublishState_t` | [out] Updated state of the publish. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateStateAck ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTPublishState_t * pNewState )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_UpdateStateAck`](../net.lm2#L28986):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStateAck(input_pMqttContext input_packetId input_packetType input_opType input_pNewState)
```

**C implementation:** [core_mqtt_state.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1002)

Source: [core_mqtt_state.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-183) · [LMX adapter: net.lm2:28972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972) · [core_mqtt_state.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-187) · [LMX adapter: net.lm2:28972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972) · [core_mqtt_state.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-174) · [LMX adapter: net.lm2:28972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972) · [core_mqtt_state.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-171) · [LMX adapter: net.lm2:28972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972) · [core_mqtt_state.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-175) · [LMX adapter: net.lm2:28972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972) · [core_mqtt_state.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-172) · [LMX adapter: net.lm2:28972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972) · [core_mqtt_state.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-173) · [LMX adapter: net.lm2:28972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:187 (coremqtt: MQTT_UpdateStateAck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-187) · [LMX adapter: net.lm2:28972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972)


<a id="method-capi_1e182755fee5f5cd"></a>
## `MQTT_UpdateStatePublish`

DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMqttContext` | `const: @MQTTContext_t` | [in] Initialized MQTT context. |
| `packetId` | `uint16_t` | [in] ID of the PUBLISH packet. |
| `opType` | `MQTTStateOperation_t` | [in] Send or Receive. |
| `qos` | `MQTTQoS_t` | [in] 0, 1, or 2. |
| `pNewState` | `@MQTTPublishState_t` | [out] Updated state of the publish. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_UpdateStatePublish ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTStateOperation_t opType , MQTTQoS_t qos , MQTTPublishState_t * pNewState )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_UpdateStatePublish`](../net.lm2#L29020):**

```lm2
net\mqtt\coremqtt\MQTT_UpdateStatePublish(input_pMqttContext input_packetId input_opType input_qos input_pNewState)
```

**C implementation:** [core_mqtt_state.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-880)

Source: [core_mqtt_state.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-118) · [LMX adapter: net.lm2:29006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006) · [core_mqtt_state.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-122) · [LMX adapter: net.lm2:29006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006) · [core_mqtt_state.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-110) · [LMX adapter: net.lm2:29006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006) · [core_mqtt_state.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-108) · [LMX adapter: net.lm2:29006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006) · [core_mqtt_state.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-112) · [LMX adapter: net.lm2:29006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006) · [core_mqtt_state.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-109) · [LMX adapter: net.lm2:29006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006) · [core_mqtt_state.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-111) · [LMX adapter: net.lm2:29006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:122 (coremqtt: MQTT_UpdateStatePublish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-122) · [LMX adapter: net.lm2:29006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006)


<a id="method-capi_538191ebd0e4a50f"></a>
## `MQTT_ValidateConnectProperties`

@[declare_mqtt_validateconnectproperties]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing connect packet properties. |
| `isRequestProblemInfoSet` | `@native_bool` | [out] Whether the request problem info field is set in the properties. |
| `pPacketMaxSizeValue` | `@uint32_t` | [out] Optional pointer to get the Maximum Packet Size from the properties. If not required, NULL can be passed. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateConnectProperties ( const MQTTPropBuilder_t * pPropertyBuilder , bool * isRequestProblemInfoSet , uint32_t * pPacketMaxSizeValue )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateConnectProperties`](../net.lm2#L29222):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateConnectProperties(input_pPropertyBuilder input_isRequestProblemInfoSet input_pPacketMaxSizeValue)
```

**C implementation:** [core_mqtt_serializer.c:5434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5434)

Source: [core_mqtt_serializer.h:2027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2027) · [LMX adapter: net.lm2:29210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29210) · [core_mqtt_serializer.h:2028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2028) · [LMX adapter: net.lm2:29210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29210) · [core_mqtt_serializer.h:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2020) · [LMX adapter: net.lm2:29210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29210) · [core_mqtt_serializer.h:2021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2021) · [LMX adapter: net.lm2:29210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29210) · [core_mqtt_serializer.h:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2018) · [LMX adapter: net.lm2:29210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29210)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2028 (coremqtt: MQTT_ValidateConnectProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2028) · [LMX adapter: net.lm2:29210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29210)


<a id="method-capi_9c32cba12688eeba"></a>
## `MQTT_ValidateDisconnectProperties`

@[declare_mqtt_validatedisconnectproperties]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `connectSessionExpiry` | `uint32_t` | [in] The session expiry interval that was specified in the CONNECT packet. Used to validate that the DISCONNECT session expiry is not non-zero while connectSessionExpiry is zero. |
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing subscribe properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateDisconnectProperties ( uint32_t connectSessionExpiry , const MQTTPropBuilder_t * pPropertyBuilder )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateDisconnectProperties`](../net.lm2#L29910):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateDisconnectProperties(input_connectSessionExpiry input_pPropertyBuilder)
```

**C implementation:** [core_mqtt_serializer.c:5877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5877)

Source: [core_mqtt_serializer.h:3166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3166) · [LMX adapter: net.lm2:29900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29900) · [core_mqtt_serializer.h:3167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3167) · [LMX adapter: net.lm2:29900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29900) · [core_mqtt_serializer.h:3157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3157) · [LMX adapter: net.lm2:29900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29900) · [core_mqtt_serializer.h:3161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3161) · [LMX adapter: net.lm2:29900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29900)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3167 (coremqtt: MQTT_ValidateDisconnectProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3167) · [LMX adapter: net.lm2:29900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29900)


<a id="method-capi_d0381a9f9e922e05"></a>
## `MQTT_ValidatePublishAckProperties`

@[declare_mqtt_validatepublishackproperties]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing unsubscribe properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishAckProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidatePublishAckProperties`](../net.lm2#L29988):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(input_pPropertyBuilder)
```

<a id="worked-capi_d0381a9f9e922e05"></a>
**LMX example · `MQTT_ValidatePublishAckProperties`**

Call `MQTT_ValidatePublishAckProperties` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(pPropertyBuilder)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt_serializer.c:5747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5747)

Source: [core_mqtt_serializer.h:3094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3094) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981) · [core_mqtt_serializer.h:3095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3095) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981) · [core_mqtt_serializer.h:3089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3089) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3095 (coremqtt: MQTT_ValidatePublishAckProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3095) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)


<a id="method-capi_b41a2e035354b90f"></a>
## `MQTT_ValidatePublishParams`

@[declare_mqtt_validatepublishparams]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPublishInfo` | `const: @MQTTPublishInfo_t` | [in] MQTT publish packet parameters. |
| `retainAvailable` | `uint8_t` | [in] Whether server allows retain or not. |
| `maxQos` | `uint8_t` | [in] Maximum QoS supported by the server. |
| `topicAlias` | `uint16_t` | [in] Topic alias in the PUBLISH packet. |
| `maxPacketSize` | `uint32_t` | [in] Maximum packet size allowed by the server. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishParams ( const MQTTPublishInfo_t * pPublishInfo , uint8_t retainAvailable , uint8_t maxQos , uint16_t topicAlias , uint32_t maxPacketSize )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidatePublishParams`](../net.lm2#L29737):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishParams(input_pPublishInfo input_retainAvailable input_maxQos input_topicAlias input_maxPacketSize)
```

**C implementation:** [core_mqtt_serializer.c:5687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5687)

Source: [core_mqtt_serializer.h:3078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3078) · [LMX adapter: net.lm2:29724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724) · [core_mqtt_serializer.h:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3079) · [LMX adapter: net.lm2:29724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724) · [core_mqtt_serializer.h:3050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3050) · [LMX adapter: net.lm2:29724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724) · [core_mqtt_serializer.h:3048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3048) · [LMX adapter: net.lm2:29724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724) · [core_mqtt_serializer.h:3046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3046) · [LMX adapter: net.lm2:29724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724) · [core_mqtt_serializer.h:3047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3047) · [LMX adapter: net.lm2:29724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724) · [core_mqtt_serializer.h:3049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3049) · [LMX adapter: net.lm2:29724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3079 (coremqtt: MQTT_ValidatePublishParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3079) · [LMX adapter: net.lm2:29724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724)


<a id="method-capi_3be22df7f6a27719"></a>
## `MQTT_ValidatePublishProperties`

@[declare_mqtt_validatepublishproperties]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `serverTopicAliasMax` | `uint16_t` | [in] Maximum topic alias value allowed by the server. |
| `propBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder structure. |
| `topicAlias` | `@uint16_t` | [out] Pointer to store the topic alias value if present. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidatePublishProperties ( uint16_t serverTopicAliasMax , const MQTTPropBuilder_t * propBuilder , uint16_t * topicAlias )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidatePublishProperties`](../net.lm2#L29895):**

```lm2
net\mqtt\coremqtt\MQTT_ValidatePublishProperties(input_serverTopicAliasMax input_propBuilder input_topicAlias)
```

**C implementation:** [core_mqtt_serializer.c:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5586)

Source: [core_mqtt_serializer.h:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3035) · [LMX adapter: net.lm2:29885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29885) · [core_mqtt_serializer.h:3036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3036) · [LMX adapter: net.lm2:29885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29885) · [core_mqtt_serializer.h:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3027) · [LMX adapter: net.lm2:29885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29885) · [core_mqtt_serializer.h:3026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3026) · [LMX adapter: net.lm2:29885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29885) · [core_mqtt_serializer.h:3028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3028) · [LMX adapter: net.lm2:29885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29885)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3036 (coremqtt: MQTT_ValidatePublishProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3036) · [LMX adapter: net.lm2:29885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29885)


<a id="method-capi_b0dfb4fc79c2b83c"></a>
## `MQTT_ValidateSubscribeProperties`

@[declare_mqtt_validatesubscribeproperties]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `isSubscriptionIdAvailable` | `native_bool` | [in] Boolean indicating if subscription identifiers are supported. |
| `propBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder structure. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateSubscribeProperties ( bool isSubscriptionIdAvailable , const MQTTPropBuilder_t * propBuilder )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateSubscribeProperties`](../net.lm2#L28410):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateSubscribeProperties(input_isSubscriptionIdAvailable input_propBuilder)
```

**C implementation:** [core_mqtt_serializer.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5489)

Source: [core_mqtt_serializer.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2476) · [LMX adapter: net.lm2:28402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28402) · [core_mqtt_serializer.h:2477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2477) · [LMX adapter: net.lm2:28402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28402) · [core_mqtt_serializer.h:2469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2469) · [LMX adapter: net.lm2:28402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28402) · [core_mqtt_serializer.h:2470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2470) · [LMX adapter: net.lm2:28402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28402)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2477 (coremqtt: MQTT_ValidateSubscribeProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2477) · [LMX adapter: net.lm2:28402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28402)


<a id="method-capi_3e23495357a397c9"></a>
## `MQTT_ValidateUnsubscribeProperties`

@[declare_mqtt_validateunsubscribeproperties]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing unsubscribe properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateUnsubscribeProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateUnsubscribeProperties`](../net.lm2#L29995):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(input_pPropertyBuilder)
```

<a id="worked-capi_3e23495357a397c9"></a>
**LMX example · `MQTT_ValidateUnsubscribeProperties`**

Call `MQTT_ValidateUnsubscribeProperties` once and compare the status with the one expected for this case.

```lm2
net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(pPropertyBuilder)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [core_mqtt_serializer.c:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3796)

Source: [core_mqtt_serializer.h:3106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3106) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981) · [core_mqtt_serializer.h:3107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3107) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981) · [core_mqtt_serializer.h:3101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3101) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3107 (coremqtt: MQTT_ValidateUnsubscribeProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3107) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)


<a id="method-capi_de7bafee284594c3"></a>
## `MQTT_ValidateWillProperties`

@[declare_mqtt_validatewillproperties]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropertyBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder structure containing will properties. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t MQTT_ValidateWillProperties ( const MQTTPropBuilder_t * pPropertyBuilder )
```

**Native result:** `MQTTStatus_t`.

**Call shape [`MQTT_ValidateWillProperties`](../net.lm2#L30002):**

```lm2
net\mqtt\coremqtt\MQTT_ValidateWillProperties(input_pPropertyBuilder)
```

**C implementation:** [core_mqtt_serializer.c:5081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5081)

Source: [core_mqtt_serializer.h:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2010) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981) · [core_mqtt_serializer.h:2011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2011) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981) · [core_mqtt_serializer.h:2005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2005) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2011 (coremqtt: MQTT_ValidateWillProperties)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2011) · [LMX adapter: net.lm2:29981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)


<a id="method-capi_67837a5665a0b094"></a>
## `updateContextWithConnectProps`

Updates the MQTT context with connect properties from the property builder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pPropBuilder` | `const: @MQTTPropBuilder_t` | [in] Pointer to the property builder containing MQTT properties. Must not be NULL. |
| `pConnectProperties` | `@MQTTConnectionProperties_t` | [out] Pointer to the connection properties structure to be updated. Must not be NULL. |

**LMX result type:** `MQTTStatus_t`.

```c
MQTTStatus_t updateContextWithConnectProps ( const MQTTPropBuilder_t * pPropBuilder , MQTTConnectionProperties_t * pConnectProperties )
```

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

**Call shape [`updateContextWithConnectProps`](../net.lm2#L29185):**

```lm2
net\mqtt\coremqtt\updateContextWithConnectProps(input_pPropBuilder input_pConnectProperties)
```

<details>
<summary>Details from the library documentation</summary>

This function processes the property builder and updates the connect properties
in the MQTT context. It handles the conversion and validation of properties from
the property builder to the connect properties structure.

</details>

**C implementation:** [core_mqtt_serializer.c:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3012)

Source: [core_mqtt_serializer.h:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2481) · [LMX adapter: net.lm2:29173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29173) · [core_mqtt_serializer.h:2517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2517) · [LMX adapter: net.lm2:29173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29173)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2517 (coremqtt: updateContextWithConnectProps)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2517) · [LMX adapter: net.lm2:29173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29173)
