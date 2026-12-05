# MQTT messaging

MQTT messaging — the coreMQTT library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `pContext`, `pConnectInfo`, `pWillInfo` | pContext holds client state; pConnectInfo supplies connection settings and pWillInfo the will message the broker publishes if the client disappears. |
| `pPropertyBuilder`, `pWillPropertyBuilder`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pPropBuilder` | Builders hold properties for the corresponding packet. Add appends a property and Serialize reads them. In updateContextWithConnectProps, output pConnectProperties is an MQTTConnectionProperties_t receiving settings from pPropBuilder. |
| `sessionExpiry`, `connectSessionExpiry`, `willDelayInterval`, `timeoutMs` | Session lifetime and will delay are seconds; connectSessionExpiry is the value previously agreed at connection. timeoutMs limits waiting for the connection reply in milliseconds. |
| `pPacket`, `maxPacketSize`, `pDisconnectInfo`, `pPropBuffer` | Deserialize reads pPacket under the maxPacketSize byte limit and writes disconnect information to pDisconnectInfo and properties to pPropBuffer. |
| `remainingLength`, `pFixedBuffer`, `pReasonCode`, `pSessionPresent` | remainingLength is the calculated Remaining Length field; pFixedBuffer is serialization output. pReasonCode supplies the disconnect reason, while pSessionPresent receives the resumed-session flag from CONNACK. |
| `pOptionalMqttPacketType`, `isRequestProblemInfoSet`, `pPacketMaxSizeValue` | The optional packet type enables checking whether an added property is allowed. ValidateConnectProperties returns Request Problem Information presence through isRequestProblemInfoSet and Maximum Packet Size through pPacketMaxSizeValue. |

- [`net\mqtt\MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1155)
- [`net\mqtt\MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1225)
- [`net\mqtt\MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1638)
- [`net\mqtt\MQTT_Connect`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1650)
- [`net\mqtt\MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1699)
- [`net\mqtt\MQTT_Disconnect`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1731)
- [`net\mqtt\MQTT_ProcessLoop`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2051)
- [`net\mqtt\MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2105)
- [`net\mqtt\MQTT_SerializeConnect`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2160)
- [`net\mqtt\MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2177)
- [`net\mqtt\MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2413)
- [`net\mqtt\MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2427)
- [`net\mqtt\MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2507)
- [`net\mqtt\updateContextWithConnectProps`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2519) — Updates the MQTT context with connect properties from the property builder.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `pSessionExpiry` | Get reads the builder property at currentIndex, advances the index on success, and returns session lifetime in seconds through pSessionExpiry. |
| `pConnectInfo`, `pWillInfo`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pReasonCode` | Connection, will, or disconnect inputs and their properties determine the corresponding packet size. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Outputs receive Remaining Length and total packet size; maxPacketSize supplies the allowed maximum. All sizes are bytes. |

- [`net\mqtt\MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1472)
- [`net\mqtt\MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1773)
- [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1790)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`pConnectProperties` is a mutable MQTTConnectionProperties_t; MQTT_InitConnect sets its initial values.

- [`net\mqtt\MQTT_InitConnect`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1964)

<a id="purpose-security"></a>
## Authentication and secure channel

Set the client identifier, credentials and TLS settings before connecting.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `pOptionalMqttPacketType`, `currentIndex` | The builder holds authentication properties. Add can validate them for pOptionalMqttPacketType; Get reads at currentIndex and advances it on success. |
| `authData`, `authDataLength`, `authMethod`, `authMethodLength` | Authentication data and method name are supplied with separate byte lengths. |
| `pAuthData`, `pAuthDataLen`, `pAuthMethod`, `pAuthMethodLen` | Output pointers and lengths receive the authentication data and method name from the property; text is returned together with its length. |

- [`net\mqtt\MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L981)
- [`net\mqtt\MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L996)
- [`net\mqtt\MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1254)
- [`net\mqtt\MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1269)

<a id="purpose-subscription"></a>
## Subscriptions

A subscription associates a topic filter with message delivery; unsubscribe removes it.

| Arguments | Purpose and use |
| --- | --- |
| `pContext`, `pSubscriptionList`, `subscriptionCount`, `packetId` | The context sends subscriptionCount subscribe/unsubscribe entries from pSubscriptionList. packetId associates the request with SUBACK/UNSUBACK. |
| `pPropertyBuilder`, `pSubscribeProperties`, `pUnsubscribeProperties`, `propBuilder`, `pOptionalMqttPacketType` | Builders supply packet properties. The optional packet type lets Add check property admissibility; Validate checks the set before sending. |
| `subscriptionId`, `pSubscriptionId`, `currentIndex`, `isSubscriptionIdAvailable` | subscriptionId is added to the properties; Get returns it through pSubscriptionId and advances currentIndex. isSubscriptionIdAvailable states whether the server supports these identifiers. |
| `pRemainingLength`, `pPacketSize`, `remainingLength`, `maxPacketSize`, `pFixedBuffer` | Get calculates Remaining Length and total byte size under maxPacketSize; Serialize takes the calculated remainingLength and writes the packet to pFixedBuffer. |

- [`net\mqtt\MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1169)
- [`net\mqtt\MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1514)
- [`net\mqtt\MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1900)
- [`net\mqtt\MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1931)
- [`net\mqtt\MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2265)
- [`net\mqtt\MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2282)
- [`net\mqtt\MQTT_Subscribe`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2336)
- [`net\mqtt\MQTT_Unsubscribe`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2352)
- [`net\mqtt\MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2482)
- [`net\mqtt\MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2495)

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

- [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1055)
- [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1069)
- [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1140)
- [`net\mqtt\MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1183)
- [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1197)
- [`net\mqtt\MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1612)
- [`net\mqtt\MQTT_DeserializePublish`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1714)
- [`net\mqtt\MQTT_MatchTopic`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2009) — A utility function that determines whether the passed topic filter and topic name match according to the MQTT 5.0 protocol specification.
- [`net\mqtt\MQTT_Publish`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2063)
- [`net\mqtt\MQTT_PublishToResend`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2078)
- [`net\mqtt\MQTT_SerializePublish`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2217)
- [`net\mqtt\MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2233)
- [`net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2250)
- [`net\mqtt\MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2368)
- [`net\mqtt\MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2397)
- [`net\mqtt\MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2440)
- [`net\mqtt\MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2452)
- [`net\mqtt\MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2468)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `currentIndex` | Property source and read index; Get advances the index after successful extraction. |
| `pMessageExpiry`, `pPayloadFormat`, `pResponseTopic`, `pResponseTopicLength`, `pTopicAlias`, `pTopicAliasMax` | Outputs receive message lifetime in seconds, format indicator, response topic with byte length, topic alias, or its maximum value. |
| `pPublishInfo`, `pPublishProperties`, `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Publication information and properties are size-calculation inputs; pointers receive Remaining Length and total size. maxPacketSize is the byte limit. |

- [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1342)
- [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1356)
- [`net\mqtt\MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1414)
- [`net\mqtt\MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1528)
- [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1542)
- [`net\mqtt\MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1870)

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

- [`net\mqtt\MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1011)
- [`net\mqtt\MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1026)
- [`net\mqtt\MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1041)
- [`net\mqtt\MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1083)
- [`net\mqtt\MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1098)
- [`net\mqtt\MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1112)
- [`net\mqtt\MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1126)
- [`net\mqtt\MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1211)
- [`net\mqtt\MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1598)
- [`net\mqtt\MQTT_DeserializeAck`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1668)
- [`net\mqtt\MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1684)
- [`net\mqtt\MQTT_Ping`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2025)
- [`net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2037)
- [`net\mqtt\MQTT_PubrelToResend`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2091)
- [`net\mqtt\MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2117)
- [`net\mqtt\MQTT_ReserveState`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2130)
- [`net\mqtt\MQTT_SerializeAck`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2144)
- [`net\mqtt\MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2192)
- [`net\mqtt\MQTT_SerializePingreq`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2205)
- [`net\mqtt\MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2299) — Skip the next property in the property builder without extracting its value.
- [`net\mqtt\MQTT_State_strerror`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2312)
- [`net\mqtt\MQTT_Status_strerror`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2324)
- [`net\mqtt\MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2381)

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

- [`net\mqtt\MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1239)
- [`net\mqtt\MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1284)
- [`net\mqtt\MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1299)
- [`net\mqtt\MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1314)
- [`net\mqtt\MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1328)
- [`net\mqtt\MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1370)
- [`net\mqtt\MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1385)
- [`net\mqtt\MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1399)
- [`net\mqtt\MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1429)
- [`net\mqtt\MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1443)
- [`net\mqtt\MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1457)
- [`net\mqtt\MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1486)
- [`net\mqtt\MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1500)
- [`net\mqtt\MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1556)
- [`net\mqtt\MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1570)
- [`net\mqtt\MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1745)
- [`net\mqtt\MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1760)
- [`net\mqtt\MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1806)
- [`net\mqtt\MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1820) — Get the property type at the current index in the property builder.
- [`net\mqtt\MQTT_GetPacketId`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1834)
- [`net\mqtt\MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1846) — Get a human-readable string representation of an MQTT packet type.
- [`net\mqtt\MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1858)
- [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1886)
- [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1917)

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

| Arguments | Purpose and use |
| --- | --- |
| `pPropertyBuilder`, `buffer`, `length` | The builder uses the supplied property buffer with length-byte capacity. |
| `pContext`, `pTransportInterface`, `getTimeFunction`, `userCallback`, `pNetworkBuffer` | The context being initialized receives send/recv transport, a millisecond clock, an event callback, and a working network buffer. |
| `storeFunction`, `retrieveFunction`, `clearFunction` | Callbacks store, retrieve, and remove packets pending retransmission. |
| `pOutgoingPublishRecords`, `outgoingPublishCount`, `pIncomingPublishRecords`, `incomingPublishCount`, `pAckPropsBuf`, `ackPropsBufLength` | QoS record arrays and their element capacities track outgoing/incoming publications; pAckPropsBuf is ACK-property storage with ackPropsBufLength-byte capacity. |

- [`net\mqtt\MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1584)
- [`net\mqtt\MQTT_Init`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1948)
- [`net\mqtt\MQTT_InitRetransmits`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1976)
- [`net\mqtt\MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1991)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`pContext` and `packetId` identify a QoS > 0 publication awaiting acknowledgement. CancelCallback removes its pending callback; it does not cancel an already transmitted publication.

- [`net\mqtt\MQTT_CancelCallback`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1625)

[All operator groups](../operators.en.md)
