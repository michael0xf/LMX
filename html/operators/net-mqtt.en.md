# MQTT messaging

MQTT messaging — the coreMQTT library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\mqtt`.

MQTT sends messages through a broker using named topics. Connect, subscribe, publish and service the network loop. QoS and packet identifiers determine delivery acknowledgements.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| coreMQTT | [Help](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L27409) | MQTT client protocol state with application-supplied transport, clock and event callbacks. |

## Contents

- [Connections and sessions](#purpose-connection)
- [Authentication and secure channel](#purpose-security)
- [Subscriptions](#purpose-subscription)
- [Publishing and messages](#purpose-messages)
- [Properties, callbacks and diagnostics](#purpose-configuration)

<a id="purpose-connection"></a>
## Connections and sessions

Connecting establishes a broker session; the network loop advances communication and acknowledgements.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `pContext`, `pConnectInfo`, `pWillInfo` | pContext holds client state; pConnectInfo supplies connection settings and pWillInfo the will message the broker publishes if the client disappears. |
| `pPropertyBuilder`, `pWillPropertyBuilder`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pPropBuilder` | Builders hold properties for the corresponding packet. Add appends a property and Serialize reads them. In updateContextWithConnectProps, output pConnectProperties is an MQTTConnectionProperties_t receiving settings from pPropBuilder. |
| `sessionExpiry`, `connectSessionExpiry`, `willDelayInterval`, `timeoutMs` | Session lifetime and will delay are seconds; connectSessionExpiry is the value previously agreed at connection. timeoutMs limits waiting for the connection reply in milliseconds. |
| `pPacket`, `maxPacketSize`, `pDisconnectInfo`, `pPropBuffer` | Deserialize reads pPacket under the maxPacketSize byte limit and writes disconnect information to pDisconnectInfo and properties to pPropBuffer. |
| `remainingLength`, `pFixedBuffer`, `pReasonCode`, `pSessionPresent` | remainingLength is the calculated Remaining Length field; pFixedBuffer is serialization output. pReasonCode supplies the disconnect reason, while pSessionPresent receives the resumed-session flag from CONNACK. |
| `pOptionalMqttPacketType`, `isRequestProblemInfoSet`, `pPacketMaxSizeValue` | The optional packet type enables checking whether an added property is allowed. ValidateConnectProperties returns Request Problem Information presence through isRequestProblemInfoSet and Maximum Packet Size through pPacketMaxSizeValue. |

- [`net\mqtt\MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28290)

  @[declare_mqttpropadd_sessionexpiry]

  **Call shape [`MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28290):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_SessionExpiry(input_pPropertyBuilder input_sessionExpiry input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-805)

  Source: [core_mqtt_serializer.h:2116](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2116) · [core_mqtt_serializer.h:2117](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2117)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_020adaadf5d8cbec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_SessionExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2117)

- [`net\mqtt\MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L28321)

  @[declare_mqttpropadd_willdelayinterval]

  **Call shape [`MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L28321):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_WillDelayInterval(input_pPropertyBuilder input_willDelayInterval input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1017)

  Source: [core_mqtt_serializer.h:2341](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2341) · [core_mqtt_serializer.h:2342](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2342)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_5d34096de6257af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_WillDelayInterval](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2342)

- [`net\mqtt\MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L29420)

  @[declare_mqtt_checkconnectstatus]

  **Call shape [`MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L29420):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CheckConnectStatus(input_pContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4385)

  Source: [core_mqtt.h:735](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L735) · [core_mqtt.h:736](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L736)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_df2fdfdc9ff9f04e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_CheckConnectStatus](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L736)

- [`net\mqtt\MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L27929)

  @[declare_mqtt_connect]

  **Call shape [`MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L27929):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Connect(input_pContext input_pConnectInfo input_pWillInfo input_timeoutMs input_pSessionPresent input_pPropertyBuilder input_pWillPropertyBuilder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4426)

  Source: [core_mqtt.h:897](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L897) · [core_mqtt.h:898](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9c0abddd63d2f0e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Connect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L898)

- [`net\mqtt\MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L28600)

  @[declare_mqtt_deserializedisconnect]

  **Call shape [`MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L28600):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeDisconnect(input_pPacket input_maxPacketSize input_pDisconnectInfo input_pPropBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5952)

  Source: [core_mqtt_serializer.h:3208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3208) · [core_mqtt_serializer.h:3209](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3209)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_bd30f87c1b39ba8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_DeserializeDisconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3209)

- [`net\mqtt\MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L27945)

  @[declare_mqtt_disconnect]

  **Call shape [`MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L27945):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Disconnect(input_pContext input_pPropertyBuilder input_pReasonCode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5060)

  Source: [core_mqtt.h:1222](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1222) · [core_mqtt.h:1223](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1223)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_8afa7f80f26697ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Disconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1223)

- [`net\mqtt\MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L29393)

  @[declare_mqtt_processloop]

  **Call shape [`MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L29393):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ProcessLoop(input_pContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5140)

  Source: [core_mqtt.h:1293](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1293) · [core_mqtt.h:1294](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1a5922107cc84476).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ProcessLoop](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1294)

- [`net\mqtt\MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L29399)

  @[declare_mqtt_receiveloop]

  **Call shape [`MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L29399):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ReceiveLoop(input_pContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5167)

  Source: [core_mqtt.h:1368](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1368) · [core_mqtt.h:1369](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1369)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_0d2932f6e9ac996c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ReceiveLoop](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1369)

- [`net\mqtt\MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L28363)

  @[declare_mqtt_serializeconnect]

  **Call shape [`MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L28363):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeConnect(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_remainingLength input_pFixedBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3455)

  Source: [core_mqtt_serializer.h:931](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L931) · [core_mqtt_serializer.h:932](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L932)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a2636d6222da806e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeConnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L932)

- [`net\mqtt\MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L28654)

  @[declare_mqtt_serializedisconnect]

  **Call shape [`MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L28654):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeDisconnect(input_pDisconnectProperties input_pReasonCode input_remainingLength input_pFixedBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4476)

  Source: [core_mqtt_serializer.h:1641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1641) · [core_mqtt_serializer.h:1642](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1642)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9ee650ab19994f55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeDisconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1642)

- [`net\mqtt\MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L28671)

  @[declare_mqtt_validateconnectproperties]

  **Call shape [`MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L28671):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateConnectProperties(input_pPropertyBuilder input_isRequestProblemInfoSet input_pPacketMaxSizeValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5434)

  Source: [core_mqtt_serializer.h:2027](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2027) · [core_mqtt_serializer.h:2028](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2028)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_538191ebd0e4a50f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateConnectProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2028)

- [`net\mqtt\MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29365)

  @[declare_mqtt_validatedisconnectproperties]

  **Call shape [`MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29365):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateDisconnectProperties(input_connectSessionExpiry input_pPropertyBuilder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5877)

  Source: [core_mqtt_serializer.h:3166](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3166) · [core_mqtt_serializer.h:3167](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3167)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9c32cba12688eeba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateDisconnectProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3167)

- [`net\mqtt\MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L29457)

  @[declare_mqtt_validatewillproperties]

  **Call shape [`MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L29457):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateWillProperties(input_pPropertyBuilder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5081)

  Source: [core_mqtt_serializer.h:2010](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2010) · [core_mqtt_serializer.h:2011](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2011)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_de7bafee284594c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateWillProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2011)

- [`net\mqtt\updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L28634)

  Updates the MQTT context with connect properties from the property builder.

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

  **Call shape [`updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L28634):**

  ```lm2
  net\mqtt\coremqtt\updateContextWithConnectProps(input_pPropBuilder input_pConnectProperties)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3012)

  Source: [core_mqtt_serializer.h:2481](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2481) · [core_mqtt_serializer.h:2517](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2517)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_67837a5665a0b094).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: updateContextWithConnectProps](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2517)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `pSessionExpiry` | Get reads the builder property at currentIndex, advances the index on success, and returns session lifetime in seconds through pSessionExpiry. |
| `pConnectInfo`, `pWillInfo`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pReasonCode` | Connection, will, or disconnect inputs and their properties determine the corresponding packet size. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Outputs receive Remaining Length and total packet size; maxPacketSize supplies the allowed maximum. All sizes are bytes. |

- [`net\mqtt\MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28965)

  @[declare_mqttpropget_sessionexpiry]

  **Call shape [`MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28965):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SessionExpiry(input_pPropertyBuilder input_currentIndex input_pSessionExpiry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-623)

  Source: [core_mqtt_serializer.h:2640](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2640) · [core_mqtt_serializer.h:2641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2641)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_37af41d7ad40d16b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_SessionExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2641)

- [`net\mqtt\MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28342)

  @[declare_mqtt_getconnectpacketsize]

  **Call shape [`MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28342):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetConnectPacketSize(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_pRemainingLength input_pPacketSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3124)

  Source: [core_mqtt_serializer.h:860](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L860) · [core_mqtt_serializer.h:861](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L861)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1c723857b704eeea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetConnectPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L861)

- [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29092)

  @[declare_mqtt_getdisconnectpacketsize]

  **Call shape [`MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29092):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(input_pDisconnectProperties input_pRemainingLength input_pPacketSize input_maxPacketSize input_pReasonCode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4365)

  Source: [core_mqtt_serializer.h:1579](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1579) · [core_mqtt_serializer.h:1580](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1580)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1c3e6a9551739f29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetDisconnectPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1580)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`pConnectProperties` is a mutable MQTTConnectionProperties_t; MQTT_InitConnect sets its initial values.

- [`net\mqtt\MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L29376)

  @[declare_mqtt_initconnect]

  **Call shape [`MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L29376):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitConnect(input_pConnectProperties)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5011)

  Source: [core_mqtt_serializer.h:1981](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1981) · [core_mqtt_serializer.h:1982](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1982)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_113d7732d9142bd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_InitConnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1982)

<a id="purpose-security"></a>
## Authentication and secure channel

Set the client identifier, credentials and TLS settings before connecting.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `pOptionalMqttPacketType`, `currentIndex` | The builder holds authentication properties. Add can validate them for pOptionalMqttPacketType; Get reads at currentIndex and advances it on success. |
| `authData`, `authDataLength`, `authMethod`, `authMethodLength` | Authentication data and method name are supplied with separate byte lengths. |
| `pAuthData`, `pAuthDataLen`, `pAuthMethod`, `pAuthMethodLen` | Output pointers and lengths receive the authentication data and method name from the property; text is returned together with its length. |

- [`net\mqtt\MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28033)

  @[declare_mqttpropadd_authdata]

  **Call shape [`MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28033):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_AuthData(input_pPropertyBuilder input_authData input_authDataLength input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-941)

  Source: [core_mqtt_serializer.h:2274](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2274) · [core_mqtt_serializer.h:2275](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2275)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9590823e0c0b715a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_AuthData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2275)

- [`net\mqtt\MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28050)

  @[declare_mqttpropadd_authmethod]

  **Call shape [`MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28050):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_AuthMethod(input_pPropertyBuilder input_authMethod input_authMethodLength input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-913)

  Source: [core_mqtt_serializer.h:2250](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2250) · [core_mqtt_serializer.h:2251](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2251)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_d36690a449e2d66d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_AuthMethod](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2251)

- [`net\mqtt\MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28706)

  @[declare_mqttpropget_authdata]

  **Call shape [`MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28706):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AuthData(input_pPropertyBuilder input_currentIndex input_pAuthData input_pAuthDataLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-763)

  Source: [core_mqtt_serializer.h:2891](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2891) · [core_mqtt_serializer.h:2892](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2892)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_f5d4a3ead5ec06ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_AuthData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2892)

- [`net\mqtt\MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28723)

  @[declare_mqttpropget_authmethod]

  **Call shape [`MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28723):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AuthMethod(input_pPropertyBuilder input_currentIndex input_pAuthMethod input_pAuthMethodLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-753)

  Source: [core_mqtt_serializer.h:2873](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2873) · [core_mqtt_serializer.h:2874](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2874)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_66dfc5b4549f9771).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_AuthMethod](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2874)

<a id="purpose-subscription"></a>
## Subscriptions

A subscription associates a topic filter with message delivery; unsubscribe removes it.

| Arguments | Purpose and use |
| --- | --- |
| `pContext`, `pSubscriptionList`, `subscriptionCount`, `packetId` | The context sends subscriptionCount subscribe/unsubscribe entries from pSubscriptionList. packetId associates the request with SUBACK/UNSUBACK. |
| `pPropertyBuilder`, `pSubscribeProperties`, `pUnsubscribeProperties`, `propBuilder`, `pOptionalMqttPacketType` | Builders supply packet properties. The optional packet type lets Add check property admissibility; Validate checks the set before sending. |
| `subscriptionId`, `pSubscriptionId`, `currentIndex`, `isSubscriptionIdAvailable` | subscriptionId is added to the properties; Get returns it through pSubscriptionId and advances currentIndex. isSubscriptionIdAvailable states whether the server supports these identifiers. |
| `pRemainingLength`, `pPacketSize`, `remainingLength`, `maxPacketSize`, `pFixedBuffer` | Get calculates Remaining Length and total byte size under maxPacketSize; Serialize takes the calculated remainingLength and writes the packet to pFixedBuffer. |

- [`net\mqtt\MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28306)

  @[declare_mqttpropadd_subscriptionid]

  **Call shape [`MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28306):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_SubscriptionId(input_pPropertyBuilder input_subscriptionId input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-615)

  Source: [core_mqtt_serializer.h:2073](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2073) · [core_mqtt_serializer.h:2074](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2074)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_f2eeb239943134d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_SubscriptionId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2074)

- [`net\mqtt\MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28980)

  @[declare_mqttpropget_subscriptionid]

  **Call shape [`MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28980):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SubscriptionId(input_pPropertyBuilder input_currentIndex input_pSubscriptionId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-820)

  Source: [core_mqtt_serializer.h:2992](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2992) · [core_mqtt_serializer.h:2993](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2993)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c647db9401085c99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_SubscriptionId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2993)

- [`net\mqtt\MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29255)

  @[declare_mqtt_getsubscribepacketsize]

  **Call shape [`MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29255):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetSubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3537)

  Source: [core_mqtt_serializer.h:1006](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1006) · [core_mqtt_serializer.h:1007](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1007)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9a79bd3e8d2cd692).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetSubscribePacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1007)

- [`net\mqtt\MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29276)

  @[declare_mqtt_getunsubscribepacketsize]

  **Call shape [`MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29276):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetUnsubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3728)

  Source: [core_mqtt_serializer.h:1146](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1146) · [core_mqtt_serializer.h:1147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a7215df37926e9d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetUnsubscribePacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1147)

- [`net\mqtt\MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L29211)

  @[declare_mqtt_serializesubscribe]

  **Call shape [`MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L29211):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeSubscribe(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3604)

  Source: [core_mqtt_serializer.h:1081](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1081) · [core_mqtt_serializer.h:1082](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1082)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_265485ba9a9cc30f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeSubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1082)

- [`net\mqtt\MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L29233)

  @[declare_mqtt_serializeunsubscribe]

  **Call shape [`MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L29233):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeUnsubscribe(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3852)

  Source: [core_mqtt_serializer.h:1231](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1231) · [core_mqtt_serializer.h:1232](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1232)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c4646e035c9f179a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeUnsubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1232)

- [`net\mqtt\MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L27981)

  @[declare_mqtt_subscribe]

  **Call shape [`MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L27981):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Subscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4659)

  Source: [core_mqtt.h:972](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L972) · [core_mqtt.h:974](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L974)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_03699fb2de384032).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Subscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L974)

- [`net\mqtt\MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L27991)

  @[declare_mqtt_unsubscribe]

  **Call shape [`MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L27991):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Unsubscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4993)

  Source: [core_mqtt.h:1168](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1168) · [core_mqtt.h:1169](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1169)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_24bb9501aa341744).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Unsubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1169)

- [`net\mqtt\MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L27856)

  @[declare_mqtt_validatesubscribeproperties]

  **Call shape [`MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L27856):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateSubscribeProperties(input_isSubscriptionIdAvailable input_propBuilder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5489)

  Source: [core_mqtt_serializer.h:2476](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2476) · [core_mqtt_serializer.h:2477](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2477)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b0dfb4fc79c2b83c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateSubscribeProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2477)

- [`net\mqtt\MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L29450)

  @[declare_mqtt_validateunsubscribeproperties]

  **Call shape [`MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L29450):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(input_pPropertyBuilder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3796)

  Source: [core_mqtt_serializer.h:3106](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3106) · [core_mqtt_serializer.h:3107](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3107)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_3e23495357a397c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidateUnsubscribeProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3107)

<a id="purpose-messages"></a>
## Publishing and messages

Publishing specifies a topic, payload and QoS; acknowledgements relate to individual messages.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `pContext`, `pMqttContext`, `pPublishInfo`, `pIncomingPacket`, `pPacketId`, `packetId` | The context and pPublishInfo describe a publication. Deserialize reads pIncomingPacket and fills pPublishInfo/pPacketId; Publish and Serialize read the information and packetId. |
| `pPropertyBuilder`, `pPublishProperties`, `propBuffer`, `propBuilder`, `pOptionalMqttPacketType` | Builders hold publication properties: Add appends, Serialize reads, and Deserialize fills propBuffer. The optional packet type is used to validate the property. |
| `messageExpiry`, `payloadFormat`, `responseTopic`, `responseTopicLength`, `topicAlias`, `topicAliasMax`, `serverTopicAliasMax`, `retainAvailable`, `maxQos`, `maxPacketSize` | Properties specify message lifetime in seconds, payload format, response topic with byte length, and topic alias. Alias/QoS/size limits and retainAvailable are checked before sending; ValidatePublishProperties writes the located alias through topicAlias. |
| `pTopicName`, `topicNameLength`, `pTopicFilter`, `topicFilterLength`, `pIsMatch` | MatchTopic compares a topic name with a filter of the supplied byte lengths; pIsMatch receives the result on MQTTSuccess. |
| `opType`, `qos`, `pCursor`, `pNewState` | opType and qos select a state transition; pNewState receives the new state. pCursor holds the position while enumerating publications to resend. |
| `remainingLength`, `pFixedBuffer`, `pBuffer`, `pHeaderSize`, `headerSize`, `pHeader`, `set` | Serialization writes to pFixedBuffer/pBuffer using calculated Remaining Length; pHeaderSize/headerSize returns the header byte length. pHeader is a mutable header and set enables or clears DUP. |

- [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L28275)

  @[declare_mqttpropadd_messageexpiry]

  **Call shape [`MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L28275):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_MessageExpiry(input_pPropertyBuilder input_messageExpiry input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1004)

  Source: [core_mqtt_serializer.h:2319](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2319) · [core_mqtt_serializer.h:2320](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2320)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_2c930bdfdfc96837).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_MessageExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2320)

- [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L28136)

  @[declare_mqttpropadd_payloadformat]

  **Call shape [`MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L28136):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_PayloadFormat(input_pPropertyBuilder input_payloadFormat input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-989)

  Source: [core_mqtt_serializer.h:2297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2297) · [core_mqtt_serializer.h:2298](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2298)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b7dfa846bf6e3535).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_PayloadFormat](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2298)

- [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28101)

  @[declare_mqttpropadd_responsetopic]

  **Call shape [`MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28101):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ResponseTopic(input_pPropertyBuilder input_responseTopic input_responseTopicLength input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1055)

  Source: [core_mqtt_serializer.h:2386](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2386) · [core_mqtt_serializer.h:2387](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2387)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_62aad1d266c3c4bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_ResponseTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2387)

- [`net\mqtt\MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28244)

  @[declare_mqttpropadd_topicalias]

  **Call shape [`MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28244):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_TopicAlias(input_pPropertyBuilder input_topicAlias input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1030)

  Source: [core_mqtt_serializer.h:2363](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2363) · [core_mqtt_serializer.h:2364](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2364)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_ad3351b550a5c591).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_TopicAlias](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2364)

- [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28229)

  @[declare_mqttpropadd_topicaliasmax]

  **Call shape [`MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28229):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_TopicAliasMax(input_pPropertyBuilder input_topicAliasMax input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-869)

  Source: [core_mqtt_serializer.h:2183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2183) · [core_mqtt_serializer.h:2184](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2184)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c776ab01a844035e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_TopicAliasMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2184)

- [`net\mqtt\MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L27787)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L27787):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CalculateStatePublish(input_opType input_qos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_state.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-851)

  Source: [core_mqtt_state.h:96](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L96) · [core_mqtt_state.h:100](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a4fb5bb74c01c85d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_CalculateStatePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L100)

- [`net\mqtt\MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L28561)

  @[declare_mqtt_deserializepublish]

  **Call shape [`MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L28561):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializePublish(input_pIncomingPacket input_pPacketId input_pPublishInfo input_propBuffer input_maxPacketSize input_topicAliasMax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4625)

  Source: [core_mqtt_serializer.h:1785](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1785) · [core_mqtt_serializer.h:1786](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1786)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_69ffa011f7f90bc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_DeserializePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1786)

- [`net\mqtt\MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L27828)

  A utility function that determines whether the passed topic filter and topic name match according to the MQTT 5.0 protocol specification.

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

  Example included in the pinned source documentation; not executed here.

  **Call shape [`MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L27828):**

  ```lm2
  net\mqtt\coremqtt\MQTT_MatchTopic(input_pTopicName input_topicNameLength input_pTopicFilter input_topicFilterLength input_pIsMatch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5222)

  Source: [core_mqtt.h:1383](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1383) · [core_mqtt.h:1431](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1431)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_629031c47f1f59fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_MatchTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1431)

- [`net\mqtt\MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L27962)

  @[declare_mqtt_publish]

  **Call shape [`MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L27962):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Publish(input_pContext input_pPublishInfo input_packetId input_pPropertyBuilder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4731)

  Source: [core_mqtt.h:1052](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1052) · [core_mqtt.h:1053](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1053)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_e77f66c41ce981fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Publish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1053)

- [`net\mqtt\MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L28376)

  @[declare_mqtt_publishtoresend]

  **Call shape [`MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L28376):**

  ```lm2
  net\mqtt\coremqtt\MQTT_PublishToResend(input_pMqttContext input_pCursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_state.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1120)

  Source: [core_mqtt_state.h:283](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L283) · [core_mqtt_state.h:284](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c7ab69fbaf6e928b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_PublishToResend](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L284)

- [`net\mqtt\MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L29153)

  @[declare_mqtt_serializepublish]

  **Call shape [`MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L29153):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublish(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3981)

  Source: [core_mqtt_serializer.h:1374](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1374) · [core_mqtt_serializer.h:1375](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1375)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_6aa76bec08a441b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1375)

- [`net\mqtt\MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L29133)

  @[declare_mqtt_serializepublishheader]

  **Call shape [`MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L29133):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublishHeader(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer input_pHeaderSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4086)

  Source: [core_mqtt_serializer.h:1479](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1479) · [core_mqtt_serializer.h:1480](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1480)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_ea8ea10bc5c8b4b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializePublishHeader](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1480)

- [`net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L29170)

  @[declare_mqtt_serializepublishheaderwithouttopic]

  **Call shape [`MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L29170):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublishHeaderWithoutTopic(input_pPublishInfo input_remainingLength input_pBuffer input_headerSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-916)

  Source: [core_mqtt_serializer.h:1395](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1395) · [core_mqtt_serializer.h:1396](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1396)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_938530d19bceb4f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializePublishHeaderWithoutTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1396)

- [`net\mqtt\MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L29321)

  @[declare_mqtt_updateduplicatepublishflag]

  **Call shape [`MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L29321):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateDuplicatePublishFlag(input_pHeader input_set)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4924)

  Source: [core_mqtt_serializer.h:1963](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1963) · [core_mqtt_serializer.h:1964](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1964)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_bcd4ef9be2a65be0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_UpdateDuplicatePublishFlag](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1964)

- [`net\mqtt\MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L28469)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L28469):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateStatePublish(input_pMqttContext input_packetId input_opType input_qos input_pNewState)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_state.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-880)

  Source: [core_mqtt_state.h:118](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L118) · [core_mqtt_state.h:122](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1e182755fee5f5cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_UpdateStatePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L122)

- [`net\mqtt\MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L29443)

  @[declare_mqtt_validatepublishackproperties]

  **Call shape [`MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L29443):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(input_pPropertyBuilder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5747)

  Source: [core_mqtt_serializer.h:3094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3094) · [core_mqtt_serializer.h:3095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3095)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_d0381a9f9e922e05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidatePublishAckProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3095)

- [`net\mqtt\MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L29189)

  @[declare_mqtt_validatepublishparams]

  **Call shape [`MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L29189):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishParams(input_pPublishInfo input_retainAvailable input_maxQos input_topicAlias input_maxPacketSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5687)

  Source: [core_mqtt_serializer.h:3078](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3078) · [core_mqtt_serializer.h:3079](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3079)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b41a2e035354b90f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidatePublishParams](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3079)

- [`net\mqtt\MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L29350)

  @[declare_mqtt_validatepublishproperties]

  **Call shape [`MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L29350):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishProperties(input_serverTopicAliasMax input_propBuilder input_topicAlias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5586)

  Source: [core_mqtt_serializer.h:3035](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3035) · [core_mqtt_serializer.h:3036](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3036)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_3be22df7f6a27719).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ValidatePublishProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3036)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `currentIndex` | Property source and read index; Get advances the index after successful extraction. |
| `pMessageExpiry`, `pPayloadFormat`, `pResponseTopic`, `pResponseTopicLength`, `pTopicAlias`, `pTopicAliasMax` | Outputs receive message lifetime in seconds, format indicator, response topic with byte length, topic alias, or its maximum value. |
| `pPublishInfo`, `pPublishProperties`, `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Publication information and properties are size-calculation inputs; pointers receive Remaining Length and total size. maxPacketSize is the byte limit. |

- [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L28950)

  @[declare_mqttpropget_messageexpiryinterval]

  **Call shape [`MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L28950):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MessageExpiryInterval(input_pPropertyBuilder input_currentIndex input_pMessageExpiry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-782)

  Source: [core_mqtt_serializer.h:2924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2924) · [core_mqtt_serializer.h:2925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2925)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_6c4768da95a75b52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_MessageExpiryInterval](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2925)

- [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L29011)

  @[declare_mqttpropget_payloadformatindicator]

  **Call shape [`MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L29011):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_PayloadFormatIndicator(input_pPropertyBuilder input_currentIndex input_pPayloadFormat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-773)

  Source: [core_mqtt_serializer.h:2908](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2908) · [core_mqtt_serializer.h:2909](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2909)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_8b36683648f32e7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_PayloadFormatIndicator](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2909)

- [`net\mqtt\MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28825)

  @[declare_mqttpropget_responsetopic]

  **Call shape [`MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28825):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ResponseTopic(input_pPropertyBuilder input_currentIndex input_pResponseTopic input_pResponseTopicLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-800)

  Source: [core_mqtt_serializer.h:2957](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2957) · [core_mqtt_serializer.h:2958](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2958)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_718501402e74148a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ResponseTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2958)

- [`net\mqtt\MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28919)

  @[declare_mqttpropget_topicalias]

  **Call shape [`MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28919):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_TopicAlias(input_pPropertyBuilder input_currentIndex input_pTopicAlias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-791)

  Source: [core_mqtt_serializer.h:2940](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2940) · [core_mqtt_serializer.h:2941](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2941)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_51b14ea12f0a4d41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_TopicAlias](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2941)

- [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28904)

  @[declare_mqttpropget_topicaliasmax]

  **Call shape [`MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28904):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_TopicAliasMax(input_pPropertyBuilder input_currentIndex input_pTopicAliasMax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-678)

  Source: [core_mqtt_serializer.h:2738](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2738) · [core_mqtt_serializer.h:2739](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2739)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_50ab2678c1a342fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_TopicAliasMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2739)

- [`net\mqtt\MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29111)

  @[declare_mqtt_getpublishpacketsize]

  **Call shape [`MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29111):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPublishPacketSize(input_pPublishInfo input_pPublishProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:3921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3921)

  Source: [core_mqtt_serializer.h:1299](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1299) · [core_mqtt_serializer.h:1300](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1300)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_61316868c9086e7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetPublishPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1300)

<a id="purpose-configuration"></a>
## Properties, callbacks and diagnostics

Properties supplement messages and sessions; callbacks report incoming data and state changes.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `pAckProperties`, `pPropBuffer`, `pOptionalMqttPacketType`, `currentIndex` | Add appends properties, Serialize reads pAckProperties, and Deserialize fills pPropBuffer. The optional type checks property admissibility; SkipNextProperty advances currentIndex. |
| `contentType`, `contentTypeLength`, `pCorrelationData`, `correlationLength`, `pReasonString`, `reasonStringLength`, `userProperty` | Content type, correlation data, and reason text are supplied with byte lengths; userProperty specifies a name/value pair. |
| `maxPacketSize`, `receiveMax`, `requestProblemInfo`, `requestResponseInfo` | Properties advertise the maximum packet byte size, outstanding-publication limit, and requests for extra problem/response information. |
| `pContext`, `pMqttContext`, `packetId`, `packetType`, `opType`, `qos`, `pCursor`, `pState`, `pNewState` | Context, packet ID, and ACK type identify protocol state; opType/qos select a transition. pNewState returns the new state; pCursor/pState support enumeration of PUBREL packets to resend. |
| `pIncomingPacket`, `pPacketId`, `pReasonCode`, `pSessionPresent`, `pConnectProperties` | Deserialize reads the packet and returns its ID, reason, and session flag. pConnectProperties supplies constraints for ACK parsing and receives connection properties during CONNACK parsing; SerializeAck reads pReasonCode. |
| `pBuffer`, `pIndex`, `pFixedBuffer`, `pAllocatedMem`, `pVec` | ProcessIncomingPacketTypeAndLength reads pBuffer up to the pIndex boundary and fills pIncomingPacket. Serialization writes pFixedBuffer; SerializeMQTTVec concatenates pVec spans into preallocated pAllocatedMem. |
| `state`, `status` | Publication state or status code whose textual description is returned. |

- [`net\mqtt\MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28067)

  @[declare_mqttpropadd_contenttype]

  **Call shape [`MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28067):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ContentType(input_pPropertyBuilder input_contentType input_contentTypeLength input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1126)

  Source: [core_mqtt_serializer.h:2433](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2433) · [core_mqtt_serializer.h:2434](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2434)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_2a3ca48202837f0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_ContentType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2434)

- [`net\mqtt\MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28119)

  @[declare_mqttpropadd_correlationdata]

  **Call shape [`MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28119):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_CorrelationData(input_pPropertyBuilder input_pCorrelationData input_correlationLength input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1098)

  Source: [core_mqtt_serializer.h:2409](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2409) · [core_mqtt_serializer.h:2410](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2410)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_d743d891e5e74115).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_CorrelationData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2410)

- [`net\mqtt\MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28260)

  @[declare_mqttpropadd_maxpacketsize]

  **Call shape [`MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28260):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(input_pPropertyBuilder input_maxPacketSize input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-844)

  Source: [core_mqtt_serializer.h:2161](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2161) · [core_mqtt_serializer.h:2162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2162)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_8ff26d4df14604b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_MaxPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2162)

- [`net\mqtt\MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28084)

  @[declare_mqttpropadd_reasonstring]

  **Call shape [`MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28084):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ReasonString(input_pPropertyBuilder input_pReasonString input_reasonStringLength input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1154)

  Source: [core_mqtt_serializer.h:2457](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2457) · [core_mqtt_serializer.h:2458](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2458)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a6358408d2ebaee5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_ReasonString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2458)

- [`net\mqtt\MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28214)

  @[declare_mqttpropadd_receivemax]

  **Call shape [`MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28214):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ReceiveMax(input_pPropertyBuilder input_receiveMax input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-819)

  Source: [core_mqtt_serializer.h:2139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2139) · [core_mqtt_serializer.h:2140](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2140)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_2f2fc5cf39ceddfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_ReceiveMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2140)

- [`net\mqtt\MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L28151)

  @[declare_mqttpropadd_requestprobinfo]

  **Call shape [`MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L28151):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_RequestProbInfo(input_pPropertyBuilder input_requestProblemInfo input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-898)

  Source: [core_mqtt_serializer.h:2227](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2227) · [core_mqtt_serializer.h:2228](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2228)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b537bf9daa59358a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_RequestProbInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2228)

- [`net\mqtt\MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L28166)

  @[declare_mqttpropadd_requestrespinfo]

  **Call shape [`MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L28166):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_RequestRespInfo(input_pPropertyBuilder input_requestResponseInfo input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-883)

  Source: [core_mqtt_serializer.h:2205](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2205) · [core_mqtt_serializer.h:2206](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2206)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_0e6d8357c5b44597).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_RequestRespInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2206)

- [`net\mqtt\MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28182)

  @[declare_mqttpropadd_userprop]

  **Call shape [`MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28182):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_UserProp(input_pPropertyBuilder input_userProperty input_pOptionalMqttPacketType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_serializer.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-694)

  Source: [core_mqtt_serializer.h:2095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2095) · [core_mqtt_serializer.h:2096](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2096)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_30ec8b5e42c644d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropAdd_UserProp](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2096)

- [`net\mqtt\MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L27774)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L27774):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CalculateStateAck(input_packetType input_opType input_qos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_state.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-654)

  Source: [core_mqtt_state.h:158](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L158) · [core_mqtt_state.h:162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_7c8d14d19559ee84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_CalculateStateAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L162)

- [`net\mqtt\MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L28583)

  @[declare_mqtt_deserializeack]

  **Call shape [`MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L28583):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeAck(input_pIncomingPacket input_pPacketId input_pReasonCode input_pPropBuffer input_pConnectProperties)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4747)

  Source: [core_mqtt_serializer.h:1837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1837) · [core_mqtt_serializer.h:1838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1838)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9364256606c4f124).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_DeserializeAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1838)

- [`net\mqtt\MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L28507)

  @[declare_mqtt_deserializeconnack]

  **Call shape [`MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L28507):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeConnAck(input_pIncomingPacket input_pSessionPresent input_pPropBuffer input_pConnectProperties)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4677)

  Source: [core_mqtt_serializer.h:1857](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1857) · [core_mqtt_serializer.h:1858](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1858)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c2e44f110d6ae810).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_DeserializeConnAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1858)

- [`net\mqtt\MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L29387)

  @[declare_mqtt_ping]

  **Call shape [`MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L29387):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Ping(input_pContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4904)

  Source: [core_mqtt.h:1094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1094) · [core_mqtt.h:1095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1095)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a331a14a130a92ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Ping](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1095)

- [`net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L27843)

  @[declare_mqtt_processincomingpackettypeandlength]

  **Call shape [`MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L27843):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ProcessIncomingPacketTypeAndLength(input_pBuffer input_pIndex input_pIncomingPacket)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4953)

  Source: [core_mqtt_serializer.h:1948](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1948) · [core_mqtt_serializer.h:1949](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1949)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c7d4d4533a225913).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ProcessIncomingPacketTypeAndLength](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1949)

- [`net\mqtt\MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L28391)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L28391):**

  ```lm2
  net\mqtt\coremqtt\MQTT_PubrelToResend(input_pMqttContext input_pCursor input_pState)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_state.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1084)

  Source: [core_mqtt_state.h:208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L208) · [core_mqtt_state.h:212](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_33f9218425ddcd0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_PubrelToResend](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L212)

- [`net\mqtt\MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L28416)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L28416):**

  ```lm2
  net\mqtt\coremqtt\MQTT_RemoveStateRecord(input_pMqttContext input_packetId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_state.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-954)

  Source: [core_mqtt_state.h:139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L139) · [core_mqtt_state.h:143](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_e79566c946346920).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_RemoveStateRecord](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L143)

- [`net\mqtt\MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L28450)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L28450):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ReserveState(input_pMqttContext input_packetId input_qos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_state.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-822)

  Source: [core_mqtt_state.h:77](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L77) · [core_mqtt_state.h:81](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_25cd881128422a01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_ReserveState](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L81)

- [`net\mqtt\MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L28488)

  @[declare_mqtt_serializeack]

  **Call shape [`MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L28488):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeAck(input_pFixedBuffer input_packetType input_packetId input_pAckProperties input_pReasonCode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4295)

  Source: [core_mqtt_serializer.h:1534](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1534) · [core_mqtt_serializer.h:1535](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1535)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_444d9d9c84ecc699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1535)

- [`net\mqtt\MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29335)

  @[declare_mqtt_serializemqttvec]

  **Call shape [`MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29335):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeMQTTVec(input_pAllocatedMem input_pVec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5587)

  Source: [core_mqtt.h:1664](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1664) · [core_mqtt.h:1665](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1665)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_27b90dde8054491a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializeMQTTVec](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1665)

- [`net\mqtt\MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L29431)

  @[declare_mqtt_serializepingreq]

  **Call shape [`MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L29431):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePingreq(input_pFixedBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4582)

  Source: [core_mqtt_serializer.h:1714](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1714) · [core_mqtt_serializer.h:1715](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1715)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_0689370d10704bef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SerializePingreq](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1715)

- [`net\mqtt\MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L28688)

  Skip the next property in the property builder without extracting its value.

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

  Example included in the pinned source documentation; not executed here.

  **Call shape [`MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L28688):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SkipNextProperty(input_pPropertyBuilder input_currentIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-448)

  Source: [core_mqtt_serializer.h:2545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2545) · [core_mqtt_serializer.h:2611](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2611)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_4d65f54fae9159ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_SkipNextProperty](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2611)

- [`net\mqtt\MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L27528)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L27528):**

  ```lm2
  net\mqtt\coremqtt\MQTT_State_strerror(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_state.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1150)

  Source: [core_mqtt_state.h:297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L297) · [core_mqtt_state.h:301](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_bda955c889a987e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_State_strerror](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L301)

- [`net\mqtt\MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L27599)

  @[declare_mqtt_status_strerror]

  **Call shape [`MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L27599):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Status_strerror(input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5467)

  Source: [core_mqtt.h:1633](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1633) · [core_mqtt.h:1634](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1634)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_e18f22aa6bc5b44f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Status_strerror](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1634)

- [`net\mqtt\MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28435)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28435):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateStateAck(input_pMqttContext input_packetId input_packetType input_opType input_pNewState)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_state.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1002)

  Source: [core_mqtt_state.h:183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L183) · [core_mqtt_state.h:187](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_636a1cb2ae4111e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_UpdateStateAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L187)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `property`, `pUserProperty` | Get reads a property at currentIndex and advances the index; GetNextPropertyType only reports its type through property. pUserProperty receives a name/value pair. |
| `pClientId`, `pClientIdLength`, `pContentType`, `pContentTypeLength`, `pCorrelationData`, `pCorrelationDataLength`, `pReasonString`, `pReasonStringLength`, `pResponseInfo`, `pResponseInfoLength`, `pServerRef`, `pServerRefLength` | Output pointers receive client ID, content type, correlation data, reason, response information, or server reference; paired Length outputs return byte counts. |
| `pMaxPacketSize`, `pMaxQos`, `pReceiveMax`, `pRetainAvailable`, `pServerKeepAlive`, `pSharedSubAvailable`, `pSubsIdAvailable`, `pWildcardAvailable` | Outputs receive server-advertised limits and capabilities. Packet size is bytes and keepalive is seconds; other values are QoS/outstanding-publication limits or capability flags. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize`, `ackPropertyLength` | Size calculation returns Remaining Length and total packet size using ACK-property length and the allowed maximum; all sizes are bytes. |
| `pVec`, `pOutput`, `readFunc`, `pNetworkContext`, `pIncomingPacket` | pOutput receives the total byte length of pVec spans. readFunc reads the transport with pNetworkContext and fills pIncomingPacket type and length. |
| `pContext`, `packetType`, `pSubackPacket`, `pUnsubackPacket`, `pPayloadStart`, `pPayloadSize` | pContext supplies the next packet ID; packetType selects a textual name. SUBACK/UNSUBACK parsing returns reason-code storage through pPayloadStart and its length through pPayloadSize. |

- [`net\mqtt\MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L28740)

  @[declare_mqttpropget_assignedclientid]

  **Call shape [`MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L28740):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AssignedClientId(input_pPropertyBuilder input_currentIndex input_pClientId input_pClientIdLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-668)

  Source: [core_mqtt_serializer.h:2721](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2721) · [core_mqtt_serializer.h:2722](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2722)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_4df13b8cc858d3dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_AssignedClientId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2722)

- [`net\mqtt\MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28757)

  @[declare_mqttpropget_contenttype]

  **Call shape [`MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28757):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ContentType(input_pPropertyBuilder input_currentIndex input_pContentType input_pContentTypeLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-872)

  Source: [core_mqtt_serializer.h:3014](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3014) · [core_mqtt_serializer.h:3015](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3015)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1bce9e276fbf2c61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ContentType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3015)

- [`net\mqtt\MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28774)

  @[declare_mqttpropget_correlationdata]

  **Call shape [`MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28774):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_CorrelationData(input_pPropertyBuilder input_currentIndex input_pCorrelationData input_pCorrelationDataLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-810)

  Source: [core_mqtt_serializer.h:2975](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2975) · [core_mqtt_serializer.h:2976](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2976)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_994fcabe5bca3fc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_CorrelationData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2976)

- [`net\mqtt\MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28935)

  @[declare_mqttpropget_maxpacketsize]

  **Call shape [`MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28935):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MaxPacketSize(input_pPropertyBuilder input_currentIndex input_pMaxPacketSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-659)

  Source: [core_mqtt_serializer.h:2704](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2704) · [core_mqtt_serializer.h:2705](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2705)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_313dd111494ea9cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_MaxPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2705)

- [`net\mqtt\MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L28996)

  @[declare_mqttpropget_maxqos]

  **Call shape [`MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L28996):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MaxQos(input_pPropertyBuilder input_currentIndex input_pMaxQos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-641)

  Source: [core_mqtt_serializer.h:2672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2672) · [core_mqtt_serializer.h:2673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2673)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_afeb82016f0cac8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_MaxQos](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2673)

- [`net\mqtt\MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28791)

  @[declare_mqttpropget_reasonstring]

  **Call shape [`MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28791):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ReasonString(input_pPropertyBuilder input_currentIndex input_pReasonString input_pReasonStringLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-687)

  Source: [core_mqtt_serializer.h:2755](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2755) · [core_mqtt_serializer.h:2756](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2756)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_af2ceab6c9c14cd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ReasonString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2756)

- [`net\mqtt\MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28874)

  @[declare_mqttpropget_receivemax]

  **Call shape [`MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28874):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ReceiveMax(input_pPropertyBuilder input_currentIndex input_pReceiveMax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-632)

  Source: [core_mqtt_serializer.h:2656](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2656) · [core_mqtt_serializer.h:2657](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2657)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_ceb36551d122890d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ReceiveMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2657)

- [`net\mqtt\MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L28808)

  @[declare_mqttpropget_responseinfo]

  **Call shape [`MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L28808):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ResponseInfo(input_pPropertyBuilder input_currentIndex input_pResponseInfo input_pResponseInfoLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-733)

  Source: [core_mqtt_serializer.h:2837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2837) · [core_mqtt_serializer.h:2838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2838)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_7085adc8c382cab7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ResponseInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2838)

- [`net\mqtt\MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L29026)

  @[declare_mqttpropget_retainavailable]

  **Call shape [`MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L29026):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_RetainAvailable(input_pPropertyBuilder input_currentIndex input_pRetainAvailable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-650)

  Source: [core_mqtt_serializer.h:2688](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2688) · [core_mqtt_serializer.h:2689](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2689)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_4df11d3c4cb3970e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_RetainAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2689)

- [`net\mqtt\MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L28889)

  @[declare_mqttpropget_serverkeepalive]

  **Call shape [`MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L28889):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ServerKeepAlive(input_pPropertyBuilder input_currentIndex input_pServerKeepAlive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-724)

  Source: [core_mqtt_serializer.h:2820](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2820) · [core_mqtt_serializer.h:2821](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2821)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_de796e6810948947).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ServerKeepAlive](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2821)

- [`net\mqtt\MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L28842)

  @[declare_mqttpropget_serverref]

  **Call shape [`MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L28842):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ServerRef(input_pPropertyBuilder input_currentIndex input_pServerRef input_pServerRefLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-743)

  Source: [core_mqtt_serializer.h:2855](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2855) · [core_mqtt_serializer.h:2856](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2856)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_fa824fe3a138a975).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_ServerRef](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2856)

- [`net\mqtt\MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L29041)

  @[declare_mqttpropget_sharedsubavailable]

  **Call shape [`MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L29041):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SharedSubAvailable(input_pPropertyBuilder input_currentIndex input_pSharedSubAvailable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-715)

  Source: [core_mqtt_serializer.h:2804](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2804) · [core_mqtt_serializer.h:2805](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2805)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_223da0a4e30d4087).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_SharedSubAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2805)

- [`net\mqtt\MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L29056)

  @[declare_mqttpropget_subsidavailable]

  **Call shape [`MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L29056):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SubsIdAvailable(input_pPropertyBuilder input_currentIndex input_pSubsIdAvailable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-706)

  Source: [core_mqtt_serializer.h:2788](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2788) · [core_mqtt_serializer.h:2789](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2789)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_aa57318c129bd9f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_SubsIdAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2789)

- [`net\mqtt\MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28858)

  @[declare_mqttpropget_userprop]

  **Call shape [`MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28858):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_UserProp(input_pPropertyBuilder input_currentIndex input_pUserProperty)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-566)

  Source: [core_mqtt_serializer.h:2624](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2624) · [core_mqtt_serializer.h:2625](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2625)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_49382cee898c331d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_UserProp](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2625)

- [`net\mqtt\MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L29071)

  @[declare_mqttpropget_wildcardid]

  **Call shape [`MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L29071):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_WildcardId(input_pPropertyBuilder input_currentIndex input_pWildcardAvailable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-697)

  Source: [core_mqtt_serializer.h:2772](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2772) · [core_mqtt_serializer.h:2773](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2773)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_7bce458e30f97dc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropGet_WildcardId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2773)

- [`net\mqtt\MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29308)

  @[declare_mqtt_getackpacketsize]

  **Call shape [`MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29308):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetAckPacketSize(input_pRemainingLength input_pPacketSize input_maxPacketSize input_ackPropertyLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5808)

  Source: [core_mqtt_serializer.h:3147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3147) · [core_mqtt_serializer.h:3148](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3148)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9a52b004f97be573).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetAckPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3148)

- [`net\mqtt\MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29291)

  @[declare_mqtt_getbytesinmqttvec]

  **Call shape [`MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29291):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetBytesInMQTTVec(input_pVec input_pOutput)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5551)

  Source: [core_mqtt.h:1650](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1650) · [core_mqtt.h:1651](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1651)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_268ae07e5f160dd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetBytesInMQTTVec](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1651)

- [`net\mqtt\MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L27803)

  @[declare_mqtt_getincomingpackettypeandlength]

  **Call shape [`MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L27803):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetIncomingPacketTypeAndLength(input_readFunc input_pNetworkContext input_pIncomingPacket)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4859)

  Source: [core_mqtt_serializer.h:1924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1924) · [core_mqtt_serializer.h:1925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1925)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_507192d317d912c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetIncomingPacketTypeAndLength](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1925)

- [`net\mqtt\MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L28617)

  Get the property type at the current index in the property builder.

  **Result:** #MQTTSuccess if property type is retrieved and valid;
  #MQTTBadParameter if invalid parameters are passed, index is out of bounds,
  or the property type is not recognized.

  **Call shape [`MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L28617):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetNextPropertyType(input_pPropertyBuilder input_currentIndex input_property)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_prop_deserializer.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-386)

  Source: [core_mqtt_serializer.h:2520](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2520) · [core_mqtt_serializer.h:2541](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2541)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b1fbea9814f0582d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetNextPropertyType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2541)

- [`net\mqtt\MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L29409)

  @[declare_mqtt_getpacketid]

  **Call shape [`MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L29409):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPacketId(input_pContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5193)

  Source: [core_mqtt.h:1379](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1379) · [core_mqtt.h:1380](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1380)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_587391547ed397fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetPacketId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1380)

- [`net\mqtt\MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L29481)

  Get a human-readable string representation of an MQTT packet type.

  **Result:** A pointer to a constant string containing the packet type name.
  Returns "UNKNOWN" if the packet type is not recognized.

  **Upstream example:**

  ```c
  uint8_t packetType = MQTT_PACKET_TYPE_PUBLISH;
  const char * packetName = MQTT_GetPacketTypeString( packetType );
  printf( "Received packet: %s\n", packetName ); // Prints "Received packet: PUBLISH"
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L29481):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPacketTypeString(input_packetType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5610)

  Source: [core_mqtt.h:1669](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1669) · [core_mqtt.h:1691](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1691)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_7f8485c0a53372a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetPacketTypeString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1691)

- [`net\mqtt\MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29468)

  @[declare_mqtt_getpingreqpacketsize]

  **Call shape [`MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29468):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(input_pPacketSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:4562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4562)

  Source: [core_mqtt_serializer.h:1672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1672) · [core_mqtt_serializer.h:1673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1673)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_f145150c079a04d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetPingreqPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1673)

- [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L28524)

  @[declare_mqtt_getsubackstatuscodes]

  **Call shape [`MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L28524):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetSubAckStatusCodes(input_pSubackPacket input_pPayloadStart input_pPayloadSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5301)

  Source: [core_mqtt.h:1544](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1544) · [core_mqtt.h:1545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1545)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_3871823bbc064420).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetSubAckStatusCodes](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1545)

- [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L28540)

  @[declare_mqtt_getunsubackstatuscodes]

  **Call shape [`MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L28540):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetUnsubAckStatusCodes(input_pUnsubackPacket input_pPayloadStart input_pPayloadSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5392)

  Source: [core_mqtt.h:1620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1620) · [core_mqtt.h:1621](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1621)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_f53d371c4c9ebf5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_GetUnsubAckStatusCodes](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1621)

<a id="example-capi_587391547ed397fb"></a>
#### Call template: `net\mqtt\MQTT_GetPacketId`

Read and advance the first packet identifier from a prepared context.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @net\mqtt\coremqtt\MQTTContext_t: pContext
        return: uint16_t
        run:
            return: net\mqtt\MQTT_GetPacketId(pContext)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `pContext` | A valid initialized MQTTContext_t with nextPacketId = 1 and no active operations, reset before this test. |

Conditions of this example:

- Use the configured pre/post state hooks and exclusive context ownership; the call advances the counter but sends no packet.

The check expects the native result: `1`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read the actual updated context field nextPacketId. | `2` |

[LMX example](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2#L71)

Test execution status: `NOT_RUN`.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `buffer`, `length` | The builder uses the supplied property buffer with length-byte capacity. |
| `pContext`, `pTransportInterface`, `getTimeFunction`, `userCallback`, `pNetworkBuffer` | The context being initialized receives send/recv transport, a millisecond clock, an event callback, and a working network buffer. |
| `storeFunction`, `retrieveFunction`, `clearFunction` | Callbacks store, retrieve, and remove packets pending retransmission. |
| `pOutgoingPublishRecords`, `outgoingPublishCount`, `pIncomingPublishRecords`, `incomingPublishCount`, `pAckPropsBuf`, `ackPropsBufLength` | QoS record arrays and their element capacities track outgoing/incoming publications; pAckPropsBuf is ACK-property storage with ackPropsBufLength-byte capacity. |

- [`net\mqtt\MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L28197)

  @[declare_mqttpropertybuilder_init]

  **Call shape [`MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L28197):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropertyBuilder_Init(input_pPropertyBuilder input_buffer input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt_serializer.c:5044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5044)

  Source: [core_mqtt_serializer.h:1996](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1996) · [core_mqtt_serializer.h:1997](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1997)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_496dc9102fa575a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTTPropertyBuilder_Init](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1997)

- [`net\mqtt\MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L28015)

  @[declare_mqtt_init]

  **Call shape [`MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L28015):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Init(input_pContext input_pTransportInterface input_getTimeFunction input_userCallback input_pNetworkBuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4179)

  Source: [core_mqtt.h:532](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L532) · [core_mqtt.h:533](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9490d2c3e51fdb36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_Init](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L533)

- [`net\mqtt\MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L27875)

  @[declare_mqtt_initretransmits]

  **Call shape [`MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L27875):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitRetransmits(input_pContext input_storeFunction input_retrieveFunction input_clearFunction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4313)

  Source: [core_mqtt.h:718](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L718) · [core_mqtt.h:719](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L719)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_415dc71e34f909ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_InitRetransmits](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L719)

- [`net\mqtt\MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L27903)

  @[declare_mqtt_initstatefulqos]

  **Call shape [`MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L27903):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitStatefulQoS(input_pContext input_pOutgoingPublishRecords input_outgoingPublishCount input_pIncomingPublishRecords input_incomingPublishCount input_pAckPropsBuf input_ackPropsBufLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4242)

  Source: [core_mqtt.h:619](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L619) · [core_mqtt.h:620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L620)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_0121c0739081b371).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_InitStatefulQoS](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L620)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`pContext` and `packetId` identify a QoS > 0 publication awaiting acknowledgement. CancelCallback removes its pending callback; it does not cancel an already transmitted publication.

- [`net\mqtt\MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L28404)

  @[declare_mqtt_cancelcallback]

  **Call shape [`MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L28404):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CancelCallback(input_pContext input_packetId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_mqtt.c:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4353)

  Source: [core_mqtt.h:1076](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1076) · [core_mqtt.h:1077](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_199a2d89cd1ea87e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [Repository: coremqtt: MQTT_CancelCallback](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1077)

[All operator groups](../operators.en.md)
