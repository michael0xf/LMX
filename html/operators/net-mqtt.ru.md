# MQTT

[Все группы операторов](../operators.ru.md)

Группа: `net\mqtt`.

<a id="library-control-extra-coremqtt"></a>
## coreMQTT

Клиентское состояние MQTT с callbacks транспорта, часов и событий приложения. Контекст принадлежит вызывающему; транспортные операции выполняются явно.

[Справка библиотеки](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3) · [Каталог операций](../../docs/core_catalog/catalog/control_extra_coremqtt.lmx)

### Пример

Чтение первого идентификатора пакета подготовленного контекста с продвижением счётчика.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pContext` | A valid initialized MQTTContext\_t with nextPacketId = 1 and no active operations, reset before this test. |

Условия примера:

- Use the configured pre/post state hooks and exclusive context ownership; the call advances the counter but sends no packet.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `core_mqtt.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\mqtt\MQTT_CancelCallback`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1077) | `MQTTStatus_t MQTT_CancelCallback ( const MQTTContext_t * pContext , uint16_t packetId )` |
| [`net\mqtt\MQTT_CheckConnectStatus`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L736) | `MQTTStatus_t MQTT_CheckConnectStatus ( const MQTTContext_t * pContext )` |
| [`net\mqtt\MQTT_Connect`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L898) | `MQTTStatus_t MQTT_Connect ( MQTTContext_t * pContext , const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , uint32_t timeoutMs , bool * pSessionPresent , MQTTPropBuilder_t * pPropertyBuilder , const MQTTPropBuilder_t * pWillPropertyBuilder )` |
| [`net\mqtt\MQTT_Disconnect`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1223) | `MQTTStatus_t MQTT_Disconnect ( MQTTContext_t * pContext , const MQTTPropBuilder_t * pPropertyBuilder , const MQTTSuccessFailReasonCode_t * pReasonCode )` |
| [`net\mqtt\MQTT_GetBytesInMQTTVec`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1651) | `MQTTStatus_t MQTT_GetBytesInMQTTVec ( const MQTTVec_t * pVec , size_t * pOutput )` |
| [`net\mqtt\MQTT_GetPacketId`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1380) | `uint16_t MQTT_GetPacketId ( MQTTContext_t * pContext )` |
| [`net\mqtt\MQTT_GetPacketTypeString`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1691) | Get a human-readable string representation of an MQTT packet type. `const char * MQTT_GetPacketTypeString ( uint8_t packetType )` |
| [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1545) | `MQTTStatus_t MQTT_GetSubAckStatusCodes ( const MQTTPacketInfo_t * pSubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )` |
| [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1621) | `MQTTStatus_t MQTT_GetUnsubAckStatusCodes ( const MQTTPacketInfo_t * pUnsubackPacket , uint8_t * * pPayloadStart , size_t * pPayloadSize )` |
| [`net\mqtt\MQTT_Init`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L533) | `MQTTStatus_t MQTT_Init ( MQTTContext_t * pContext , const TransportInterface_t * pTransportInterface , MQTTGetCurrentTimeFunc_t getTimeFunction , MQTTEventCallback_t userCallback , const MQTTFixedBuffer_t * pNetworkBuffer )` |
| [`net\mqtt\MQTT_InitRetransmits`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L719) | `MQTTStatus_t MQTT_InitRetransmits ( MQTTContext_t * pContext , MQTTStorePacketForRetransmit storeFunction , MQTTRetrievePacketForRetransmit retrieveFunction , MQTTClearPacketForRetransmit clearFunction )` |
| [`net\mqtt\MQTT_InitStatefulQoS`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L620) | `MQTTStatus_t MQTT_InitStatefulQoS ( MQTTContext_t * pContext , MQTTPubAckInfo_t * pOutgoingPublishRecords , size_t outgoingPublishCount , MQTTPubAckInfo_t * pIncomingPublishRecords , size_t incomingPublishCount , uint8_t * pAckPropsBuf , size_t ackPropsBufLength )` |
| [`net\mqtt\MQTT_MatchTopic`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1431) | A utility function that determines whether the passed topic filter and topic name match according to the MQTT 5.0 protocol specification. `MQTTStatus_t MQTT_MatchTopic ( const char * pTopicName , const size_t topicNameLength , const char * pTopicFilter , const size_t topicFilterLength , bool * pIsMatch )` |
| [`net\mqtt\MQTT_Ping`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1095) | `MQTTStatus_t MQTT_Ping ( MQTTContext_t * pContext )` |
| [`net\mqtt\MQTT_ProcessLoop`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1294) | `MQTTStatus_t MQTT_ProcessLoop ( MQTTContext_t * pContext )` |
| [`net\mqtt\MQTT_Publish`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1053) | `MQTTStatus_t MQTT_Publish ( MQTTContext_t * pContext , const MQTTPublishInfo_t * pPublishInfo , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )` |
| [`net\mqtt\MQTT_ReceiveLoop`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1369) | `MQTTStatus_t MQTT_ReceiveLoop ( MQTTContext_t * pContext )` |
| [`net\mqtt\MQTT_SerializeMQTTVec`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1665) | `void MQTT_SerializeMQTTVec ( uint8_t * pAllocatedMem , const MQTTVec_t * pVec )` |
| [`net\mqtt\MQTT_Status_strerror`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1634) | `const char * MQTT_Status_strerror ( MQTTStatus_t status )` |
| [`net\mqtt\MQTT_Subscribe`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L974) | `MQTTStatus_t MQTT_Subscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )` |
| [`net\mqtt\MQTT_Unsubscribe`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt.h#L1169) | `MQTTStatus_t MQTT_Unsubscribe ( MQTTContext_t * pContext , const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , uint16_t packetId , const MQTTPropBuilder_t * pPropertyBuilder )` |

#### `core_mqtt_serializer.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\mqtt\MQTTPropAdd_AuthData`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2275) | `MQTTStatus_t MQTTPropAdd_AuthData ( MQTTPropBuilder_t * pPropertyBuilder , const char * authData , size_t authDataLength , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_AuthMethod`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2251) | `MQTTStatus_t MQTTPropAdd_AuthMethod ( MQTTPropBuilder_t * pPropertyBuilder , const char * authMethod , size_t authMethodLength , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_ContentType`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2434) | `MQTTStatus_t MQTTPropAdd_ContentType ( MQTTPropBuilder_t * pPropertyBuilder , const char * contentType , size_t contentTypeLength , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_CorrelationData`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2410) | `MQTTStatus_t MQTTPropAdd_CorrelationData ( MQTTPropBuilder_t * pPropertyBuilder , const void * pCorrelationData , size_t correlationLength , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_MaxPacketSize`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2162) | `MQTTStatus_t MQTTPropAdd_MaxPacketSize ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t maxPacketSize , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2320) | `MQTTStatus_t MQTTPropAdd_MessageExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t messageExpiry , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2298) | `MQTTStatus_t MQTTPropAdd_PayloadFormat ( MQTTPropBuilder_t * pPropertyBuilder , bool payloadFormat , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_ReasonString`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2458) | `MQTTStatus_t MQTTPropAdd_ReasonString ( MQTTPropBuilder_t * pPropertyBuilder , const char * pReasonString , size_t reasonStringLength , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_ReceiveMax`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2140) | `MQTTStatus_t MQTTPropAdd_ReceiveMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t receiveMax , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_RequestProbInfo`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2228) | `MQTTStatus_t MQTTPropAdd_RequestProbInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestProblemInfo , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_RequestRespInfo`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2206) | `MQTTStatus_t MQTTPropAdd_RequestRespInfo ( MQTTPropBuilder_t * pPropertyBuilder , bool requestResponseInfo , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2387) | `MQTTStatus_t MQTTPropAdd_ResponseTopic ( MQTTPropBuilder_t * pPropertyBuilder , const char * responseTopic , size_t responseTopicLength , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_SessionExpiry`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2117) | `MQTTStatus_t MQTTPropAdd_SessionExpiry ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t sessionExpiry , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_SubscriptionId`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2074) | `MQTTStatus_t MQTTPropAdd_SubscriptionId ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t subscriptionId , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_TopicAlias`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2364) | `MQTTStatus_t MQTTPropAdd_TopicAlias ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAlias , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2184) | `MQTTStatus_t MQTTPropAdd_TopicAliasMax ( MQTTPropBuilder_t * pPropertyBuilder , uint16_t topicAliasMax , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_UserProp`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2096) | `MQTTStatus_t MQTTPropAdd_UserProp ( MQTTPropBuilder_t * pPropertyBuilder , const MQTTUserProperty_t * userProperty , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropAdd_WillDelayInterval`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2342) | `MQTTStatus_t MQTTPropAdd_WillDelayInterval ( MQTTPropBuilder_t * pPropertyBuilder , uint32_t willDelayInterval , const uint8_t * pOptionalMqttPacketType )` |
| [`net\mqtt\MQTTPropGet_AssignedClientId`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2722) | `MQTTStatus_t MQTTPropGet_AssignedClientId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pClientId , size_t * pClientIdLength )` |
| [`net\mqtt\MQTTPropGet_AuthData`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2892) | `MQTTStatus_t MQTTPropGet_AuthData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthData , size_t * pAuthDataLen )` |
| [`net\mqtt\MQTTPropGet_AuthMethod`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2874) | `MQTTStatus_t MQTTPropGet_AuthMethod ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pAuthMethod , size_t * pAuthMethodLen )` |
| [`net\mqtt\MQTTPropGet_ContentType`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3015) | `MQTTStatus_t MQTTPropGet_ContentType ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pContentType , size_t * pContentTypeLength )` |
| [`net\mqtt\MQTTPropGet_CorrelationData`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2976) | `MQTTStatus_t MQTTPropGet_CorrelationData ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pCorrelationData , size_t * pCorrelationDataLength )` |
| [`net\mqtt\MQTTPropGet_MaxPacketSize`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2705) | `MQTTStatus_t MQTTPropGet_MaxPacketSize ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMaxPacketSize )` |
| [`net\mqtt\MQTTPropGet_MaxQos`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2673) | `MQTTStatus_t MQTTPropGet_MaxQos ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pMaxQos )` |
| [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2925) | `MQTTStatus_t MQTTPropGet_MessageExpiryInterval ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pMessageExpiry )` |
| [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2909) | `MQTTStatus_t MQTTPropGet_PayloadFormatIndicator ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pPayloadFormat )` |
| [`net\mqtt\MQTTPropGet_ReasonString`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2756) | `MQTTStatus_t MQTTPropGet_ReasonString ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pReasonString , size_t * pReasonStringLength )` |
| [`net\mqtt\MQTTPropGet_ReceiveMax`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2657) | `MQTTStatus_t MQTTPropGet_ReceiveMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pReceiveMax )` |
| [`net\mqtt\MQTTPropGet_ResponseInfo`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2838) | `MQTTStatus_t MQTTPropGet_ResponseInfo ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseInfo , size_t * pResponseInfoLength )` |
| [`net\mqtt\MQTTPropGet_ResponseTopic`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2958) | `MQTTStatus_t MQTTPropGet_ResponseTopic ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pResponseTopic , size_t * pResponseTopicLength )` |
| [`net\mqtt\MQTTPropGet_RetainAvailable`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2689) | `MQTTStatus_t MQTTPropGet_RetainAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pRetainAvailable )` |
| [`net\mqtt\MQTTPropGet_ServerKeepAlive`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2821) | `MQTTStatus_t MQTTPropGet_ServerKeepAlive ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pServerKeepAlive )` |
| [`net\mqtt\MQTTPropGet_ServerRef`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2856) | `MQTTStatus_t MQTTPropGet_ServerRef ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , const char * * pServerRef , size_t * pServerRefLength )` |
| [`net\mqtt\MQTTPropGet_SessionExpiry`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2641) | `MQTTStatus_t MQTTPropGet_SessionExpiry ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSessionExpiry )` |
| [`net\mqtt\MQTTPropGet_SharedSubAvailable`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2805) | `MQTTStatus_t MQTTPropGet_SharedSubAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSharedSubAvailable )` |
| [`net\mqtt\MQTTPropGet_SubsIdAvailable`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2789) | `MQTTStatus_t MQTTPropGet_SubsIdAvailable ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pSubsIdAvailable )` |
| [`net\mqtt\MQTTPropGet_SubscriptionId`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2993) | `MQTTStatus_t MQTTPropGet_SubscriptionId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint32_t * pSubscriptionId )` |
| [`net\mqtt\MQTTPropGet_TopicAlias`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2941) | `MQTTStatus_t MQTTPropGet_TopicAlias ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAlias )` |
| [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2739) | `MQTTStatus_t MQTTPropGet_TopicAliasMax ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint16_t * pTopicAliasMax )` |
| [`net\mqtt\MQTTPropGet_UserProp`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2625) | `MQTTStatus_t MQTTPropGet_UserProp ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , MQTTUserProperty_t * pUserProperty )` |
| [`net\mqtt\MQTTPropGet_WildcardId`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2773) | `MQTTStatus_t MQTTPropGet_WildcardId ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex , uint8_t * pWildcardAvailable )` |
| [`net\mqtt\MQTTPropertyBuilder_Init`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1997) | `MQTTStatus_t MQTTPropertyBuilder_Init ( MQTTPropBuilder_t * pPropertyBuilder , uint8_t * buffer , size_t length )` |
| [`net\mqtt\MQTT_DeserializeAck`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1838) | `MQTTStatus_t MQTT_DeserializeAck ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTReasonCodeInfo_t * pReasonCode , MQTTPropBuilder_t * pPropBuffer , const MQTTConnectionProperties_t * pConnectProperties )` |
| [`net\mqtt\MQTT_DeserializeConnAck`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1858) | `MQTTStatus_t MQTT_DeserializeConnAck ( const MQTTPacketInfo_t * pIncomingPacket , bool * pSessionPresent , MQTTPropBuilder_t * pPropBuffer , MQTTConnectionProperties_t * pConnectProperties )` |
| [`net\mqtt\MQTT_DeserializeDisconnect`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3209) | `MQTTStatus_t MQTT_DeserializeDisconnect ( const MQTTPacketInfo_t * pPacket , uint32_t maxPacketSize , MQTTReasonCodeInfo_t * pDisconnectInfo , MQTTPropBuilder_t * pPropBuffer )` |
| [`net\mqtt\MQTT_DeserializePublish`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1786) | `MQTTStatus_t MQTT_DeserializePublish ( const MQTTPacketInfo_t * pIncomingPacket , uint16_t * pPacketId , MQTTPublishInfo_t * pPublishInfo , MQTTPropBuilder_t * propBuffer , uint32_t maxPacketSize , uint16_t topicAliasMax )` |
| [`net\mqtt\MQTT_GetAckPacketSize`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3148) | `MQTTStatus_t MQTT_GetAckPacketSize ( uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , size_t ackPropertyLength )` |
| [`net\mqtt\MQTT_GetConnectPacketSize`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L861) | `MQTTStatus_t MQTT_GetConnectPacketSize ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize )` |
| [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1580) | `MQTTStatus_t MQTT_GetDisconnectPacketSize ( const MQTTPropBuilder_t * pDisconnectProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize , const MQTTSuccessFailReasonCode_t * pReasonCode )` |
| [`net\mqtt\MQTT_GetIncomingPacketTypeAndLength`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1925) | `MQTTStatus_t MQTT_GetIncomingPacketTypeAndLength ( TransportRecv_t readFunc , NetworkContext_t * pNetworkContext , MQTTPacketInfo_t * pIncomingPacket )` |
| [`net\mqtt\MQTT_GetNextPropertyType`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2541) | Get the property type at the current index in the property builder. `MQTTStatus_t MQTT_GetNextPropertyType ( const MQTTPropBuilder_t * pPropertyBuilder , const size_t * currentIndex , uint8_t * property )` |
| [`net\mqtt\MQTT_GetPingreqPacketSize`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1673) | `MQTTStatus_t MQTT_GetPingreqPacketSize ( uint32_t * pPacketSize )` |
| [`net\mqtt\MQTT_GetPublishPacketSize`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1300) | `MQTTStatus_t MQTT_GetPublishPacketSize ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )` |
| [`net\mqtt\MQTT_GetSubscribePacketSize`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1007) | `MQTTStatus_t MQTT_GetSubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )` |
| [`net\mqtt\MQTT_GetUnsubscribePacketSize`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1147) | `MQTTStatus_t MQTT_GetUnsubscribePacketSize ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint32_t * pRemainingLength , uint32_t * pPacketSize , uint32_t maxPacketSize )` |
| [`net\mqtt\MQTT_InitConnect`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1982) | `MQTTStatus_t MQTT_InitConnect ( MQTTConnectionProperties_t * pConnectProperties )` |
| [`net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1949) | `MQTTStatus_t MQTT_ProcessIncomingPacketTypeAndLength ( const uint8_t * pBuffer , const size_t * pIndex , MQTTPacketInfo_t * pIncomingPacket )` |
| [`net\mqtt\MQTT_SerializeAck`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1535) | `MQTTStatus_t MQTT_SerializeAck ( const MQTTFixedBuffer_t * pFixedBuffer , uint8_t packetType , uint16_t packetId , const MQTTPropBuilder_t * pAckProperties , const MQTTSuccessFailReasonCode_t * pReasonCode )` |
| [`net\mqtt\MQTT_SerializeConnect`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L932) | `MQTTStatus_t MQTT_SerializeConnect ( const MQTTConnectInfo_t * pConnectInfo , const MQTTPublishInfo_t * pWillInfo , const MQTTPropBuilder_t * pConnectProperties , const MQTTPropBuilder_t * pWillProperties , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )` |
| [`net\mqtt\MQTT_SerializeDisconnect`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1642) | `MQTTStatus_t MQTT_SerializeDisconnect ( const MQTTPropBuilder_t * pDisconnectProperties , const MQTTSuccessFailReasonCode_t * pReasonCode , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )` |
| [`net\mqtt\MQTT_SerializePingreq`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1715) | `MQTTStatus_t MQTT_SerializePingreq ( const MQTTFixedBuffer_t * pFixedBuffer )` |
| [`net\mqtt\MQTT_SerializePublish`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1375) | `MQTTStatus_t MQTT_SerializePublish ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )` |
| [`net\mqtt\MQTT_SerializePublishHeader`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1480) | `MQTTStatus_t MQTT_SerializePublishHeader ( const MQTTPublishInfo_t * pPublishInfo , const MQTTPropBuilder_t * pPublishProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer , size_t * pHeaderSize )` |
| [`net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1396) | `MQTTStatus_t MQTT_SerializePublishHeaderWithoutTopic ( const MQTTPublishInfo_t * pPublishInfo , uint32_t remainingLength , uint8_t * pBuffer , size_t * headerSize )` |
| [`net\mqtt\MQTT_SerializeSubscribe`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1082) | `MQTTStatus_t MQTT_SerializeSubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pSubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )` |
| [`net\mqtt\MQTT_SerializeUnsubscribe`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1232) | `MQTTStatus_t MQTT_SerializeUnsubscribe ( const MQTTSubscribeInfo_t * pSubscriptionList , size_t subscriptionCount , const MQTTPropBuilder_t * pUnsubscribeProperties , uint16_t packetId , uint32_t remainingLength , const MQTTFixedBuffer_t * pFixedBuffer )` |
| [`net\mqtt\MQTT_SkipNextProperty`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2611) | Skip the next property in the property builder without extracting its value. `MQTTStatus_t MQTT_SkipNextProperty ( const MQTTPropBuilder_t * pPropertyBuilder , size_t * currentIndex )` |
| [`net\mqtt\MQTT_UpdateDuplicatePublishFlag`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L1964) | `MQTTStatus_t MQTT_UpdateDuplicatePublishFlag ( uint8_t * pHeader , bool set )` |
| [`net\mqtt\MQTT_ValidateConnectProperties`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2028) | `MQTTStatus_t MQTT_ValidateConnectProperties ( const MQTTPropBuilder_t * pPropertyBuilder , bool * isRequestProblemInfoSet , uint32_t * pPacketMaxSizeValue )` |
| [`net\mqtt\MQTT_ValidateDisconnectProperties`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3167) | `MQTTStatus_t MQTT_ValidateDisconnectProperties ( uint32_t connectSessionExpiry , const MQTTPropBuilder_t * pPropertyBuilder )` |
| [`net\mqtt\MQTT_ValidatePublishAckProperties`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3095) | `MQTTStatus_t MQTT_ValidatePublishAckProperties ( const MQTTPropBuilder_t * pPropertyBuilder )` |
| [`net\mqtt\MQTT_ValidatePublishParams`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3079) | `MQTTStatus_t MQTT_ValidatePublishParams ( const MQTTPublishInfo_t * pPublishInfo , uint8_t retainAvailable , uint8_t maxQos , uint16_t topicAlias , uint32_t maxPacketSize )` |
| [`net\mqtt\MQTT_ValidatePublishProperties`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3036) | `MQTTStatus_t MQTT_ValidatePublishProperties ( uint16_t serverTopicAliasMax , const MQTTPropBuilder_t * propBuilder , uint16_t * topicAlias )` |
| [`net\mqtt\MQTT_ValidateSubscribeProperties`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2477) | `MQTTStatus_t MQTT_ValidateSubscribeProperties ( bool isSubscriptionIdAvailable , const MQTTPropBuilder_t * propBuilder )` |
| [`net\mqtt\MQTT_ValidateUnsubscribeProperties`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L3107) | `MQTTStatus_t MQTT_ValidateUnsubscribeProperties ( const MQTTPropBuilder_t * pPropertyBuilder )` |
| [`net\mqtt\MQTT_ValidateWillProperties`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2011) | `MQTTStatus_t MQTT_ValidateWillProperties ( const MQTTPropBuilder_t * pPropertyBuilder )` |
| [`net\mqtt\updateContextWithConnectProps`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_serializer.h#L2517) | Updates the MQTT context with connect properties from the property builder. `MQTTStatus_t updateContextWithConnectProps ( const MQTTPropBuilder_t * pPropBuilder , MQTTConnectionProperties_t * pConnectProperties )` |

#### `core_mqtt_state.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\mqtt\MQTT_CalculateStateAck`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L162) | `MQTTPublishState_t MQTT_CalculateStateAck ( MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTQoS_t qos )` |
| [`net\mqtt\MQTT_CalculateStatePublish`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L100) | `MQTTPublishState_t MQTT_CalculateStatePublish ( MQTTStateOperation_t opType , MQTTQoS_t qos )` |
| [`net\mqtt\MQTT_PublishToResend`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L284) | `uint16_t MQTT_PublishToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor )` |
| [`net\mqtt\MQTT_PubrelToResend`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L212) | `uint16_t MQTT_PubrelToResend ( const MQTTContext_t * pMqttContext , MQTTStateCursor_t * pCursor , MQTTPublishState_t * pState )` |
| [`net\mqtt\MQTT_RemoveStateRecord`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L143) | `MQTTStatus_t MQTT_RemoveStateRecord ( const MQTTContext_t * pMqttContext , uint16_t packetId )` |
| [`net\mqtt\MQTT_ReserveState`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L81) | `MQTTStatus_t MQTT_ReserveState ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTQoS_t qos )` |
| [`net\mqtt\MQTT_State_strerror`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L301) | `const char * MQTT_State_strerror ( MQTTPublishState_t state )` |
| [`net\mqtt\MQTT_UpdateStateAck`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L187) | `MQTTStatus_t MQTT_UpdateStateAck ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTPubAckType_t packetType , MQTTStateOperation_t opType , MQTTPublishState_t * pNewState )` |
| [`net\mqtt\MQTT_UpdateStatePublish`](../../third_party/lmx_c99_compact/vendor/coremqtt/source/include/core_mqtt_state.h#L122) | `MQTTStatus_t MQTT_UpdateStatePublish ( const MQTTContext_t * pMqttContext , uint16_t packetId , MQTTStateOperation_t opType , MQTTQoS_t qos , MQTTPublishState_t * pNewState )` |

[Все группы операторов](../operators.ru.md)
