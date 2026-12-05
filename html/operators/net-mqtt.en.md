# MQTT messaging

MQTT messaging — the coreMQTT library.

[All operator groups](../operators.en.md)

Group: `net\mqtt`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| coreMQTT | [Help](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3) | [Catalog](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx) |

## Contents

- [Connections and sessions](#purpose-connection)
- [Authentication and secure channel](#purpose-security)
- [Subscriptions](#purpose-subscription)
- [Publishing and messages](#purpose-messages)
- [Properties, callbacks and diagnostics](#purpose-configuration)

<a id="purpose-connection"></a>
## Connections and sessions

- [`net\mqtt\MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L65)
- [`net\mqtt\MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L70)
- [`net\mqtt\MQTTPropGet_SessionExpiry`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L87)
- [`net\mqtt\MQTT_CheckConnectStatus`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L101)
- [`net\mqtt\MQTT_Connect`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L102)
- [`net\mqtt\MQTT_DeserializeDisconnect`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L105)
- [`net\mqtt\MQTT_Disconnect`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L107)
- [`net\mqtt\MQTT_GetConnectPacketSize`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L110)
- [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L111)
- [`net\mqtt\MQTT_InitConnect`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L123)
- [`net\mqtt\MQTT_ProcessLoop`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L129)
- [`net\mqtt\MQTT_ReceiveLoop`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L133)
- [`net\mqtt\MQTT_SerializeConnect`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L137)
- [`net\mqtt\MQTT_SerializeDisconnect`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L138)
- [`net\mqtt\MQTT_ValidateConnectProperties`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L154)
- [`net\mqtt\MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L155)
- [`net\mqtt\MQTT_ValidateWillProperties`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L161)
- [`net\mqtt\updateContextWithConnectProps`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L165) — Updates the MQTT context with connect properties from the property builder.

<a id="purpose-security"></a>
## Authentication and secure channel

- [`net\mqtt\MQTTPropAdd_AuthData`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L53)
- [`net\mqtt\MQTTPropAdd_AuthMethod`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L54)
- [`net\mqtt\MQTTPropGet_AuthData`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L72)
- [`net\mqtt\MQTTPropGet_AuthMethod`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L73)

<a id="purpose-subscription"></a>
## Subscriptions

- [`net\mqtt\MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L66)
- [`net\mqtt\MQTTPropGet_SubscriptionId`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L90)
- [`net\mqtt\MQTT_GetSubscribePacketSize`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L119)
- [`net\mqtt\MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L121)
- [`net\mqtt\MQTT_SerializeSubscribe`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L144)
- [`net\mqtt\MQTT_SerializeUnsubscribe`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L145)
- [`net\mqtt\MQTT_Subscribe`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L149)
- [`net\mqtt\MQTT_Unsubscribe`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L150)
- [`net\mqtt\MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L159)
- [`net\mqtt\MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L160)

<a id="purpose-messages"></a>
## Publishing and messages

- [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L58)
- [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L59)
- [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L64)
- [`net\mqtt\MQTTPropAdd_TopicAlias`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L67)
- [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L68)
- [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L78)
- [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L79)
- [`net\mqtt\MQTTPropGet_ResponseTopic`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L83)
- [`net\mqtt\MQTTPropGet_TopicAlias`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L91)
- [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L92)
- [`net\mqtt\MQTT_CalculateStatePublish`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L99)
- [`net\mqtt\MQTT_DeserializePublish`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L106)
- [`net\mqtt\MQTT_GetPublishPacketSize`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L117)
- [`net\mqtt\MQTT_MatchTopic`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L126) — A utility function that determines whether the passed topic filter and topic name match according to the MQTT 5.0 protocol specification.
- [`net\mqtt\MQTT_Publish`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L130)
- [`net\mqtt\MQTT_PublishToResend`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L131)
- [`net\mqtt\MQTT_SerializePublish`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L141)
- [`net\mqtt\MQTT_SerializePublishHeader`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L142)
- [`net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L143)
- [`net\mqtt\MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L151)
- [`net\mqtt\MQTT_UpdateStatePublish`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L153)
- [`net\mqtt\MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L156)
- [`net\mqtt\MQTT_ValidatePublishParams`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L157)
- [`net\mqtt\MQTT_ValidatePublishProperties`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L158)

<a id="purpose-configuration"></a>
## Properties, callbacks and diagnostics

- [`net\mqtt\MQTTPropAdd_ContentType`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L55)
- [`net\mqtt\MQTTPropAdd_CorrelationData`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L56)
- [`net\mqtt\MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L57)
- [`net\mqtt\MQTTPropAdd_ReasonString`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L60)
- [`net\mqtt\MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L61)
- [`net\mqtt\MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L62)
- [`net\mqtt\MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L63)
- [`net\mqtt\MQTTPropAdd_UserProp`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L69)
- [`net\mqtt\MQTTPropGet_AssignedClientId`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L71)
- [`net\mqtt\MQTTPropGet_ContentType`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L74)
- [`net\mqtt\MQTTPropGet_CorrelationData`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L75)
- [`net\mqtt\MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L76)
- [`net\mqtt\MQTTPropGet_MaxQos`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L77)
- [`net\mqtt\MQTTPropGet_ReasonString`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L80)
- [`net\mqtt\MQTTPropGet_ReceiveMax`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L81)
- [`net\mqtt\MQTTPropGet_ResponseInfo`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L82)
- [`net\mqtt\MQTTPropGet_RetainAvailable`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L84)
- [`net\mqtt\MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L85)
- [`net\mqtt\MQTTPropGet_ServerRef`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L86)
- [`net\mqtt\MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L88)
- [`net\mqtt\MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L89)
- [`net\mqtt\MQTTPropGet_UserProp`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L93)
- [`net\mqtt\MQTTPropGet_WildcardId`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L94)
- [`net\mqtt\MQTTPropertyBuilder_Init`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L95)
- [`net\mqtt\MQTT_CalculateStateAck`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L98)
- [`net\mqtt\MQTT_CancelCallback`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L100)
- [`net\mqtt\MQTT_DeserializeAck`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L103)
- [`net\mqtt\MQTT_DeserializeConnAck`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L104)
- [`net\mqtt\MQTT_GetAckPacketSize`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L108)
- [`net\mqtt\MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L109)
- [`net\mqtt\MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L112)
- [`net\mqtt\MQTT_GetNextPropertyType`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L113) — Get the property type at the current index in the property builder.
- [`net\mqtt\MQTT_GetPacketId`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L114)
- [`net\mqtt\MQTT_GetPacketTypeString`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L115) — Get a human-readable string representation of an MQTT packet type.
- [`net\mqtt\MQTT_GetPingreqPacketSize`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L116)
- [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L118)
- [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L120)
- [`net\mqtt\MQTT_Init`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L122)
- [`net\mqtt\MQTT_InitRetransmits`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L124)
- [`net\mqtt\MQTT_InitStatefulQoS`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L125)
- [`net\mqtt\MQTT_Ping`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L127)
- [`net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L128)
- [`net\mqtt\MQTT_PubrelToResend`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L132)
- [`net\mqtt\MQTT_RemoveStateRecord`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L134)
- [`net\mqtt\MQTT_ReserveState`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L135)
- [`net\mqtt\MQTT_SerializeAck`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L136)
- [`net\mqtt\MQTT_SerializeMQTTVec`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L139)
- [`net\mqtt\MQTT_SerializePingreq`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L140)
- [`net\mqtt\MQTT_SkipNextProperty`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L146) — Skip the next property in the property builder without extracting its value.
- [`net\mqtt\MQTT_State_strerror`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L147)
- [`net\mqtt\MQTT_Status_strerror`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L148)
- [`net\mqtt\MQTT_UpdateStateAck`](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx#L152)

<a id="example-capi_587391547ed397fb"></a>
### Example: `net\mqtt\MQTT_GetPacketId`

Read and advance the first packet identifier from a prepared context.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_coremqtt\capi_587391547ed397fb(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `pContext` | A valid initialized MQTTContext_t with nextPacketId = 1 and no active operations, reset before this test. |

Conditions of this example:

- Use the configured pre/post state hooks and exclusive context ownership; the call advances the counter but sends no packet.

The example check expects: `1`.

[Example and result check](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx)

[All operator groups](../operators.en.md)
