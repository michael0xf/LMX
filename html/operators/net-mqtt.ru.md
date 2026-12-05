# Сообщения MQTT

Сообщения MQTT — библиотека coreMQTT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\mqtt`.

MQTT передаёт сообщения через broker по именованным темам. Подключитесь, оформите подписки, публикуйте сообщения и обслуживайте сетевой цикл. QoS и идентификаторы пакетов определяют подтверждения доставки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| coreMQTT | [Справка](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3) | Клиентское состояние MQTT с функциями транспорта, часов и обработки событий, предоставленными приложением. |

## Содержание

- [Соединения и сеансы](#purpose-connection)
- [Идентификация и защищённый канал](#purpose-security)
- [Подписки](#purpose-subscription)
- [Публикация и сообщения](#purpose-messages)
- [Свойства, callback и диагностика](#purpose-configuration)

<a id="purpose-connection"></a>
## Соединения и сеансы

Подключение устанавливает сеанс с broker; сетевой цикл продвигает обмен и подтверждения.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `pContext`, `pConnectInfo`, `pWillInfo` | pContext хранит состояние клиента; pConnectInfo задаёт параметры подключения, pWillInfo — сообщение завещания, отправляемое брокером при потере клиента. |
| `pPropertyBuilder`, `pWillPropertyBuilder`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pPropBuilder` | Конструкторы содержат свойства соответствующего пакета. Add дописывает свойство; Serialize читает их. У updateContextWithConnectProps выход pConnectProperties имеет тип MQTTConnectionProperties_t и получает настройки из pPropBuilder. |
| `sessionExpiry`, `connectSessionExpiry`, `willDelayInterval`, `timeoutMs` | Срок сеанса и задержка завещания измеряются в секундах; connectSessionExpiry — значение, ранее согласованное при подключении. timeoutMs ограничивает ожидание ответа на подключение в миллисекундах. |
| `pPacket`, `maxPacketSize`, `pDisconnectInfo`, `pPropBuffer` | Deserialize читает пакет pPacket с пределом maxPacketSize байтов и записывает сведения об отключении в pDisconnectInfo, свойства — в pPropBuffer. |
| `remainingLength`, `pFixedBuffer`, `pReasonCode`, `pSessionPresent` | remainingLength — рассчитанное поле Remaining Length; pFixedBuffer — выход сериализации. pReasonCode задаёт причину отключения, pSessionPresent получает признак возобновлённого сеанса из CONNACK. |
| `pOptionalMqttPacketType`, `isRequestProblemInfoSet`, `pPacketMaxSizeValue` | Необязательный тип пакета включает проверку допустимости добавляемого свойства. ValidateConnectProperties возвращает через isRequestProblemInfoSet наличие Request Problem Information, через pPacketMaxSizeValue — Maximum Packet Size. |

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
- [`net\mqtt\updateContextWithConnectProps`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2519) — Обновить контекст MQTT свойствами подключения из конструктора свойств.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `pSessionExpiry` | Get читает свойство из конструктора по currentIndex, продвигает индекс после успеха и возвращает срок сеанса в секундах через pSessionExpiry. |
| `pConnectInfo`, `pWillInfo`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pReasonCode` | Входные параметры подключения, завещания или отключения и их свойства определяют размер соответствующего пакета. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Выходы получают поле Remaining Length и полный размер пакета; maxPacketSize задаёт допустимый максимум. Все размеры — байты. |

- [`net\mqtt\MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1472)
- [`net\mqtt\MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1773)
- [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1790)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`pConnectProperties` — изменяемая структура MQTTConnectionProperties_t; MQTT_InitConnect задаёт её начальные значения.

- [`net\mqtt\MQTT_InitConnect`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1964)

<a id="purpose-security"></a>
## Идентификация и защищённый канал

Идентификатор клиента, учётные данные и TLS-настройки задаются до подключения.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `pOptionalMqttPacketType`, `currentIndex` | Конструктор хранит свойства аутентификации. Add может проверять их допустимость для pOptionalMqttPacketType; Get читает по currentIndex и продвигает его после успеха. |
| `authData`, `authDataLength`, `authMethod`, `authMethodLength` | Входные данные и имя метода аутентификации передаются с отдельными длинами в байтах. |
| `pAuthData`, `pAuthDataLen`, `pAuthMethod`, `pAuthMethodLen` | Выходные указатели и длины получают данные и имя метода из свойства; строки передаются вместе с длиной. |

- [`net\mqtt\MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L981)
- [`net\mqtt\MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L996)
- [`net\mqtt\MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1254)
- [`net\mqtt\MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1269)

<a id="purpose-subscription"></a>
## Подписки

Подписка связывает фильтр тем с доставкой входящих сообщений; unsubscribe снимает эту связь.

| Аргументы | Назначение и применение |
| --- | --- |
| `pContext`, `pSubscriptionList`, `subscriptionCount`, `packetId` | Контекст отправляет subscriptionCount записей подписки или отписки из pSubscriptionList. packetId связывает запрос с SUBACK/UNSUBACK. |
| `pPropertyBuilder`, `pSubscribeProperties`, `pUnsubscribeProperties`, `propBuilder`, `pOptionalMqttPacketType` | Конструкторы задают свойства пакета. Необязательный тип позволяет Add проверить допустимость свойства; Validate проверяет набор перед отправкой. |
| `subscriptionId`, `pSubscriptionId`, `currentIndex`, `isSubscriptionIdAvailable` | subscriptionId добавляется в свойства; Get возвращает его через pSubscriptionId и продвигает currentIndex. isSubscriptionIdAvailable сообщает, разрешает ли сервер такие идентификаторы. |
| `pRemainingLength`, `pPacketSize`, `remainingLength`, `maxPacketSize`, `pFixedBuffer` | Get вычисляет Remaining Length и полный размер в байтах с учётом maxPacketSize; Serialize получает рассчитанный remainingLength и записывает пакет в pFixedBuffer. |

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
## Публикация и сообщения

Публикация задаёт тему, payload и QoS; подтверждения относятся к конкретным сообщениям.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `pContext`, `pMqttContext`, `pPublishInfo`, `pIncomingPacket`, `pPacketId`, `packetId` | Контекст и pPublishInfo описывают публикацию. Deserialize читает pIncomingPacket и заполняет pPublishInfo/pPacketId; Publish и Serialize читают сведения и packetId. |
| `pPropertyBuilder`, `pPublishProperties`, `propBuffer`, `propBuilder`, `pOptionalMqttPacketType` | Конструкторы содержат свойства публикации: Add дописывает, Serialize читает, Deserialize заполняет propBuffer. Необязательный тип пакета используется для проверки свойства. |
| `messageExpiry`, `payloadFormat`, `responseTopic`, `responseTopicLength`, `topicAlias`, `topicAliasMax`, `serverTopicAliasMax`, `retainAvailable`, `maxQos`, `maxPacketSize` | Свойства задают срок сообщения в секундах, формат полезных данных, тему ответа с длиной в байтах и псевдоним темы. Пределы alias/QoS/размера и retainAvailable проверяются перед отправкой; ValidatePublishProperties записывает найденный псевдоним через topicAlias. |
| `pTopicName`, `topicNameLength`, `pTopicFilter`, `topicFilterLength`, `pIsMatch` | MatchTopic сравнивает имя темы и фильтр заданных байтовых длин; pIsMatch получает результат при MQTTSuccess. |
| `opType`, `qos`, `pCursor`, `pNewState` | opType и qos выбирают переход состояния; pNewState получает новое состояние. pCursor хранит положение обхода публикаций для повторной отправки. |
| `remainingLength`, `pFixedBuffer`, `pBuffer`, `pHeaderSize`, `headerSize`, `pHeader`, `set` | Сериализация пишет в pFixedBuffer/pBuffer, получая рассчитанный Remaining Length; pHeaderSize/headerSize возвращает длину заголовка в байтах. pHeader — изменяемый заголовок, set включает или снимает DUP. |

- [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1055)
- [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1069)
- [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1140)
- [`net\mqtt\MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1183)
- [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1197)
- [`net\mqtt\MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1612)
- [`net\mqtt\MQTT_DeserializePublish`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1714)
- [`net\mqtt\MQTT_MatchTopic`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2009) — Проверить соответствие фильтра имени темы по правилам MQTT 5.0.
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

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex` | Источник свойств и индекс чтения; Get продвигает индекс после успешного извлечения. |
| `pMessageExpiry`, `pPayloadFormat`, `pResponseTopic`, `pResponseTopicLength`, `pTopicAlias`, `pTopicAliasMax` | Выходы получают срок сообщения в секундах, признак формата, тему ответа с байтовой длиной, псевдоним темы или его максимальное значение. |
| `pPublishInfo`, `pPublishProperties`, `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Сведения о публикации и свойства — вход расчёта; Remaining Length и полный размер возвращаются через указатели. maxPacketSize — предел в байтах. |

- [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1342)
- [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1356)
- [`net\mqtt\MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1414)
- [`net\mqtt\MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1528)
- [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1542)
- [`net\mqtt\MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1870)

<a id="purpose-configuration"></a>
## Свойства, callback и диагностика

Свойства дополняют сообщения и сеанс, а callback сообщает о поступивших данных и смене состояния.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `pAckProperties`, `pPropBuffer`, `pOptionalMqttPacketType`, `currentIndex` | Add дописывает свойства, Serialize читает pAckProperties, Deserialize заполняет pPropBuffer. Необязательный тип проверяет допустимость свойства; SkipNextProperty продвигает currentIndex. |
| `contentType`, `contentTypeLength`, `pCorrelationData`, `correlationLength`, `pReasonString`, `reasonStringLength`, `userProperty` | Тип содержимого, данные корреляции и строка причины передаются с длиной в байтах; userProperty задаёт пару имени и значения. |
| `maxPacketSize`, `receiveMax`, `requestProblemInfo`, `requestResponseInfo` | Свойства объявляют максимальный размер пакета в байтах, предел неподтверждённых публикаций и запрос дополнительной информации о проблемах/ответах. |
| `pContext`, `pMqttContext`, `packetId`, `packetType`, `opType`, `qos`, `pCursor`, `pState`, `pNewState` | Контекст, идентификатор пакета и тип ACK определяют запись протокола; opType/qos задают переход. pNewState возвращает новое состояние, pCursor/pState поддерживают обход PUBREL для повторной отправки. |
| `pIncomingPacket`, `pPacketId`, `pReasonCode`, `pSessionPresent`, `pConnectProperties` | Deserialize читает пакет и возвращает идентификатор, причину и признак сеанса. pConnectProperties задаёт ограничения при разборе ACK и получает свойства соединения при разборе CONNACK; SerializeAck читает pReasonCode. |
| `pBuffer`, `pIndex`, `pFixedBuffer`, `pAllocatedMem`, `pVec` | ProcessIncomingPacketTypeAndLength читает pBuffer до границы pIndex и заполняет pIncomingPacket. Сериализация пишет в pFixedBuffer; SerializeMQTTVec соединяет участки pVec в заранее выделенной pAllocatedMem. |
| `state`, `status` | Значение состояния публикации или код статуса, для которого возвращается текстовое описание. |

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
- [`net\mqtt\MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2299) — Пропустить следующее свойство в конструкторе свойств, не извлекая его значение.
- [`net\mqtt\MQTT_State_strerror`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2312)
- [`net\mqtt\MQTT_Status_strerror`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2324)
- [`net\mqtt\MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L2381)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `property`, `pUserProperty` | Get читает свойство по currentIndex и продвигает индекс; GetNextPropertyType только сообщает тип через property. pUserProperty получает пару имени и значения. |
| `pClientId`, `pClientIdLength`, `pContentType`, `pContentTypeLength`, `pCorrelationData`, `pCorrelationDataLength`, `pReasonString`, `pReasonStringLength`, `pResponseInfo`, `pResponseInfoLength`, `pServerRef`, `pServerRefLength` | Выходные указатели получают идентификатор клиента, тип содержимого, данные корреляции, причину, информацию ответа или ссылку на сервер; парные Length возвращают число байтов. |
| `pMaxPacketSize`, `pMaxQos`, `pReceiveMax`, `pRetainAvailable`, `pServerKeepAlive`, `pSharedSubAvailable`, `pSubsIdAvailable`, `pWildcardAvailable` | Выходы получают объявленные сервером ограничения и возможности. Размер пакета — байты, keepalive — секунды; остальные значения — предел QoS/числа неподтверждённых публикаций или логические признаки. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize`, `ackPropertyLength` | Расчёт возвращает Remaining Length и полный размер пакета с учётом длины свойств ACK и допустимого максимума; все размеры — байты. |
| `pVec`, `pOutput`, `readFunc`, `pNetworkContext`, `pIncomingPacket` | pOutput получает суммарную длину участков pVec в байтах. readFunc читает транспорт с pNetworkContext и заполняет тип и длину пакета pIncomingPacket. |
| `pContext`, `packetType`, `pSubackPacket`, `pUnsubackPacket`, `pPayloadStart`, `pPayloadSize` | pContext выдаёт очередной идентификатор пакета; packetType выбирает текстовое имя. Разбор SUBACK/UNSUBACK возвращает указатель на коды причин через pPayloadStart и длину через pPayloadSize. |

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
- [`net\mqtt\MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1820) — Получить тип свойства по текущему индексу в построителе свойств.
- [`net\mqtt\MQTT_GetPacketId`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1834)
- [`net\mqtt\MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1846) — Получить читаемое строковое представление типа пакета MQTT.
- [`net\mqtt\MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1858)
- [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1886)
- [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1917)

<a id="example-capi_587391547ed397fb"></a>
#### Пример: `net\mqtt\MQTT_GetPacketId`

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
| `pContext` | Корректно инициализированный `MQTTContext_t` с `nextPacketId = 1` и без активных операций; перед проверкой сбрасывается. |

Условия примера:

- Используйте настроенные обработчики состояния до и после вызова и исключительное владение контекстом. Вызов продвигает счётчик, но не отправляет пакет.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx#L71)


### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `buffer`, `length` | Конструктор использует переданный буфер свойств ёмкостью length байтов. |
| `pContext`, `pTransportInterface`, `getTimeFunction`, `userCallback`, `pNetworkBuffer` | Инициализируемый контекст получает транспорт send/recv, часы в миллисекундах, обработчик событий и рабочий сетевой буфер. |
| `storeFunction`, `retrieveFunction`, `clearFunction` | Обработчики сохраняют, извлекают и удаляют пакеты, ожидающие повторной передачи. |
| `pOutgoingPublishRecords`, `outgoingPublishCount`, `pIncomingPublishRecords`, `incomingPublishCount`, `pAckPropsBuf`, `ackPropsBufLength` | Массивы записей QoS и их ёмкости в элементах хранят исходящие/входящие публикации; pAckPropsBuf — буфер свойств ACK ёмкостью ackPropsBufLength байтов. |

- [`net\mqtt\MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1584)
- [`net\mqtt\MQTT_Init`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1948)
- [`net\mqtt\MQTT_InitRetransmits`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1976)
- [`net\mqtt\MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1991)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`pContext` и `packetId` выбирают ожидающую подтверждения публикацию QoS > 0. CancelCallback снимает её callback с ожидания; уже отправленную публикацию он не отменяет.

- [`net\mqtt\MQTT_CancelCallback`](../../docs/core_catalog/bindings/control_extra_coremqtt.lm3#L1625)

[Все группы операторов](../operators.ru.md)
