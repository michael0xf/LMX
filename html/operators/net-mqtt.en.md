# MQTT messaging

MQTT messaging — the coreMQTT library.

[All operator groups](../operators.en.md)

Group: `net\mqtt`.

MQTT sends messages through a broker using named topics. Connect, subscribe, publish and service the network loop. QoS and packet identifiers determine delivery acknowledgements.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| coreMQTT | [Help](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3) | MQTT client protocol state with application-supplied transport, clock and event callbacks. |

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

- `net\mqtt\MQTTPropAdd_SessionExpiry`
- `net\mqtt\MQTTPropAdd_WillDelayInterval`
- `net\mqtt\MQTT_CheckConnectStatus`
- `net\mqtt\MQTT_Connect`
- `net\mqtt\MQTT_DeserializeDisconnect`
- `net\mqtt\MQTT_Disconnect`
- `net\mqtt\MQTT_ProcessLoop`
- `net\mqtt\MQTT_ReceiveLoop`
- `net\mqtt\MQTT_SerializeConnect`
- `net\mqtt\MQTT_SerializeDisconnect`
- `net\mqtt\MQTT_ValidateConnectProperties`
- `net\mqtt\MQTT_ValidateDisconnectProperties`
- `net\mqtt\MQTT_ValidateWillProperties`
- `net\mqtt\updateContextWithConnectProps` — Updates the MQTT context with connect properties from the property builder.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\mqtt\MQTTPropGet_SessionExpiry`
- `net\mqtt\MQTT_GetConnectPacketSize`
- `net\mqtt\MQTT_GetDisconnectPacketSize`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\mqtt\MQTT_InitConnect`

<a id="purpose-security"></a>
## Authentication and secure channel

Set the client identifier, credentials and TLS settings before connecting.

- `net\mqtt\MQTTPropAdd_AuthData`
- `net\mqtt\MQTTPropAdd_AuthMethod`
- `net\mqtt\MQTTPropGet_AuthData`
- `net\mqtt\MQTTPropGet_AuthMethod`

<a id="purpose-subscription"></a>
## Subscriptions

A subscription associates a topic filter with message delivery; unsubscribe removes it.

- `net\mqtt\MQTTPropAdd_SubscriptionId`
- `net\mqtt\MQTTPropGet_SubscriptionId`
- `net\mqtt\MQTT_GetSubscribePacketSize`
- `net\mqtt\MQTT_GetUnsubscribePacketSize`
- `net\mqtt\MQTT_SerializeSubscribe`
- `net\mqtt\MQTT_SerializeUnsubscribe`
- `net\mqtt\MQTT_Subscribe`
- `net\mqtt\MQTT_Unsubscribe`
- `net\mqtt\MQTT_ValidateSubscribeProperties`
- `net\mqtt\MQTT_ValidateUnsubscribeProperties`

<a id="purpose-messages"></a>
## Publishing and messages

Publishing specifies a topic, payload and QoS; acknowledgements relate to individual messages.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\mqtt\MQTTPropAdd_MessageExpiry`
- `net\mqtt\MQTTPropAdd_PayloadFormat`
- `net\mqtt\MQTTPropAdd_ResponseTopic`
- `net\mqtt\MQTTPropAdd_TopicAlias`
- `net\mqtt\MQTTPropAdd_TopicAliasMax`
- `net\mqtt\MQTT_CalculateStatePublish`
- `net\mqtt\MQTT_DeserializePublish`
- `net\mqtt\MQTT_MatchTopic` — A utility function that determines whether the passed topic filter and topic name match according to the MQTT 5.0 protocol specification.
- `net\mqtt\MQTT_Publish`
- `net\mqtt\MQTT_PublishToResend`
- `net\mqtt\MQTT_SerializePublish`
- `net\mqtt\MQTT_SerializePublishHeader`
- `net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`
- `net\mqtt\MQTT_UpdateDuplicatePublishFlag`
- `net\mqtt\MQTT_UpdateStatePublish`
- `net\mqtt\MQTT_ValidatePublishAckProperties`
- `net\mqtt\MQTT_ValidatePublishParams`
- `net\mqtt\MQTT_ValidatePublishProperties`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\mqtt\MQTTPropGet_MessageExpiryInterval`
- `net\mqtt\MQTTPropGet_PayloadFormatIndicator`
- `net\mqtt\MQTTPropGet_ResponseTopic`
- `net\mqtt\MQTTPropGet_TopicAlias`
- `net\mqtt\MQTTPropGet_TopicAliasMax`
- `net\mqtt\MQTT_GetPublishPacketSize`

<a id="purpose-configuration"></a>
## Properties, callbacks and diagnostics

Properties supplement messages and sessions; callbacks report incoming data and state changes.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\mqtt\MQTTPropAdd_ContentType`
- `net\mqtt\MQTTPropAdd_CorrelationData`
- `net\mqtt\MQTTPropAdd_MaxPacketSize`
- `net\mqtt\MQTTPropAdd_ReasonString`
- `net\mqtt\MQTTPropAdd_ReceiveMax`
- `net\mqtt\MQTTPropAdd_RequestProbInfo`
- `net\mqtt\MQTTPropAdd_RequestRespInfo`
- `net\mqtt\MQTTPropAdd_UserProp`
- `net\mqtt\MQTT_CalculateStateAck`
- `net\mqtt\MQTT_DeserializeAck`
- `net\mqtt\MQTT_DeserializeConnAck`
- `net\mqtt\MQTT_Ping`
- `net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`
- `net\mqtt\MQTT_PubrelToResend`
- `net\mqtt\MQTT_RemoveStateRecord`
- `net\mqtt\MQTT_ReserveState`
- `net\mqtt\MQTT_SerializeAck`
- `net\mqtt\MQTT_SerializeMQTTVec`
- `net\mqtt\MQTT_SerializePingreq`
- `net\mqtt\MQTT_SkipNextProperty` — Skip the next property in the property builder without extracting its value.
- `net\mqtt\MQTT_State_strerror`
- `net\mqtt\MQTT_Status_strerror`
- `net\mqtt\MQTT_UpdateStateAck`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\mqtt\MQTTPropGet_AssignedClientId`
- `net\mqtt\MQTTPropGet_ContentType`
- `net\mqtt\MQTTPropGet_CorrelationData`
- `net\mqtt\MQTTPropGet_MaxPacketSize`
- `net\mqtt\MQTTPropGet_MaxQos`
- `net\mqtt\MQTTPropGet_ReasonString`
- `net\mqtt\MQTTPropGet_ReceiveMax`
- `net\mqtt\MQTTPropGet_ResponseInfo`
- `net\mqtt\MQTTPropGet_RetainAvailable`
- `net\mqtt\MQTTPropGet_ServerKeepAlive`
- `net\mqtt\MQTTPropGet_ServerRef`
- `net\mqtt\MQTTPropGet_SharedSubAvailable`
- `net\mqtt\MQTTPropGet_SubsIdAvailable`
- `net\mqtt\MQTTPropGet_UserProp`
- `net\mqtt\MQTTPropGet_WildcardId`
- `net\mqtt\MQTT_GetAckPacketSize`
- `net\mqtt\MQTT_GetBytesInMQTTVec`
- `net\mqtt\MQTT_GetIncomingPacketTypeAndLength`
- `net\mqtt\MQTT_GetNextPropertyType` — Get the property type at the current index in the property builder.
- `net\mqtt\MQTT_GetPacketId`
- `net\mqtt\MQTT_GetPacketTypeString` — Get a human-readable string representation of an MQTT packet type.
- `net\mqtt\MQTT_GetPingreqPacketSize`
- `net\mqtt\MQTT_GetSubAckStatusCodes`
- `net\mqtt\MQTT_GetUnsubAckStatusCodes`

<a id="example-capi_587391547ed397fb"></a>
#### Example: `net\mqtt\MQTT_GetPacketId`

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

[LMX example](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx#L71)


### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\mqtt\MQTTPropertyBuilder_Init`
- `net\mqtt\MQTT_Init`
- `net\mqtt\MQTT_InitRetransmits`
- `net\mqtt\MQTT_InitStatefulQoS`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\mqtt\MQTT_CancelCallback`

[All operator groups](../operators.en.md)
