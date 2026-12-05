# Сообщения MQTT

Сообщения MQTT — библиотека coreMQTT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\mqtt`.

MQTT передаёт сообщения через broker по именованным темам. Подключитесь, оформите подписки, публикуйте сообщения и обслуживайте сетевой цикл. QoS и идентификаторы пакетов определяют подтверждения доставки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| coreMQTT | [Справка](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L29556) | Клиентское состояние MQTT с функциями транспорта, часов и обработки событий, предоставленными приложением. |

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

- [`net\mqtt\MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L30151)
- [`net\mqtt\MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L30175)
- [`net\mqtt\MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L30360)
- [`net\mqtt\MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L29702)
- [`net\mqtt\MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L30189)
- [`net\mqtt\MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L30392)
- [`net\mqtt\MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L30375)
- [`net\mqtt\MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L30380)
- [`net\mqtt\MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L29733)
- [`net\mqtt\MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L29921)
- [`net\mqtt\MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L30825)
- [`net\mqtt\MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L30257)
- [`net\mqtt\MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L30493)
- [`net\mqtt\updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L30473) — Обновить контекст MQTT свойствами подключения из конструктора свойств.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `pSessionExpiry` | Get читает свойство из конструктора по currentIndex, продвигает индекс после успеха и возвращает срок сеанса в секундах через pSessionExpiry. |
| `pConnectInfo`, `pWillInfo`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pReasonCode` | Входные параметры подключения, завещания или отключения и их свойства определяют размер соответствующего пакета. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Выходы получают поле Remaining Length и полный размер пакета; maxPacketSize задаёт допустимый максимум. Все размеры — байты. |

- [`net\mqtt\MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L30717)
- [`net\mqtt\MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L30340)
- [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29685)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`pConnectProperties` — изменяемая структура MQTTConnectionProperties_t; MQTT_InitConnect задаёт её начальные значения.

- [`net\mqtt\MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L30350)

<a id="purpose-security"></a>
## Идентификация и защищённый канал

Идентификатор клиента, учётные данные и TLS-настройки задаются до подключения.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `pOptionalMqttPacketType`, `currentIndex` | Конструктор хранит свойства аутентификации. Add может проверять их допустимость для pOptionalMqttPacketType; Get читает по currentIndex и продвигает его после успеха. |
| `authData`, `authDataLength`, `authMethod`, `authMethodLength` | Входные данные и имя метода аутентификации передаются с отдельными длинами в байтах. |
| `pAuthData`, `pAuthDataLen`, `pAuthMethod`, `pAuthMethodLen` | Выходные указатели и длины получают данные и имя метода из свойства; строки передаются вместе с длиной. |

- [`net\mqtt\MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L29777)
- [`net\mqtt\MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L29790)
- [`net\mqtt\MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L30517)
- [`net\mqtt\MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L30530)

<a id="purpose-subscription"></a>
## Подписки

Подписка связывает фильтр тем с доставкой входящих сообщений; unsubscribe снимает эту связь.

| Аргументы | Назначение и применение |
| --- | --- |
| `pContext`, `pSubscriptionList`, `subscriptionCount`, `packetId` | Контекст отправляет subscriptionCount записей подписки или отписки из pSubscriptionList. packetId связывает запрос с SUBACK/UNSUBACK. |
| `pPropertyBuilder`, `pSubscribeProperties`, `pUnsubscribeProperties`, `propBuilder`, `pOptionalMqttPacketType` | Конструкторы задают свойства пакета. Необязательный тип позволяет Add проверить допустимость свойства; Validate проверяет набор перед отправкой. |
| `subscriptionId`, `pSubscriptionId`, `currentIndex`, `isSubscriptionIdAvailable` | subscriptionId добавляется в свойства; Get возвращает его через pSubscriptionId и продвигает currentIndex. isSubscriptionIdAvailable сообщает, разрешает ли сервер такие идентификаторы. |
| `pRemainingLength`, `pPacketSize`, `remainingLength`, `maxPacketSize`, `pFixedBuffer` | Get вычисляет Remaining Length и полный размер в байтах с учётом maxPacketSize; Serialize получает рассчитанный remainingLength и записывает пакет в pFixedBuffer. |

- [`net\mqtt\MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L30163)
- [`net\mqtt\MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L30753)
- [`net\mqtt\MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29951)
- [`net\mqtt\MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29966)
- [`net\mqtt\MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L29997)
- [`net\mqtt\MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L30012)
- [`net\mqtt\MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L29857)
- [`net\mqtt\MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L29862)
- [`net\mqtt\MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L29563)
- [`net\mqtt\MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L30488)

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

- [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L30139)
- [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L29601)
- [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L29842)
- [`net\mqtt\MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L30114)
- [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L30102)
- [`net\mqtt\MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L30269)
- [`net\mqtt\MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L29670)
- [`net\mqtt\MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L29981) — Проверить соответствие фильтра имени темы по правилам MQTT 5.0.
- [`net\mqtt\MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L29876)
- [`net\mqtt\MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L30440)
- [`net\mqtt\MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L29907)
- [`net\mqtt\MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L29892)
- [`net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L30202)
- [`net\mqtt\MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L29588)
- [`net\mqtt\MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L30063)
- [`net\mqtt\MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L30483)
- [`net\mqtt\MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L30232)
- [`net\mqtt\MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L30245)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex` | Источник свойств и индекс чтения; Get продвигает индекс после успешного извлечения. |
| `pMessageExpiry`, `pPayloadFormat`, `pResponseTopic`, `pResponseTopicLength`, `pTopicAlias`, `pTopicAliasMax` | Выходы получают срок сообщения в секундах, признак формата, тему ответа с байтовой длиной, псевдоним темы или его максимальное значение. |
| `pPublishInfo`, `pPublishProperties`, `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Сведения о публикации и свойства — вход расчёта; Remaining Length и полный размер возвращаются через указатели. maxPacketSize — предел в байтах. |

- [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L30605)
- [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L30617)
- [`net\mqtt\MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L30668)
- [`net\mqtt\MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L30765)
- [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L30777)
- [`net\mqtt\MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29717)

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

- [`net\mqtt\MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L29803)
- [`net\mqtt\MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L29816)
- [`net\mqtt\MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L30127)
- [`net\mqtt\MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L29829)
- [`net\mqtt\MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L30090)
- [`net\mqtt\MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L29613)
- [`net\mqtt\MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L29625)
- [`net\mqtt\MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L30837)
- [`net\mqtt\MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L30281)
- [`net\mqtt\MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L30416)
- [`net\mqtt\MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L30429)
- [`net\mqtt\MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L30370)
- [`net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L30325)
- [`net\mqtt\MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L30452)
- [`net\mqtt\MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L30035)
- [`net\mqtt\MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L30048)
- [`net\mqtt\MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L30217)
- [`net\mqtt\MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L30313)
- [`net\mqtt\MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L30402)
- [`net\mqtt\MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L30504) — Пропустить следующее свойство в конструкторе свойств, не извлекая его значение.
- [`net\mqtt\MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L30291)
- [`net\mqtt\MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L30301)
- [`net\mqtt\MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L30077)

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

- [`net\mqtt\MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L30543)
- [`net\mqtt\MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L30556)
- [`net\mqtt\MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L30569)
- [`net\mqtt\MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L30581)
- [`net\mqtt\MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L30593)
- [`net\mqtt\MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L30630)
- [`net\mqtt\MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L30642)
- [`net\mqtt\MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L30655)
- [`net\mqtt\MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L30680)
- [`net\mqtt\MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L30692)
- [`net\mqtt\MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L30705)
- [`net\mqtt\MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L30729)
- [`net\mqtt\MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L30741)
- [`net\mqtt\MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L30789)
- [`net\mqtt\MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L30801)
- [`net\mqtt\MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29935)
- [`net\mqtt\MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L30872)
- [`net\mqtt\MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L29576)
- [`net\mqtt\MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L30813) — Получить тип свойства по текущему индексу в построителе свойств.
- [`net\mqtt\MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L30365)
- [`net\mqtt\MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L30883) — Получить читаемое строковое представление типа пакета MQTT.
- [`net\mqtt\MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L30462)
- [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L30849)
- [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L30861)

<a id="example-capi_587391547ed397fb"></a>
#### Пример: `net\mqtt\MQTT_GetPacketId`

Чтение первого идентификатора пакета подготовленного контекста с продвижением счётчика.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\mqtt\coremqtt\prepared\MQTT_GetPacketId(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pContext` | Корректно инициализированный `MQTTContext_t` с `nextPacketId = 1` и без активных операций; перед проверкой сбрасывается. |

Условия примера:

- Используйте настроенные обработчики состояния до и после вызова и исключительное владение контекстом. Вызов продвигает счётчик, но не отправляет пакет.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx#L72)


### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `buffer`, `length` | Конструктор использует переданный буфер свойств ёмкостью length байтов. |
| `pContext`, `pTransportInterface`, `getTimeFunction`, `userCallback`, `pNetworkBuffer` | Инициализируемый контекст получает транспорт send/recv, часы в миллисекундах, обработчик событий и рабочий сетевой буфер. |
| `storeFunction`, `retrieveFunction`, `clearFunction` | Обработчики сохраняют, извлекают и удаляют пакеты, ожидающие повторной передачи. |
| `pOutgoingPublishRecords`, `outgoingPublishCount`, `pIncomingPublishRecords`, `incomingPublishCount`, `pAckPropsBuf`, `ackPropsBufLength` | Массивы записей QoS и их ёмкости в элементах хранят исходящие/входящие публикации; pAckPropsBuf — буфер свойств ACK ёмкостью ackPropsBufLength байтов. |

- [`net\mqtt\MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L29746)
- [`net\mqtt\MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L29654)
- [`net\mqtt\MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L29639)
- [`net\mqtt\MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L29763)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`pContext` и `packetId` выбирают ожидающую подтверждения публикацию QoS > 0. CancelCallback снимает её callback с ожидания; уже отправленную публикацию он не отменяет.

- [`net\mqtt\MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L30024)

[Все группы операторов](../operators.ru.md)
