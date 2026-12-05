# Сообщения MQTT

Сообщения MQTT — библиотека coreMQTT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\mqtt`.

MQTT передаёт сообщения через broker по именованным темам. Подключитесь, оформите подписки, публикуйте сообщения и обслуживайте сетевой цикл. QoS и идентификаторы пакетов определяют подтверждения доставки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| coreMQTT | [Справка](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L32746) | Клиентское состояние MQTT с функциями транспорта, часов и обработки событий, предоставленными приложением. |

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

- [`net\mqtt\MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L35276)
- [`net\mqtt\MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L35281)
- [`net\mqtt\MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L35310)
- [`net\mqtt\MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L35311)
- [`net\mqtt\MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L35314)
- [`net\mqtt\MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L35316)
- [`net\mqtt\MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L35338)
- [`net\mqtt\MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L35342)
- [`net\mqtt\MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L35346)
- [`net\mqtt\MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L35347)
- [`net\mqtt\MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L35363)
- [`net\mqtt\MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L35364)
- [`net\mqtt\MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L35370)
- [`net\mqtt\updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L35371) — Обновить контекст MQTT свойствами подключения из конструктора свойств.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `pSessionExpiry` | Get читает свойство из конструктора по currentIndex, продвигает индекс после успеха и возвращает срок сеанса в секундах через pSessionExpiry. |
| `pConnectInfo`, `pWillInfo`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pReasonCode` | Входные параметры подключения, завещания или отключения и их свойства определяют размер соответствующего пакета. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Выходы получают поле Remaining Length и полный размер пакета; maxPacketSize задаёт допустимый максимум. Все размеры — байты. |

- [`net\mqtt\MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L35298)
- [`net\mqtt\MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L35319)
- [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L35320)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`pConnectProperties` — изменяемая структура MQTTConnectionProperties_t; MQTT_InitConnect задаёт её начальные значения.

- [`net\mqtt\MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L35332)

<a id="purpose-security"></a>
## Идентификация и защищённый канал

Идентификатор клиента, учётные данные и TLS-настройки задаются до подключения.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `pOptionalMqttPacketType`, `currentIndex` | Конструктор хранит свойства аутентификации. Add может проверять их допустимость для pOptionalMqttPacketType; Get читает по currentIndex и продвигает его после успеха. |
| `authData`, `authDataLength`, `authMethod`, `authMethodLength` | Входные данные и имя метода аутентификации передаются с отдельными длинами в байтах. |
| `pAuthData`, `pAuthDataLen`, `pAuthMethod`, `pAuthMethodLen` | Выходные указатели и длины получают данные и имя метода из свойства; строки передаются вместе с длиной. |

- [`net\mqtt\MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L35264)
- [`net\mqtt\MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L35265)
- [`net\mqtt\MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L35283)
- [`net\mqtt\MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L35284)

<a id="purpose-subscription"></a>
## Подписки

Подписка связывает фильтр тем с доставкой входящих сообщений; unsubscribe снимает эту связь.

| Аргументы | Назначение и применение |
| --- | --- |
| `pContext`, `pSubscriptionList`, `subscriptionCount`, `packetId` | Контекст отправляет subscriptionCount записей подписки или отписки из pSubscriptionList. packetId связывает запрос с SUBACK/UNSUBACK. |
| `pPropertyBuilder`, `pSubscribeProperties`, `pUnsubscribeProperties`, `propBuilder`, `pOptionalMqttPacketType` | Конструкторы задают свойства пакета. Необязательный тип позволяет Add проверить допустимость свойства; Validate проверяет набор перед отправкой. |
| `subscriptionId`, `pSubscriptionId`, `currentIndex`, `isSubscriptionIdAvailable` | subscriptionId добавляется в свойства; Get возвращает его через pSubscriptionId и продвигает currentIndex. isSubscriptionIdAvailable сообщает, разрешает ли сервер такие идентификаторы. |
| `pRemainingLength`, `pPacketSize`, `remainingLength`, `maxPacketSize`, `pFixedBuffer` | Get вычисляет Remaining Length и полный размер в байтах с учётом maxPacketSize; Serialize получает рассчитанный remainingLength и записывает пакет в pFixedBuffer. |

- [`net\mqtt\MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L35277)
- [`net\mqtt\MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L35301)
- [`net\mqtt\MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L35328)
- [`net\mqtt\MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L35330)
- [`net\mqtt\MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L35353)
- [`net\mqtt\MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L35354)
- [`net\mqtt\MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L35358)
- [`net\mqtt\MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L35359)
- [`net\mqtt\MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L35368)
- [`net\mqtt\MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L35369)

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

- [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L35269)
- [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L35270)
- [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L35275)
- [`net\mqtt\MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L35278)
- [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L35279)
- [`net\mqtt\MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L35308)
- [`net\mqtt\MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L35315)
- [`net\mqtt\MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L35335) — Проверить соответствие фильтра имени темы по правилам MQTT 5.0.
- [`net\mqtt\MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L35339)
- [`net\mqtt\MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L35340)
- [`net\mqtt\MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L35350)
- [`net\mqtt\MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L35351)
- [`net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L35352)
- [`net\mqtt\MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L35360)
- [`net\mqtt\MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L35362)
- [`net\mqtt\MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L35365)
- [`net\mqtt\MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L35366)
- [`net\mqtt\MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L35367)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex` | Источник свойств и индекс чтения; Get продвигает индекс после успешного извлечения. |
| `pMessageExpiry`, `pPayloadFormat`, `pResponseTopic`, `pResponseTopicLength`, `pTopicAlias`, `pTopicAliasMax` | Выходы получают срок сообщения в секундах, признак формата, тему ответа с байтовой длиной, псевдоним темы или его максимальное значение. |
| `pPublishInfo`, `pPublishProperties`, `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Сведения о публикации и свойства — вход расчёта; Remaining Length и полный размер возвращаются через указатели. maxPacketSize — предел в байтах. |

- [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L35289)
- [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L35290)
- [`net\mqtt\MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L35294)
- [`net\mqtt\MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L35302)
- [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L35303)
- [`net\mqtt\MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L35326)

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

- [`net\mqtt\MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L35266)
- [`net\mqtt\MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L35267)
- [`net\mqtt\MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L35268)
- [`net\mqtt\MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L35271)
- [`net\mqtt\MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L35272)
- [`net\mqtt\MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L35273)
- [`net\mqtt\MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L35274)
- [`net\mqtt\MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L35280)
- [`net\mqtt\MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L35307)
- [`net\mqtt\MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L35312)
- [`net\mqtt\MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L35313)
- [`net\mqtt\MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L35336)
- [`net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L35337)
- [`net\mqtt\MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L35341)
- [`net\mqtt\MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L35343)
- [`net\mqtt\MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L35344)
- [`net\mqtt\MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L35345)
- [`net\mqtt\MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L35348)
- [`net\mqtt\MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L35349)
- [`net\mqtt\MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L35355) — Пропустить следующее свойство в конструкторе свойств, не извлекая его значение.
- [`net\mqtt\MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L35356)
- [`net\mqtt\MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L35357)
- [`net\mqtt\MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L35361)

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

- [`net\mqtt\MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L35282)
- [`net\mqtt\MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L35285)
- [`net\mqtt\MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L35286)
- [`net\mqtt\MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L35287)
- [`net\mqtt\MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L35288)
- [`net\mqtt\MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L35291)
- [`net\mqtt\MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L35292)
- [`net\mqtt\MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L35293)
- [`net\mqtt\MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L35295)
- [`net\mqtt\MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L35296)
- [`net\mqtt\MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L35297)
- [`net\mqtt\MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L35299)
- [`net\mqtt\MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L35300)
- [`net\mqtt\MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L35304)
- [`net\mqtt\MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L35305)
- [`net\mqtt\MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L35317)
- [`net\mqtt\MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L35318)
- [`net\mqtt\MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L35321)
- [`net\mqtt\MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L35322) — Получить тип свойства по текущему индексу в построителе свойств.
- [`net\mqtt\MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L35323)
- [`net\mqtt\MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L35324) — Получить читаемое строковое представление типа пакета MQTT.
- [`net\mqtt\MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L35325)
- [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L35327)
- [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L35329)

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

- [`net\mqtt\MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L35306)
- [`net\mqtt\MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L35331)
- [`net\mqtt\MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L35333)
- [`net\mqtt\MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L35334)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`pContext` и `packetId` выбирают ожидающую подтверждения публикацию QoS > 0. CancelCallback снимает её callback с ожидания; уже отправленную публикацию он не отменяет.

- [`net\mqtt\MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L35309)

[Все группы операторов](../operators.ru.md)
