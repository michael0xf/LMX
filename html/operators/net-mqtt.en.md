# MQTT messaging

MQTT messaging — the coreMQTT library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\mqtt`.

MQTT sends messages through a broker using named topics. Connect, subscribe, publish and service the network loop. QoS and packet identifiers determine delivery acknowledgements.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| coreMQTT | [Help](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L27969) | MQTT client protocol state with application-supplied transport, clock and event callbacks. |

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

- [`net\mqtt\MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28844)

  @[declare_mqttpropadd_sessionexpiry]

  **Call shape [`MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28844):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_SessionExpiry(input_pPropertyBuilder input_sessionExpiry input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-805)

  Source: [core_mqtt_serializer.h:2116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2116) · [LMX adapter: net.lm2:28833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28833) · [core_mqtt_serializer.h:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2117) · [LMX adapter: net.lm2:28833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28833)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_020adaadf5d8cbec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2117 (coremqtt: MQTTPropAdd_SessionExpiry)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2117) · [LMX adapter: net.lm2:28833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28833)

- [`net\mqtt\MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L28875)

  @[declare_mqttpropadd_willdelayinterval]

  **Call shape [`MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L28875):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_WillDelayInterval(input_pPropertyBuilder input_willDelayInterval input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1017)

  Source: [core_mqtt_serializer.h:2341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2341) · [LMX adapter: net.lm2:28864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28864) · [core_mqtt_serializer.h:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2342) · [LMX adapter: net.lm2:28864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28864)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_5d34096de6257af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2342 (coremqtt: MQTTPropAdd_WillDelayInterval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2342) · [LMX adapter: net.lm2:28864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28864)

- [`net\mqtt\MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L29965)

  @[declare_mqtt_checkconnectstatus]

  **Call shape [`MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L29965):**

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

  **C implementation:** [core_mqtt.c:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4385)

  Source: [core_mqtt.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-735) · [LMX adapter: net.lm2:29959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29959) · [core_mqtt.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-736) · [LMX adapter: net.lm2:29959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29959)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_df2fdfdc9ff9f04e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:736 (coremqtt: MQTT_CheckConnectStatus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-736) · [LMX adapter: net.lm2:29959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29959)

- [`net\mqtt\MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L28483)

  @[declare_mqtt_connect]

  **Call shape [`MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L28483):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Connect(input_pContext input_pConnectInfo input_pWillInfo input_timeoutMs input_pSessionPresent input_pPropertyBuilder input_pWillPropertyBuilder)
  ```

  **C implementation:** [core_mqtt.c:4426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4426)

  Source: [core_mqtt.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-897) · [LMX adapter: net.lm2:28462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462) · [core_mqtt.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-898) · [LMX adapter: net.lm2:28462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9c0abddd63d2f0e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:898 (coremqtt: MQTT_Connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-898) · [LMX adapter: net.lm2:28462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28462)

- [`net\mqtt\MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L29151)

  @[declare_mqtt_deserializedisconnect]

  **Call shape [`MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L29151):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeDisconnect(input_pPacket input_maxPacketSize input_pDisconnectInfo input_pPropBuffer)
  ```

  **C implementation:** [core_mqtt_serializer.c:5952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5952)

  Source: [core_mqtt_serializer.h:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3208) · [LMX adapter: net.lm2:29139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139) · [core_mqtt_serializer.h:3209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3209) · [LMX adapter: net.lm2:29139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_bd30f87c1b39ba8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3209 (coremqtt: MQTT_DeserializeDisconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3209) · [LMX adapter: net.lm2:29139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29139)

- [`net\mqtt\MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L28499)

  @[declare_mqtt_disconnect]

  **Call shape [`MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L28499):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Disconnect(input_pContext input_pPropertyBuilder input_pReasonCode)
  ```

  **C implementation:** [core_mqtt.c:5060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5060)

  Source: [core_mqtt.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1222) · [LMX adapter: net.lm2:28488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28488) · [core_mqtt.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1223) · [LMX adapter: net.lm2:28488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28488)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_8afa7f80f26697ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1223 (coremqtt: MQTT_Disconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1223) · [LMX adapter: net.lm2:28488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28488)

- [`net\mqtt\MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L29938)

  @[declare_mqtt_processloop]

  **Call shape [`MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L29938):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ProcessLoop(input_pContext)
  ```

  **C implementation:** [core_mqtt.c:5140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5140)

  Source: [core_mqtt.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1293) · [LMX adapter: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926) · [core_mqtt.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1294) · [LMX adapter: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1a5922107cc84476).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1294 (coremqtt: MQTT_ProcessLoop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1294) · [LMX adapter: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)

- [`net\mqtt\MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L29944)

  @[declare_mqtt_receiveloop]

  **Call shape [`MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L29944):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ReceiveLoop(input_pContext)
  ```

  **C implementation:** [core_mqtt.c:5167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5167)

  Source: [core_mqtt.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1368) · [LMX adapter: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926) · [core_mqtt.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1369) · [LMX adapter: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_0d2932f6e9ac996c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1369 (coremqtt: MQTT_ReceiveLoop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1369) · [LMX adapter: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)

- [`net\mqtt\MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L28914)

  @[declare_mqtt_serializeconnect]

  **Call shape [`MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L28914):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeConnect(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_remainingLength input_pFixedBuffer)
  ```

  **C implementation:** [core_mqtt_serializer.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3455)

  Source: [core_mqtt_serializer.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-931) · [LMX adapter: net.lm2:28899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899) · [core_mqtt_serializer.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-932) · [LMX adapter: net.lm2:28899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a2636d6222da806e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:932 (coremqtt: MQTT_SerializeConnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-932) · [LMX adapter: net.lm2:28899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28899)

- [`net\mqtt\MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L29205)

  @[declare_mqtt_serializedisconnect]

  **Call shape [`MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L29205):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeDisconnect(input_pDisconnectProperties input_pReasonCode input_remainingLength input_pFixedBuffer)
  ```

  **C implementation:** [core_mqtt_serializer.c:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4476)

  Source: [core_mqtt_serializer.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1641) · [LMX adapter: net.lm2:29190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190) · [core_mqtt_serializer.h:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1642) · [LMX adapter: net.lm2:29190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9ee650ab19994f55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1642 (coremqtt: MQTT_SerializeDisconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1642) · [LMX adapter: net.lm2:29190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29190)

- [`net\mqtt\MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29222)

  @[declare_mqtt_validateconnectproperties]

  **Call shape [`MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29222):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateConnectProperties(input_pPropertyBuilder input_isRequestProblemInfoSet input_pPacketMaxSizeValue)
  ```

  **C implementation:** [core_mqtt_serializer.c:5434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5434)

  Source: [core_mqtt_serializer.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2027) · [LMX adapter: net.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29210) · [core_mqtt_serializer.h:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2028) · [LMX adapter: net.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29210)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_538191ebd0e4a50f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2028 (coremqtt: MQTT_ValidateConnectProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2028) · [LMX adapter: net.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29210)

- [`net\mqtt\MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29910)

  @[declare_mqtt_validatedisconnectproperties]

  **Call shape [`MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29910):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateDisconnectProperties(input_connectSessionExpiry input_pPropertyBuilder)
  ```

  **C implementation:** [core_mqtt_serializer.c:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5877)

  Source: [core_mqtt_serializer.h:3166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3166) · [LMX adapter: net.lm2:29900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29900) · [core_mqtt_serializer.h:3167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3167) · [LMX adapter: net.lm2:29900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29900)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9c32cba12688eeba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3167 (coremqtt: MQTT_ValidateDisconnectProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3167) · [LMX adapter: net.lm2:29900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29900)

- [`net\mqtt\MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L30002)

  @[declare_mqtt_validatewillproperties]

  **Call shape [`MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L30002):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateWillProperties(input_pPropertyBuilder)
  ```

  **C implementation:** [core_mqtt_serializer.c:5081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5081)

  Source: [core_mqtt_serializer.h:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2010) · [LMX adapter: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981) · [core_mqtt_serializer.h:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2011) · [LMX adapter: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_de7bafee284594c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2011 (coremqtt: MQTT_ValidateWillProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2011) · [LMX adapter: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)

- [`net\mqtt\updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L29185)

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

  **Call shape [`updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L29185):**

  ```lm2
  net\mqtt\coremqtt\updateContextWithConnectProps(input_pPropBuilder input_pConnectProperties)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function processes the property builder and updates the connect properties
  in the MQTT context. It handles the conversion and validation of properties from
  the property builder to the connect properties structure.

  </details>

  **C implementation:** [core_mqtt_serializer.c:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3012)

  Source: [core_mqtt_serializer.h:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2481) · [LMX adapter: net.lm2:29173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29173) · [core_mqtt_serializer.h:2517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2517) · [LMX adapter: net.lm2:29173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29173)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_67837a5665a0b094).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2517 (coremqtt: updateContextWithConnectProps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2517) · [LMX adapter: net.lm2:29173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29173)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `pSessionExpiry` | Get reads the builder property at currentIndex, advances the index on success, and returns session lifetime in seconds through pSessionExpiry. |
| `pConnectInfo`, `pWillInfo`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pReasonCode` | Connection, will, or disconnect inputs and their properties determine the corresponding packet size. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Outputs receive Remaining Length and total packet size; maxPacketSize supplies the allowed maximum. All sizes are bytes. |

- [`net\mqtt\MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L29516)

  @[declare_mqttpropget_sessionexpiry]

  **Call shape [`MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L29516):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SessionExpiry(input_pPropertyBuilder input_currentIndex input_pSessionExpiry)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-623)

  Source: [core_mqtt_serializer.h:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2640) · [LMX adapter: net.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29505) · [core_mqtt_serializer.h:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2641) · [LMX adapter: net.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29505)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_37af41d7ad40d16b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2641 (coremqtt: MQTTPropGet_SessionExpiry)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2641) · [LMX adapter: net.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29505)

- [`net\mqtt\MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28894)

  @[declare_mqtt_getconnectpacketsize]

  **Call shape [`MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28894):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetConnectPacketSize(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_pRemainingLength input_pPacketSize)
  ```

  **C implementation:** [core_mqtt_serializer.c:3124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3124)

  Source: [core_mqtt_serializer.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-860) · [LMX adapter: net.lm2:28880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880) · [core_mqtt_serializer.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-861) · [LMX adapter: net.lm2:28880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1c723857b704eeea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:861 (coremqtt: MQTT_GetConnectPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-861) · [LMX adapter: net.lm2:28880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28880)

- [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29642)

  @[declare_mqtt_getdisconnectpacketsize]

  **Call shape [`MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29642):**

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

  **C implementation:** [core_mqtt_serializer.c:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4365)

  Source: [core_mqtt_serializer.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1579) · [LMX adapter: net.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627) · [core_mqtt_serializer.h:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1580) · [LMX adapter: net.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1c3e6a9551739f29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1580 (coremqtt: MQTT_GetDisconnectPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1580) · [LMX adapter: net.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29627)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`pConnectProperties` is a mutable MQTTConnectionProperties_t; MQTT_InitConnect sets its initial values.

- [`net\mqtt\MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L29921)

  @[declare_mqtt_initconnect]

  **Call shape [`MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L29921):**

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

  **C implementation:** [core_mqtt_serializer.c:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5011)

  Source: [core_mqtt_serializer.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1981) · [LMX adapter: net.lm2:29915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29915) · [core_mqtt_serializer.h:1982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1982) · [LMX adapter: net.lm2:29915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29915)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_113d7732d9142bd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1982 (coremqtt: MQTT_InitConnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1982) · [LMX adapter: net.lm2:29915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29915)

<a id="purpose-security"></a>
## Authentication and secure channel

Set the client identifier, credentials and TLS settings before connecting.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `pOptionalMqttPacketType`, `currentIndex` | The builder holds authentication properties. Add can validate them for pOptionalMqttPacketType; Get reads at currentIndex and advances it on success. |
| `authData`, `authDataLength`, `authMethod`, `authMethodLength` | Authentication data and method name are supplied with separate byte lengths. |
| `pAuthData`, `pAuthDataLen`, `pAuthMethod`, `pAuthMethodLen` | Output pointers and lengths receive the authentication data and method name from the property; text is returned together with its length. |

- [`net\mqtt\MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28587)

  @[declare_mqttpropadd_authdata]

  **Call shape [`MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28587):**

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

  **C implementation:** [core_mqtt_prop_serializer.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-941)

  Source: [core_mqtt_serializer.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2274) · [LMX adapter: net.lm2:28574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574) · [core_mqtt_serializer.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2275) · [LMX adapter: net.lm2:28574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9590823e0c0b715a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2275 (coremqtt: MQTTPropAdd_AuthData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2275) · [LMX adapter: net.lm2:28574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28574)

- [`net\mqtt\MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28604)

  @[declare_mqttpropadd_authmethod]

  **Call shape [`MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28604):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_AuthMethod(input_pPropertyBuilder input_authMethod input_authMethodLength input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-913)

  Source: [core_mqtt_serializer.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2250) · [LMX adapter: net.lm2:28591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591) · [core_mqtt_serializer.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2251) · [LMX adapter: net.lm2:28591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_d36690a449e2d66d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2251 (coremqtt: MQTTPropAdd_AuthMethod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2251) · [LMX adapter: net.lm2:28591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28591)

- [`net\mqtt\MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L29257)

  @[declare_mqttpropget_authdata]

  **Call shape [`MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L29257):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AuthData(input_pPropertyBuilder input_currentIndex input_pAuthData input_pAuthDataLen)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-763)

  Source: [core_mqtt_serializer.h:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2891) · [LMX adapter: net.lm2:29244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244) · [core_mqtt_serializer.h:2892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2892) · [LMX adapter: net.lm2:29244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_f5d4a3ead5ec06ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2892 (coremqtt: MQTTPropGet_AuthData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2892) · [LMX adapter: net.lm2:29244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29244)

- [`net\mqtt\MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L29274)

  @[declare_mqttpropget_authmethod]

  **Call shape [`MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L29274):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AuthMethod(input_pPropertyBuilder input_currentIndex input_pAuthMethod input_pAuthMethodLen)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-753)

  Source: [core_mqtt_serializer.h:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2873) · [LMX adapter: net.lm2:29261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261) · [core_mqtt_serializer.h:2874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2874) · [LMX adapter: net.lm2:29261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_66dfc5b4549f9771).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2874 (coremqtt: MQTTPropGet_AuthMethod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2874) · [LMX adapter: net.lm2:29261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29261)

<a id="purpose-subscription"></a>
## Subscriptions

A subscription associates a topic filter with message delivery; unsubscribe removes it.

| Arguments | Purpose and use |
| --- | --- |
| `pContext`, `pSubscriptionList`, `subscriptionCount`, `packetId` | The context sends subscriptionCount subscribe/unsubscribe entries from pSubscriptionList. packetId associates the request with SUBACK/UNSUBACK. |
| `pPropertyBuilder`, `pSubscribeProperties`, `pUnsubscribeProperties`, `propBuilder`, `pOptionalMqttPacketType` | Builders supply packet properties. The optional packet type lets Add check property admissibility; Validate checks the set before sending. |
| `subscriptionId`, `pSubscriptionId`, `currentIndex`, `isSubscriptionIdAvailable` | subscriptionId is added to the properties; Get returns it through pSubscriptionId and advances currentIndex. isSubscriptionIdAvailable states whether the server supports these identifiers. |
| `pRemainingLength`, `pPacketSize`, `remainingLength`, `maxPacketSize`, `pFixedBuffer` | Get calculates Remaining Length and total byte size under maxPacketSize; Serialize takes the calculated remainingLength and writes the packet to pFixedBuffer. |

- [`net\mqtt\MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28860)

  @[declare_mqttpropadd_subscriptionid]

  **Call shape [`MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28860):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_SubscriptionId(input_pPropertyBuilder input_subscriptionId input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-615)

  Source: [core_mqtt_serializer.h:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2073) · [LMX adapter: net.lm2:28848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28848) · [core_mqtt_serializer.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2074) · [LMX adapter: net.lm2:28848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28848)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_f2eeb239943134d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2074 (coremqtt: MQTTPropAdd_SubscriptionId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2074) · [LMX adapter: net.lm2:28848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28848)

- [`net\mqtt\MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L29531)

  @[declare_mqttpropget_subscriptionid]

  **Call shape [`MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L29531):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SubscriptionId(input_pPropertyBuilder input_currentIndex input_pSubscriptionId)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-820)

  Source: [core_mqtt_serializer.h:2992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2992) · [LMX adapter: net.lm2:29520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29520) · [core_mqtt_serializer.h:2993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2993) · [LMX adapter: net.lm2:29520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29520)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c647db9401085c99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2993 (coremqtt: MQTTPropGet_SubscriptionId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2993) · [LMX adapter: net.lm2:29520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29520)

- [`net\mqtt\MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29802)

  @[declare_mqtt_getsubscribepacketsize]

  **Call shape [`MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29802):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetSubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  **C implementation:** [core_mqtt_serializer.c:3537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3537)

  Source: [core_mqtt_serializer.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1006) · [LMX adapter: net.lm2:29786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786) · [core_mqtt_serializer.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1007) · [LMX adapter: net.lm2:29786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9a79bd3e8d2cd692).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1007 (coremqtt: MQTT_GetSubscribePacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1007) · [LMX adapter: net.lm2:29786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29786)

- [`net\mqtt\MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29822)

  @[declare_mqtt_getunsubscribepacketsize]

  **Call shape [`MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29822):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetUnsubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  **C implementation:** [core_mqtt_serializer.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3728)

  Source: [core_mqtt_serializer.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1146) · [LMX adapter: net.lm2:29806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806) · [core_mqtt_serializer.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1147) · [LMX adapter: net.lm2:29806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a7215df37926e9d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1147 (coremqtt: MQTT_GetUnsubscribePacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1147) · [LMX adapter: net.lm2:29806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29806)

- [`net\mqtt\MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L29759)

  @[declare_mqtt_serializesubscribe]

  **Call shape [`MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L29759):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeSubscribe(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  **C implementation:** [core_mqtt_serializer.c:3604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3604)

  Source: [core_mqtt_serializer.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1081) · [LMX adapter: net.lm2:29742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742) · [core_mqtt_serializer.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1082) · [LMX adapter: net.lm2:29742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_265485ba9a9cc30f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1082 (coremqtt: MQTT_SerializeSubscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1082) · [LMX adapter: net.lm2:29742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29742)

- [`net\mqtt\MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L29781)

  @[declare_mqtt_serializeunsubscribe]

  **Call shape [`MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L29781):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeUnsubscribe(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  **C implementation:** [core_mqtt_serializer.c:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3852)

  Source: [core_mqtt_serializer.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1231) · [LMX adapter: net.lm2:29763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763) · [core_mqtt_serializer.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1232) · [LMX adapter: net.lm2:29763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c4646e035c9f179a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1232 (coremqtt: MQTT_SerializeUnsubscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1232) · [LMX adapter: net.lm2:29763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29763)

- [`net\mqtt\MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L28535)

  @[declare_mqtt_subscribe]

  **Call shape [`MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L28535):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Subscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
  ```

  **C implementation:** [core_mqtt.c:4659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4659)

  Source: [core_mqtt.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-972) · [LMX adapter: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-974) · [LMX adapter: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_03699fb2de384032).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:974 (coremqtt: MQTT_Subscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-974) · [LMX adapter: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521)

- [`net\mqtt\MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L28545)

  @[declare_mqtt_unsubscribe]

  **Call shape [`MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L28545):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Unsubscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
  ```

  **C implementation:** [core_mqtt.c:4993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4993)

  Source: [core_mqtt.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1168) · [LMX adapter: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521) · [core_mqtt.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1169) · [LMX adapter: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_24bb9501aa341744).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1169 (coremqtt: MQTT_Unsubscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1169) · [LMX adapter: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28521)

- [`net\mqtt\MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L28410)

  @[declare_mqtt_validatesubscribeproperties]

  **Call shape [`MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L28410):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateSubscribeProperties(input_isSubscriptionIdAvailable input_propBuilder)
  ```

  **C implementation:** [core_mqtt_serializer.c:5489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5489)

  Source: [core_mqtt_serializer.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2476) · [LMX adapter: net.lm2:28402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28402) · [core_mqtt_serializer.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2477) · [LMX adapter: net.lm2:28402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28402)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b0dfb4fc79c2b83c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2477 (coremqtt: MQTT_ValidateSubscribeProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2477) · [LMX adapter: net.lm2:28402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28402)

- [`net\mqtt\MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L29995)

  @[declare_mqtt_validateunsubscribeproperties]

  **Call shape [`MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L29995):**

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

  **C implementation:** [core_mqtt_serializer.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3796)

  Source: [core_mqtt_serializer.h:3106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3106) · [LMX adapter: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981) · [core_mqtt_serializer.h:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3107) · [LMX adapter: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_3e23495357a397c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3107 (coremqtt: MQTT_ValidateUnsubscribeProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3107) · [LMX adapter: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)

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

- [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L28829)

  @[declare_mqttpropadd_messageexpiry]

  **Call shape [`MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L28829):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_MessageExpiry(input_pPropertyBuilder input_messageExpiry input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1004)

  Source: [core_mqtt_serializer.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2319) · [LMX adapter: net.lm2:28818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28818) · [core_mqtt_serializer.h:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2320) · [LMX adapter: net.lm2:28818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28818)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_2c930bdfdfc96837).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2320 (coremqtt: MQTTPropAdd_MessageExpiry)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2320) · [LMX adapter: net.lm2:28818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28818)

- [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L28690)

  @[declare_mqttpropadd_payloadformat]

  **Call shape [`MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L28690):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_PayloadFormat(input_pPropertyBuilder input_payloadFormat input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-989)

  Source: [core_mqtt_serializer.h:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2297) · [LMX adapter: net.lm2:28678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28678) · [core_mqtt_serializer.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2298) · [LMX adapter: net.lm2:28678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28678)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b7dfa846bf6e3535).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2298 (coremqtt: MQTTPropAdd_PayloadFormat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2298) · [LMX adapter: net.lm2:28678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28678)

- [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28655)

  @[declare_mqttpropadd_responsetopic]

  **Call shape [`MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28655):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ResponseTopic(input_pPropertyBuilder input_responseTopic input_responseTopicLength input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1055)

  Source: [core_mqtt_serializer.h:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2386) · [LMX adapter: net.lm2:28642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642) · [core_mqtt_serializer.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2387) · [LMX adapter: net.lm2:28642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_62aad1d266c3c4bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2387 (coremqtt: MQTTPropAdd_ResponseTopic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2387) · [LMX adapter: net.lm2:28642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28642)

- [`net\mqtt\MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28798)

  @[declare_mqttpropadd_topicalias]

  **Call shape [`MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28798):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_TopicAlias(input_pPropertyBuilder input_topicAlias input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1030)

  Source: [core_mqtt_serializer.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2363) · [LMX adapter: net.lm2:28787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28787) · [core_mqtt_serializer.h:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2364) · [LMX adapter: net.lm2:28787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28787)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_ad3351b550a5c591).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2364 (coremqtt: MQTTPropAdd_TopicAlias)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2364) · [LMX adapter: net.lm2:28787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28787)

- [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28783)

  @[declare_mqttpropadd_topicaliasmax]

  **Call shape [`MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28783):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_TopicAliasMax(input_pPropertyBuilder input_topicAliasMax input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-869)

  Source: [core_mqtt_serializer.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2183) · [LMX adapter: net.lm2:28772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28772) · [core_mqtt_serializer.h:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2184) · [LMX adapter: net.lm2:28772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28772)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c776ab01a844035e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2184 (coremqtt: MQTTPropAdd_TopicAliasMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2184) · [LMX adapter: net.lm2:28772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28772)

- [`net\mqtt\MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L28341)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L28341):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CalculateStatePublish(input_opType input_qos)
  ```

  **C implementation:** [core_mqtt_state.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-851)

  Source: [core_mqtt_state.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-96) · [LMX adapter: net.lm2:28333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28333) · [core_mqtt_state.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-100) · [LMX adapter: net.lm2:28333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28333)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a4fb5bb74c01c85d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:100 (coremqtt: MQTT_CalculateStatePublish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-100) · [LMX adapter: net.lm2:28333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28333)

- [`net\mqtt\MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L29112)

  @[declare_mqtt_deserializepublish]

  **Call shape [`MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L29112):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializePublish(input_pIncomingPacket input_pPacketId input_pPublishInfo input_propBuffer input_maxPacketSize input_topicAliasMax)
  ```

  **C implementation:** [core_mqtt_serializer.c:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4625)

  Source: [core_mqtt_serializer.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1785) · [LMX adapter: net.lm2:29096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096) · [core_mqtt_serializer.h:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1786) · [LMX adapter: net.lm2:29096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_69ffa011f7f90bc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1786 (coremqtt: MQTT_DeserializePublish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1786) · [LMX adapter: net.lm2:29096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29096)

- [`net\mqtt\MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L28382)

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

  **Call shape [`MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L28382):**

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

  **C implementation:** [core_mqtt.c:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5222)

  Source: [core_mqtt.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1383) · [LMX adapter: net.lm2:28362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28362) · [core_mqtt.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1431) · [LMX adapter: net.lm2:28362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28362)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_629031c47f1f59fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1431 (coremqtt: MQTT_MatchTopic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1431) · [LMX adapter: net.lm2:28362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28362)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mqtt_topic_filter.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mqtt_topic_filter.lm3&lang=en&ref=main#line-1)

- [`net\mqtt\MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L28516)

  @[declare_mqtt_publish]

  **Call shape [`MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L28516):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Publish(input_pContext input_pPublishInfo input_packetId input_pPropertyBuilder)
  ```

  **C implementation:** [core_mqtt.c:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4731)

  Source: [core_mqtt.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1052) · [LMX adapter: net.lm2:28504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504) · [core_mqtt.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1053) · [LMX adapter: net.lm2:28504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_e77f66c41ce981fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1053 (coremqtt: MQTT_Publish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1053) · [LMX adapter: net.lm2:28504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28504)

- [`net\mqtt\MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L28927)

  @[declare_mqtt_publishtoresend]

  **Call shape [`MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L28927):**

  ```lm2
  net\mqtt\coremqtt\MQTT_PublishToResend(input_pMqttContext input_pCursor)
  ```

  **C implementation:** [core_mqtt_state.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1120)

  Source: [core_mqtt_state.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-283) · [LMX adapter: net.lm2:28919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28919) · [core_mqtt_state.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-284) · [LMX adapter: net.lm2:28919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28919)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c7ab69fbaf6e928b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:284 (coremqtt: MQTT_PublishToResend)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-284) · [LMX adapter: net.lm2:28919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28919)

- [`net\mqtt\MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L29702)

  @[declare_mqtt_serializepublish]

  **Call shape [`MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L29702):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublish(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  **C implementation:** [core_mqtt_serializer.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3981)

  Source: [core_mqtt_serializer.h:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1374) · [LMX adapter: net.lm2:29687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687) · [core_mqtt_serializer.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1375) · [LMX adapter: net.lm2:29687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_6aa76bec08a441b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1375 (coremqtt: MQTT_SerializePublish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1375) · [LMX adapter: net.lm2:29687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29687)

- [`net\mqtt\MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L29682)

  @[declare_mqtt_serializepublishheader]

  **Call shape [`MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L29682):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublishHeader(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer input_pHeaderSize)
  ```

  **C implementation:** [core_mqtt_serializer.c:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4086)

  Source: [core_mqtt_serializer.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1479) · [LMX adapter: net.lm2:29665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665) · [core_mqtt_serializer.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1480) · [LMX adapter: net.lm2:29665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_ea8ea10bc5c8b4b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1480 (coremqtt: MQTT_SerializePublishHeader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1480) · [LMX adapter: net.lm2:29665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29665)

- [`net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L29719)

  @[declare_mqtt_serializepublishheaderwithouttopic]

  **Call shape [`MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L29719):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublishHeaderWithoutTopic(input_pPublishInfo input_remainingLength input_pBuffer input_headerSize)
  ```

  **C implementation:** [core_mqtt_serializer.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-916)

  Source: [core_mqtt_serializer.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1395) · [LMX adapter: net.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707) · [core_mqtt_serializer.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1396) · [LMX adapter: net.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_938530d19bceb4f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1396 (coremqtt: MQTT_SerializePublishHeaderWithoutTopic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1396) · [LMX adapter: net.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29707)

- [`net\mqtt\MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L29866)

  @[declare_mqtt_updateduplicatepublishflag]

  **Call shape [`MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L29866):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateDuplicatePublishFlag(input_pHeader input_set)
  ```

  **C implementation:** [core_mqtt_serializer.c:4924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4924)

  Source: [core_mqtt_serializer.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1963) · [LMX adapter: net.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29858) · [core_mqtt_serializer.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1964) · [LMX adapter: net.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29858)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_bcd4ef9be2a65be0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1964 (coremqtt: MQTT_UpdateDuplicatePublishFlag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1964) · [LMX adapter: net.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29858)

- [`net\mqtt\MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L29020)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L29020):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateStatePublish(input_pMqttContext input_packetId input_opType input_qos input_pNewState)
  ```

  **C implementation:** [core_mqtt_state.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-880)

  Source: [core_mqtt_state.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-118) · [LMX adapter: net.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006) · [core_mqtt_state.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-122) · [LMX adapter: net.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1e182755fee5f5cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:122 (coremqtt: MQTT_UpdateStatePublish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-122) · [LMX adapter: net.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29006)

- [`net\mqtt\MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L29988)

  @[declare_mqtt_validatepublishackproperties]

  **Call shape [`MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L29988):**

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

  **C implementation:** [core_mqtt_serializer.c:5747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5747)

  Source: [core_mqtt_serializer.h:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3094) · [LMX adapter: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981) · [core_mqtt_serializer.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3095) · [LMX adapter: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_d0381a9f9e922e05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3095 (coremqtt: MQTT_ValidatePublishAckProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3095) · [LMX adapter: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29981)

- [`net\mqtt\MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L29737)

  @[declare_mqtt_validatepublishparams]

  **Call shape [`MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L29737):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishParams(input_pPublishInfo input_retainAvailable input_maxQos input_topicAlias input_maxPacketSize)
  ```

  **C implementation:** [core_mqtt_serializer.c:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5687)

  Source: [core_mqtt_serializer.h:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3078) · [LMX adapter: net.lm2:29724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724) · [core_mqtt_serializer.h:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3079) · [LMX adapter: net.lm2:29724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b41a2e035354b90f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3079 (coremqtt: MQTT_ValidatePublishParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3079) · [LMX adapter: net.lm2:29724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29724)

- [`net\mqtt\MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L29895)

  @[declare_mqtt_validatepublishproperties]

  **Call shape [`MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L29895):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishProperties(input_serverTopicAliasMax input_propBuilder input_topicAlias)
  ```

  **C implementation:** [core_mqtt_serializer.c:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5586)

  Source: [core_mqtt_serializer.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3035) · [LMX adapter: net.lm2:29885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29885) · [core_mqtt_serializer.h:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3036) · [LMX adapter: net.lm2:29885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29885)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_3be22df7f6a27719).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3036 (coremqtt: MQTT_ValidatePublishProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3036) · [LMX adapter: net.lm2:29885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29885)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `currentIndex` | Property source and read index; Get advances the index after successful extraction. |
| `pMessageExpiry`, `pPayloadFormat`, `pResponseTopic`, `pResponseTopicLength`, `pTopicAlias`, `pTopicAliasMax` | Outputs receive message lifetime in seconds, format indicator, response topic with byte length, topic alias, or its maximum value. |
| `pPublishInfo`, `pPublishProperties`, `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Publication information and properties are size-calculation inputs; pointers receive Remaining Length and total size. maxPacketSize is the byte limit. |

- [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L29501)

  @[declare_mqttpropget_messageexpiryinterval]

  **Call shape [`MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L29501):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MessageExpiryInterval(input_pPropertyBuilder input_currentIndex input_pMessageExpiry)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-782)

  Source: [core_mqtt_serializer.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2924) · [LMX adapter: net.lm2:29490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29490) · [core_mqtt_serializer.h:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2925) · [LMX adapter: net.lm2:29490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29490)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_6c4768da95a75b52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2925 (coremqtt: MQTTPropGet_MessageExpiryInterval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2925) · [LMX adapter: net.lm2:29490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29490)

- [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L29562)

  @[declare_mqttpropget_payloadformatindicator]

  **Call shape [`MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L29562):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_PayloadFormatIndicator(input_pPropertyBuilder input_currentIndex input_pPayloadFormat)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-773)

  Source: [core_mqtt_serializer.h:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2908) · [LMX adapter: net.lm2:29551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29551) · [core_mqtt_serializer.h:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2909) · [LMX adapter: net.lm2:29551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29551)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_8b36683648f32e7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2909 (coremqtt: MQTTPropGet_PayloadFormatIndicator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2909) · [LMX adapter: net.lm2:29551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29551)

- [`net\mqtt\MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L29376)

  @[declare_mqttpropget_responsetopic]

  **Call shape [`MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L29376):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ResponseTopic(input_pPropertyBuilder input_currentIndex input_pResponseTopic input_pResponseTopicLength)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-800)

  Source: [core_mqtt_serializer.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2957) · [LMX adapter: net.lm2:29363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363) · [core_mqtt_serializer.h:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2958) · [LMX adapter: net.lm2:29363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_718501402e74148a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2958 (coremqtt: MQTTPropGet_ResponseTopic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2958) · [LMX adapter: net.lm2:29363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29363)

- [`net\mqtt\MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L29470)

  @[declare_mqttpropget_topicalias]

  **Call shape [`MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L29470):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_TopicAlias(input_pPropertyBuilder input_currentIndex input_pTopicAlias)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-791)

  Source: [core_mqtt_serializer.h:2940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2940) · [LMX adapter: net.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29459) · [core_mqtt_serializer.h:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2941) · [LMX adapter: net.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29459)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_51b14ea12f0a4d41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2941 (coremqtt: MQTTPropGet_TopicAlias)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2941) · [LMX adapter: net.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29459)

- [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L29455)

  @[declare_mqttpropget_topicaliasmax]

  **Call shape [`MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L29455):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_TopicAliasMax(input_pPropertyBuilder input_currentIndex input_pTopicAliasMax)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-678)

  Source: [core_mqtt_serializer.h:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2738) · [LMX adapter: net.lm2:29444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29444) · [core_mqtt_serializer.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2739) · [LMX adapter: net.lm2:29444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29444)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_50ab2678c1a342fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2739 (coremqtt: MQTTPropGet_TopicAliasMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2739) · [LMX adapter: net.lm2:29444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29444)

- [`net\mqtt\MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29660)

  @[declare_mqtt_getpublishpacketsize]

  **Call shape [`MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29660):**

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

  **C implementation:** [core_mqtt_serializer.c:3921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-3921)

  Source: [core_mqtt_serializer.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1299) · [LMX adapter: net.lm2:29647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647) · [core_mqtt_serializer.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1300) · [LMX adapter: net.lm2:29647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_61316868c9086e7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1300 (coremqtt: MQTT_GetPublishPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1300) · [LMX adapter: net.lm2:29647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29647)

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

- [`net\mqtt\MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28621)

  @[declare_mqttpropadd_contenttype]

  **Call shape [`MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28621):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ContentType(input_pPropertyBuilder input_contentType input_contentTypeLength input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1126)

  Source: [core_mqtt_serializer.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2433) · [LMX adapter: net.lm2:28608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608) · [core_mqtt_serializer.h:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2434) · [LMX adapter: net.lm2:28608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_2a3ca48202837f0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2434 (coremqtt: MQTTPropAdd_ContentType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2434) · [LMX adapter: net.lm2:28608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28608)

- [`net\mqtt\MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28673)

  @[declare_mqttpropadd_correlationdata]

  **Call shape [`MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28673):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_CorrelationData(input_pPropertyBuilder input_pCorrelationData input_correlationLength input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1098)

  Source: [core_mqtt_serializer.h:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2409) · [LMX adapter: net.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660) · [core_mqtt_serializer.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2410) · [LMX adapter: net.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_d743d891e5e74115).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2410 (coremqtt: MQTTPropAdd_CorrelationData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2410) · [LMX adapter: net.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28660)

- [`net\mqtt\MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28814)

  @[declare_mqttpropadd_maxpacketsize]

  **Call shape [`MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28814):**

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

  **C implementation:** [core_mqtt_prop_serializer.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-844)

  Source: [core_mqtt_serializer.h:2161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2161) · [LMX adapter: net.lm2:28803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28803) · [core_mqtt_serializer.h:2162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2162) · [LMX adapter: net.lm2:28803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28803)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_8ff26d4df14604b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2162 (coremqtt: MQTTPropAdd_MaxPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2162) · [LMX adapter: net.lm2:28803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28803)

- [`net\mqtt\MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28638)

  @[declare_mqttpropadd_reasonstring]

  **Call shape [`MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28638):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ReasonString(input_pPropertyBuilder input_pReasonString input_reasonStringLength input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-1154)

  Source: [core_mqtt_serializer.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2457) · [LMX adapter: net.lm2:28625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625) · [core_mqtt_serializer.h:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2458) · [LMX adapter: net.lm2:28625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a6358408d2ebaee5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2458 (coremqtt: MQTTPropAdd_ReasonString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2458) · [LMX adapter: net.lm2:28625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28625)

- [`net\mqtt\MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28768)

  @[declare_mqttpropadd_receivemax]

  **Call shape [`MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28768):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ReceiveMax(input_pPropertyBuilder input_receiveMax input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-819)

  Source: [core_mqtt_serializer.h:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2139) · [LMX adapter: net.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28756) · [core_mqtt_serializer.h:2140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2140) · [LMX adapter: net.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28756)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_2f2fc5cf39ceddfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2140 (coremqtt: MQTTPropAdd_ReceiveMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2140) · [LMX adapter: net.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28756)

- [`net\mqtt\MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L28705)

  @[declare_mqttpropadd_requestprobinfo]

  **Call shape [`MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L28705):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_RequestProbInfo(input_pPropertyBuilder input_requestProblemInfo input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-898)

  Source: [core_mqtt_serializer.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2227) · [LMX adapter: net.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28694) · [core_mqtt_serializer.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2228) · [LMX adapter: net.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28694)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b537bf9daa59358a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2228 (coremqtt: MQTTPropAdd_RequestProbInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2228) · [LMX adapter: net.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28694)

- [`net\mqtt\MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L28720)

  @[declare_mqttpropadd_requestrespinfo]

  **Call shape [`MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L28720):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_RequestRespInfo(input_pPropertyBuilder input_requestResponseInfo input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-883)

  Source: [core_mqtt_serializer.h:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2205) · [LMX adapter: net.lm2:28709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28709) · [core_mqtt_serializer.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2206) · [LMX adapter: net.lm2:28709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28709)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_0e6d8357c5b44597).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2206 (coremqtt: MQTTPropAdd_RequestRespInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2206) · [LMX adapter: net.lm2:28709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28709)

- [`net\mqtt\MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28736)

  @[declare_mqttpropadd_userprop]

  **Call shape [`MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28736):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_UserProp(input_pPropertyBuilder input_userProperty input_pOptionalMqttPacketType)
  ```

  **C implementation:** [core_mqtt_prop_serializer.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=en#line-694)

  Source: [core_mqtt_serializer.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2095) · [LMX adapter: net.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28725) · [core_mqtt_serializer.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2096) · [LMX adapter: net.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28725)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_30ec8b5e42c644d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2096 (coremqtt: MQTTPropAdd_UserProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2096) · [LMX adapter: net.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28725)

- [`net\mqtt\MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28328)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28328):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CalculateStateAck(input_packetType input_opType input_qos)
  ```

  **C implementation:** [core_mqtt_state.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-654)

  Source: [core_mqtt_state.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-158) · [LMX adapter: net.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28318) · [core_mqtt_state.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-162) · [LMX adapter: net.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28318)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_7c8d14d19559ee84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:162 (coremqtt: MQTT_CalculateStateAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-162) · [LMX adapter: net.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28318)

- [`net\mqtt\MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L29134)

  @[declare_mqtt_deserializeack]

  **Call shape [`MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L29134):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeAck(input_pIncomingPacket input_pPacketId input_pReasonCode input_pPropBuffer input_pConnectProperties)
  ```

  **C implementation:** [core_mqtt_serializer.c:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4747)

  Source: [core_mqtt_serializer.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1837) · [LMX adapter: net.lm2:29117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117) · [core_mqtt_serializer.h:1838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1838) · [LMX adapter: net.lm2:29117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9364256606c4f124).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1838 (coremqtt: MQTT_DeserializeAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1838) · [LMX adapter: net.lm2:29117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29117)

- [`net\mqtt\MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L29058)

  @[declare_mqtt_deserializeconnack]

  **Call shape [`MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L29058):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeConnAck(input_pIncomingPacket input_pSessionPresent input_pPropBuffer input_pConnectProperties)
  ```

  **C implementation:** [core_mqtt_serializer.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4677)

  Source: [core_mqtt_serializer.h:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1857) · [LMX adapter: net.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044) · [core_mqtt_serializer.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1858) · [LMX adapter: net.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c2e44f110d6ae810).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1858 (coremqtt: MQTT_DeserializeConnAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1858) · [LMX adapter: net.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29044)

- [`net\mqtt\MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L29932)

  @[declare_mqtt_ping]

  **Call shape [`MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L29932):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Ping(input_pContext)
  ```

  **C implementation:** [core_mqtt.c:4904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4904)

  Source: [core_mqtt.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1094) · [LMX adapter: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926) · [core_mqtt.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1095) · [LMX adapter: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_a331a14a130a92ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1095 (coremqtt: MQTT_Ping)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1095) · [LMX adapter: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29926)

- [`net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L28397)

  @[declare_mqtt_processincomingpackettypeandlength]

  **Call shape [`MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L28397):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ProcessIncomingPacketTypeAndLength(input_pBuffer input_pIndex input_pIncomingPacket)
  ```

  **C implementation:** [core_mqtt_serializer.c:4953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4953)

  Source: [core_mqtt_serializer.h:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1948) · [LMX adapter: net.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28387) · [core_mqtt_serializer.h:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1949) · [LMX adapter: net.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28387)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_c7d4d4533a225913).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1949 (coremqtt: MQTT_ProcessIncomingPacketTypeAndLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1949) · [LMX adapter: net.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28387)

- [`net\mqtt\MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L28942)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L28942):**

  ```lm2
  net\mqtt\coremqtt\MQTT_PubrelToResend(input_pMqttContext input_pCursor input_pState)
  ```

  **C implementation:** [core_mqtt_state.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1084)

  Source: [core_mqtt_state.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-208) · [LMX adapter: net.lm2:28932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28932) · [core_mqtt_state.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-212) · [LMX adapter: net.lm2:28932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28932)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_33f9218425ddcd0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:212 (coremqtt: MQTT_PubrelToResend)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-212) · [LMX adapter: net.lm2:28932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28932)

- [`net\mqtt\MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L28967)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L28967):**

  ```lm2
  net\mqtt\coremqtt\MQTT_RemoveStateRecord(input_pMqttContext input_packetId)
  ```

  **C implementation:** [core_mqtt_state.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-954)

  Source: [core_mqtt_state.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-139) · [LMX adapter: net.lm2:28959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28959) · [core_mqtt_state.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-143) · [LMX adapter: net.lm2:28959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28959)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_e79566c946346920).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:143 (coremqtt: MQTT_RemoveStateRecord)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-143) · [LMX adapter: net.lm2:28959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28959)

- [`net\mqtt\MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L29001)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L29001):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ReserveState(input_pMqttContext input_packetId input_qos)
  ```

  **C implementation:** [core_mqtt_state.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-822)

  Source: [core_mqtt_state.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-77) · [LMX adapter: net.lm2:28991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28991) · [core_mqtt_state.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-81) · [LMX adapter: net.lm2:28991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28991)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_25cd881128422a01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:81 (coremqtt: MQTT_ReserveState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-81) · [LMX adapter: net.lm2:28991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28991)

- [`net\mqtt\MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L29039)

  @[declare_mqtt_serializeack]

  **Call shape [`MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L29039):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeAck(input_pFixedBuffer input_packetType input_packetId input_pAckProperties input_pReasonCode)
  ```

  **C implementation:** [core_mqtt_serializer.c:4295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4295)

  Source: [core_mqtt_serializer.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1534) · [LMX adapter: net.lm2:29025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025) · [core_mqtt_serializer.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1535) · [LMX adapter: net.lm2:29025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_444d9d9c84ecc699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1535 (coremqtt: MQTT_SerializeAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1535) · [LMX adapter: net.lm2:29025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29025)

- [`net\mqtt\MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29880)

  @[declare_mqtt_serializemqttvec]

  **Call shape [`MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29880):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeMQTTVec(input_pAllocatedMem input_pVec)
  ```

  **C implementation:** [core_mqtt.c:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5587)

  Source: [core_mqtt.h:1664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1664) · [LMX adapter: net.lm2:29871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29871) · [core_mqtt.h:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1665) · [LMX adapter: net.lm2:29871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29871)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_27b90dde8054491a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1665 (coremqtt: MQTT_SerializeMQTTVec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1665) · [LMX adapter: net.lm2:29871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29871)

- [`net\mqtt\MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L29976)

  @[declare_mqtt_serializepingreq]

  **Call shape [`MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L29976):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePingreq(input_pFixedBuffer)
  ```

  **C implementation:** [core_mqtt_serializer.c:4582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4582)

  Source: [core_mqtt_serializer.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1714) · [LMX adapter: net.lm2:29970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29970) · [core_mqtt_serializer.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1715) · [LMX adapter: net.lm2:29970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29970)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_0689370d10704bef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1715 (coremqtt: MQTT_SerializePingreq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1715) · [LMX adapter: net.lm2:29970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29970)

- [`net\mqtt\MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L29239)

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

  **Call shape [`MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L29239):**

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

  **C implementation:** [core_mqtt_prop_deserializer.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-448)

  Source: [core_mqtt_serializer.h:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2545) · [LMX adapter: net.lm2:29227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29227) · [core_mqtt_serializer.h:2611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2611) · [LMX adapter: net.lm2:29227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29227)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_4d65f54fae9159ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2611 (coremqtt: MQTT_SkipNextProperty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2611) · [LMX adapter: net.lm2:29227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29227)

- [`net\mqtt\MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L28134)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L28134):**

  ```lm2
  net\mqtt\coremqtt\MQTT_State_strerror(input_state)
  ```

  **C implementation:** [core_mqtt_state.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1150)

  Source: [core_mqtt_state.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-297) · [LMX adapter: net.lm2:28128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28128) · [core_mqtt_state.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-301) · [LMX adapter: net.lm2:28128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28128)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_bda955c889a987e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:301 (coremqtt: MQTT_State_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-301) · [LMX adapter: net.lm2:28128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28128)

- [`net\mqtt\MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L28217)

  @[declare_mqtt_status_strerror]

  **Call shape [`MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L28217):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Status_strerror(input_status)
  ```

  **C implementation:** [core_mqtt.c:5467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5467)

  Source: [core_mqtt.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1633) · [LMX adapter: net.lm2:28211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28211) · [core_mqtt.h:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1634) · [LMX adapter: net.lm2:28211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28211)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_e18f22aa6bc5b44f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1634 (coremqtt: MQTT_Status_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1634) · [LMX adapter: net.lm2:28211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28211)

- [`net\mqtt\MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28986)

  DOXYGEN_IGNORE Doxygen should ignore this definition, this function is private.

  **Call shape [`MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28986):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateStateAck(input_pMqttContext input_packetId input_packetType input_opType input_pNewState)
  ```

  **C implementation:** [core_mqtt_state.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=en#line-1002)

  Source: [core_mqtt_state.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-183) · [LMX adapter: net.lm2:28972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972) · [core_mqtt_state.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-187) · [LMX adapter: net.lm2:28972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_636a1cb2ae4111e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_state.h:187 (coremqtt: MQTT_UpdateStateAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=en#line-187) · [LMX adapter: net.lm2:28972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28972)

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

- [`net\mqtt\MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L29291)

  @[declare_mqttpropget_assignedclientid]

  **Call shape [`MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L29291):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AssignedClientId(input_pPropertyBuilder input_currentIndex input_pClientId input_pClientIdLength)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-668)

  Source: [core_mqtt_serializer.h:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2721) · [LMX adapter: net.lm2:29278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278) · [core_mqtt_serializer.h:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2722) · [LMX adapter: net.lm2:29278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_4df13b8cc858d3dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2722 (coremqtt: MQTTPropGet_AssignedClientId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2722) · [LMX adapter: net.lm2:29278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29278)

- [`net\mqtt\MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L29308)

  @[declare_mqttpropget_contenttype]

  **Call shape [`MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L29308):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ContentType(input_pPropertyBuilder input_currentIndex input_pContentType input_pContentTypeLength)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-872)

  Source: [core_mqtt_serializer.h:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3014) · [LMX adapter: net.lm2:29295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295) · [core_mqtt_serializer.h:3015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3015) · [LMX adapter: net.lm2:29295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_1bce9e276fbf2c61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3015 (coremqtt: MQTTPropGet_ContentType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3015) · [LMX adapter: net.lm2:29295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29295)

- [`net\mqtt\MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L29325)

  @[declare_mqttpropget_correlationdata]

  **Call shape [`MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L29325):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_CorrelationData(input_pPropertyBuilder input_currentIndex input_pCorrelationData input_pCorrelationDataLength)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-810)

  Source: [core_mqtt_serializer.h:2975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2975) · [LMX adapter: net.lm2:29312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312) · [core_mqtt_serializer.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2976) · [LMX adapter: net.lm2:29312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_994fcabe5bca3fc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2976 (coremqtt: MQTTPropGet_CorrelationData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2976) · [LMX adapter: net.lm2:29312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29312)

- [`net\mqtt\MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29486)

  @[declare_mqttpropget_maxpacketsize]

  **Call shape [`MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29486):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MaxPacketSize(input_pPropertyBuilder input_currentIndex input_pMaxPacketSize)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-659)

  Source: [core_mqtt_serializer.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2704) · [LMX adapter: net.lm2:29475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29475) · [core_mqtt_serializer.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2705) · [LMX adapter: net.lm2:29475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29475)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_313dd111494ea9cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2705 (coremqtt: MQTTPropGet_MaxPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2705) · [LMX adapter: net.lm2:29475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29475)

- [`net\mqtt\MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L29547)

  @[declare_mqttpropget_maxqos]

  **Call shape [`MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L29547):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MaxQos(input_pPropertyBuilder input_currentIndex input_pMaxQos)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-641)

  Source: [core_mqtt_serializer.h:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2672) · [LMX adapter: net.lm2:29536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29536) · [core_mqtt_serializer.h:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2673) · [LMX adapter: net.lm2:29536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29536)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_afeb82016f0cac8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2673 (coremqtt: MQTTPropGet_MaxQos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2673) · [LMX adapter: net.lm2:29536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29536)

- [`net\mqtt\MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L29342)

  @[declare_mqttpropget_reasonstring]

  **Call shape [`MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L29342):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ReasonString(input_pPropertyBuilder input_currentIndex input_pReasonString input_pReasonStringLength)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-687)

  Source: [core_mqtt_serializer.h:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2755) · [LMX adapter: net.lm2:29329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329) · [core_mqtt_serializer.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2756) · [LMX adapter: net.lm2:29329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_af2ceab6c9c14cd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2756 (coremqtt: MQTTPropGet_ReasonString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2756) · [LMX adapter: net.lm2:29329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29329)

- [`net\mqtt\MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L29425)

  @[declare_mqttpropget_receivemax]

  **Call shape [`MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L29425):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ReceiveMax(input_pPropertyBuilder input_currentIndex input_pReceiveMax)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-632)

  Source: [core_mqtt_serializer.h:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2656) · [LMX adapter: net.lm2:29414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29414) · [core_mqtt_serializer.h:2657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2657) · [LMX adapter: net.lm2:29414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29414)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_ceb36551d122890d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2657 (coremqtt: MQTTPropGet_ReceiveMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2657) · [LMX adapter: net.lm2:29414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29414)

- [`net\mqtt\MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L29359)

  @[declare_mqttpropget_responseinfo]

  **Call shape [`MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L29359):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ResponseInfo(input_pPropertyBuilder input_currentIndex input_pResponseInfo input_pResponseInfoLength)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-733)

  Source: [core_mqtt_serializer.h:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2837) · [LMX adapter: net.lm2:29346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346) · [core_mqtt_serializer.h:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2838) · [LMX adapter: net.lm2:29346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_7085adc8c382cab7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2838 (coremqtt: MQTTPropGet_ResponseInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2838) · [LMX adapter: net.lm2:29346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29346)

- [`net\mqtt\MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L29577)

  @[declare_mqttpropget_retainavailable]

  **Call shape [`MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L29577):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_RetainAvailable(input_pPropertyBuilder input_currentIndex input_pRetainAvailable)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-650)

  Source: [core_mqtt_serializer.h:2688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2688) · [LMX adapter: net.lm2:29566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29566) · [core_mqtt_serializer.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2689) · [LMX adapter: net.lm2:29566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29566)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_4df11d3c4cb3970e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2689 (coremqtt: MQTTPropGet_RetainAvailable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2689) · [LMX adapter: net.lm2:29566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29566)

- [`net\mqtt\MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L29440)

  @[declare_mqttpropget_serverkeepalive]

  **Call shape [`MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L29440):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ServerKeepAlive(input_pPropertyBuilder input_currentIndex input_pServerKeepAlive)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-724)

  Source: [core_mqtt_serializer.h:2820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2820) · [LMX adapter: net.lm2:29429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29429) · [core_mqtt_serializer.h:2821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2821) · [LMX adapter: net.lm2:29429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29429)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_de796e6810948947).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2821 (coremqtt: MQTTPropGet_ServerKeepAlive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2821) · [LMX adapter: net.lm2:29429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29429)

- [`net\mqtt\MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L29393)

  @[declare_mqttpropget_serverref]

  **Call shape [`MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L29393):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ServerRef(input_pPropertyBuilder input_currentIndex input_pServerRef input_pServerRefLength)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-743)

  Source: [core_mqtt_serializer.h:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2855) · [LMX adapter: net.lm2:29380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380) · [core_mqtt_serializer.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2856) · [LMX adapter: net.lm2:29380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_fa824fe3a138a975).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2856 (coremqtt: MQTTPropGet_ServerRef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2856) · [LMX adapter: net.lm2:29380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29380)

- [`net\mqtt\MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L29592)

  @[declare_mqttpropget_sharedsubavailable]

  **Call shape [`MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L29592):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SharedSubAvailable(input_pPropertyBuilder input_currentIndex input_pSharedSubAvailable)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-715)

  Source: [core_mqtt_serializer.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2804) · [LMX adapter: net.lm2:29581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29581) · [core_mqtt_serializer.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2805) · [LMX adapter: net.lm2:29581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29581)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_223da0a4e30d4087).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2805 (coremqtt: MQTTPropGet_SharedSubAvailable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2805) · [LMX adapter: net.lm2:29581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29581)

- [`net\mqtt\MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L29607)

  @[declare_mqttpropget_subsidavailable]

  **Call shape [`MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L29607):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SubsIdAvailable(input_pPropertyBuilder input_currentIndex input_pSubsIdAvailable)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-706)

  Source: [core_mqtt_serializer.h:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2788) · [LMX adapter: net.lm2:29596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29596) · [core_mqtt_serializer.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2789) · [LMX adapter: net.lm2:29596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29596)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_aa57318c129bd9f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2789 (coremqtt: MQTTPropGet_SubsIdAvailable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2789) · [LMX adapter: net.lm2:29596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29596)

- [`net\mqtt\MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L29409)

  @[declare_mqttpropget_userprop]

  **Call shape [`MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L29409):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_UserProp(input_pPropertyBuilder input_currentIndex input_pUserProperty)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-566)

  Source: [core_mqtt_serializer.h:2624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2624) · [LMX adapter: net.lm2:29398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29398) · [core_mqtt_serializer.h:2625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2625) · [LMX adapter: net.lm2:29398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29398)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_49382cee898c331d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2625 (coremqtt: MQTTPropGet_UserProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2625) · [LMX adapter: net.lm2:29398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29398)

- [`net\mqtt\MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L29622)

  @[declare_mqttpropget_wildcardid]

  **Call shape [`MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L29622):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_WildcardId(input_pPropertyBuilder input_currentIndex input_pWildcardAvailable)
  ```

  **C implementation:** [core_mqtt_prop_deserializer.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-697)

  Source: [core_mqtt_serializer.h:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2772) · [LMX adapter: net.lm2:29611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29611) · [core_mqtt_serializer.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2773) · [LMX adapter: net.lm2:29611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29611)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_7bce458e30f97dc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2773 (coremqtt: MQTTPropGet_WildcardId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2773) · [LMX adapter: net.lm2:29611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29611)

- [`net\mqtt\MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29853)

  @[declare_mqtt_getackpacketsize]

  **Call shape [`MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29853):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetAckPacketSize(input_pRemainingLength input_pPacketSize input_maxPacketSize input_ackPropertyLength)
  ```

  **C implementation:** [core_mqtt_serializer.c:5808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5808)

  Source: [core_mqtt_serializer.h:3147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3147) · [LMX adapter: net.lm2:29842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842) · [core_mqtt_serializer.h:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3148) · [LMX adapter: net.lm2:29842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9a52b004f97be573).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:3148 (coremqtt: MQTT_GetAckPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-3148) · [LMX adapter: net.lm2:29842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29842)

- [`net\mqtt\MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29837)

  @[declare_mqtt_getbytesinmqttvec]

  **Call shape [`MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29837):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetBytesInMQTTVec(input_pVec input_pOutput)
  ```

  **C implementation:** [core_mqtt.c:5551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5551)

  Source: [core_mqtt.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1650) · [LMX adapter: net.lm2:29827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29827) · [core_mqtt.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1651) · [LMX adapter: net.lm2:29827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29827)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_268ae07e5f160dd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1651 (coremqtt: MQTT_GetBytesInMQTTVec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1651) · [LMX adapter: net.lm2:29827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29827)

- [`net\mqtt\MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L28357)

  @[declare_mqtt_getincomingpackettypeandlength]

  **Call shape [`MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L28357):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetIncomingPacketTypeAndLength(input_readFunc input_pNetworkContext input_pIncomingPacket)
  ```

  **C implementation:** [core_mqtt_serializer.c:4859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4859)

  Source: [core_mqtt_serializer.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1924) · [LMX adapter: net.lm2:28346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28346) · [core_mqtt_serializer.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1925) · [LMX adapter: net.lm2:28346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28346)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_507192d317d912c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1925 (coremqtt: MQTT_GetIncomingPacketTypeAndLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1925) · [LMX adapter: net.lm2:28346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28346)

- [`net\mqtt\MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L29168)

  Get the property type at the current index in the property builder.

  **Result:** #MQTTSuccess if property type is retrieved and valid;
  #MQTTBadParameter if invalid parameters are passed, index is out of bounds,
  or the property type is not recognized.

  **Call shape [`MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L29168):**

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

  **C implementation:** [core_mqtt_prop_deserializer.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=en#line-386)

  Source: [core_mqtt_serializer.h:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2520) · [LMX adapter: net.lm2:29156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29156) · [core_mqtt_serializer.h:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2541) · [LMX adapter: net.lm2:29156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29156)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_b1fbea9814f0582d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:2541 (coremqtt: MQTT_GetNextPropertyType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-2541) · [LMX adapter: net.lm2:29156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29156)

- [`net\mqtt\MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L29954)

  @[declare_mqtt_getpacketid]

  **Call shape [`MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L29954):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPacketId(input_pContext)
  ```

  **C implementation:** [core_mqtt.c:5193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5193)

  Source: [core_mqtt.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1379) · [LMX adapter: net.lm2:29948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29948) · [core_mqtt.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1380) · [LMX adapter: net.lm2:29948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29948)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_587391547ed397fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1380 (coremqtt: MQTT_GetPacketId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1380) · [LMX adapter: net.lm2:29948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29948)

- [`net\mqtt\MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L30026)

  Get a human-readable string representation of an MQTT packet type.

  **Result:** A pointer to a constant string containing the packet type name.
  Returns "UNKNOWN" if the packet type is not recognized.

  **Upstream example:**

  ```c
  uint8_t packetType = MQTT_PACKET_TYPE_PUBLISH;
  const char * packetName = MQTT_GetPacketTypeString( packetType );
  printf( "Received packet: %s\n", packetName ); // Prints "Received packet: PUBLISH"
  ```

  **Call shape [`MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L30026):**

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

  **C implementation:** [core_mqtt.c:5610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5610)

  Source: [core_mqtt.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1669) · [LMX adapter: net.lm2:30018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30018) · [core_mqtt.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1691) · [LMX adapter: net.lm2:30018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30018)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_7f8485c0a53372a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1691 (coremqtt: MQTT_GetPacketTypeString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1691) · [LMX adapter: net.lm2:30018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30018)

- [`net\mqtt\MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L30013)

  @[declare_mqtt_getpingreqpacketsize]

  **Call shape [`MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L30013):**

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

  **C implementation:** [core_mqtt_serializer.c:4562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-4562)

  Source: [core_mqtt_serializer.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1672) · [LMX adapter: net.lm2:30007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30007) · [core_mqtt_serializer.h:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1673) · [LMX adapter: net.lm2:30007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30007)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_f145150c079a04d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1673 (coremqtt: MQTT_GetPingreqPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1673) · [LMX adapter: net.lm2:30007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30007)

- [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L29075)

  @[declare_mqtt_getsubackstatuscodes]

  **Call shape [`MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L29075):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetSubAckStatusCodes(input_pSubackPacket input_pPayloadStart input_pPayloadSize)
  ```

  **C implementation:** [core_mqtt.c:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5301)

  Source: [core_mqtt.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1544) · [LMX adapter: net.lm2:29063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29063) · [core_mqtt.h:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1545) · [LMX adapter: net.lm2:29063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29063)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_3871823bbc064420).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1545 (coremqtt: MQTT_GetSubAckStatusCodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1545) · [LMX adapter: net.lm2:29063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29063)

- [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L29091)

  @[declare_mqtt_getunsubackstatuscodes]

  **Call shape [`MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L29091):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetUnsubAckStatusCodes(input_pUnsubackPacket input_pPayloadStart input_pPayloadSize)
  ```

  **C implementation:** [core_mqtt.c:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-5392)

  Source: [core_mqtt.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1620) · [LMX adapter: net.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29079) · [core_mqtt.h:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1621) · [LMX adapter: net.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29079)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_f53d371c4c9ebf5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1621 (coremqtt: MQTT_GetUnsubAckStatusCodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1621) · [LMX adapter: net.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29079)

<a id="example-capi_587391547ed397fb"></a>
#### LMX example · `MQTT_GetPacketId`

A new MQTT session starts with packet identifier 1. Request an identifier for an outgoing message.

```lm2
PacketNumber:
    @net\mqtt\coremqtt\MQTTContext_t: session
    return: uint16_t
    run:
        return: net\mqtt\coremqtt\MQTT_GetPacketId(session)
```

The method returns 1 and advances the session counter. The next call on the same session gives 2.

[`MQTT_GetPacketId`](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_587391547ed397fb) · [Reference inputs](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2#L58) · [Call check](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2#L79)

**Practical examples**

- [Match MQTT subscription filters](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#scenario-more_systems_mqtt_topic_filter)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `buffer`, `length` | The builder uses the supplied property buffer with length-byte capacity. |
| `pContext`, `pTransportInterface`, `getTimeFunction`, `userCallback`, `pNetworkBuffer` | The context being initialized receives send/recv transport, a millisecond clock, an event callback, and a working network buffer. |
| `storeFunction`, `retrieveFunction`, `clearFunction` | Callbacks store, retrieve, and remove packets pending retransmission. |
| `pOutgoingPublishRecords`, `outgoingPublishCount`, `pIncomingPublishRecords`, `incomingPublishCount`, `pAckPropsBuf`, `ackPropsBufLength` | QoS record arrays and their element capacities track outgoing/incoming publications; pAckPropsBuf is ACK-property storage with ackPropsBufLength-byte capacity. |

- [`net\mqtt\MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L28751)

  @[declare_mqttpropertybuilder_init]

  **Call shape [`MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L28751):**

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

  **C implementation:** [core_mqtt_serializer.c:5044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=en#line-5044)

  Source: [core_mqtt_serializer.h:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1996) · [LMX adapter: net.lm2:28741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28741) · [core_mqtt_serializer.h:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1997) · [LMX adapter: net.lm2:28741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28741)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_496dc9102fa575a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt_serializer.h:1997 (coremqtt: MQTTPropertyBuilder_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=en#line-1997) · [LMX adapter: net.lm2:28741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28741)

- [`net\mqtt\MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L28569)

  @[declare_mqtt_init]

  **Call shape [`MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L28569):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Init(input_pContext input_pTransportInterface input_getTimeFunction input_userCallback input_pNetworkBuffer)
  ```

  **C implementation:** [core_mqtt.c:4179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4179)

  Source: [core_mqtt.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-532) · [LMX adapter: net.lm2:28550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550) · [core_mqtt.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-533) · [LMX adapter: net.lm2:28550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_9490d2c3e51fdb36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:533 (coremqtt: MQTT_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-533) · [LMX adapter: net.lm2:28550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28550)

- [`net\mqtt\MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L28429)

  @[declare_mqtt_initretransmits]

  **Call shape [`MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L28429):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitRetransmits(input_pContext input_storeFunction input_retrieveFunction input_clearFunction)
  ```

  **C implementation:** [core_mqtt.c:4313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4313)

  Source: [core_mqtt.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-718) · [LMX adapter: net.lm2:28415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415) · [core_mqtt.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-719) · [LMX adapter: net.lm2:28415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_415dc71e34f909ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:719 (coremqtt: MQTT_InitRetransmits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-719) · [LMX adapter: net.lm2:28415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28415)

- [`net\mqtt\MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L28457)

  @[declare_mqtt_initstatefulqos]

  **Call shape [`MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L28457):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitStatefulQoS(input_pContext input_pOutgoingPublishRecords input_outgoingPublishCount input_pIncomingPublishRecords input_incomingPublishCount input_pAckPropsBuf input_ackPropsBufLength)
  ```

  **C implementation:** [core_mqtt.c:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4242)

  Source: [core_mqtt.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-619) · [LMX adapter: net.lm2:28434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434) · [core_mqtt.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-620) · [LMX adapter: net.lm2:28434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_0121c0739081b371).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:620 (coremqtt: MQTT_InitStatefulQoS)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-620) · [LMX adapter: net.lm2:28434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28434)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`pContext` and `packetId` identify a QoS > 0 publication awaiting acknowledgement. CancelCallback removes its pending callback; it does not cancel an already transmitted publication.

- [`net\mqtt\MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L28955)

  @[declare_mqtt_cancelcallback]

  **Call shape [`MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L28955):**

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

  **C implementation:** [core_mqtt.c:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=en#line-4353)

  Source: [core_mqtt.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1076) · [LMX adapter: net.lm2:28947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28947) · [core_mqtt.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1077) · [LMX adapter: net.lm2:28947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28947)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_coremqtt.md#method-capi_199a2d89cd1ea87e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: MQTT](https://en.wikipedia.org/wiki/MQTT) · [C source: core_mqtt.h:1077 (coremqtt: MQTT_CancelCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=en#line-1077) · [LMX adapter: net.lm2:28947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-28947)

[All operator groups](../operators.en.md)
