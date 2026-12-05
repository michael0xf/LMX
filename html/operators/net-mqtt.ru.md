# Сообщения MQTT

Сообщения MQTT — библиотека coreMQTT.

[Все группы операторов](../operators.ru.md)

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
- `net\mqtt\updateContextWithConnectProps` — Обновить контекст MQTT свойствами подключения из конструктора свойств.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\mqtt\MQTTPropGet_SessionExpiry`
- `net\mqtt\MQTT_GetConnectPacketSize`
- `net\mqtt\MQTT_GetDisconnectPacketSize`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\mqtt\MQTT_InitConnect`

<a id="purpose-security"></a>
## Идентификация и защищённый канал

Идентификатор клиента, учётные данные и TLS-настройки задаются до подключения.

- `net\mqtt\MQTTPropAdd_AuthData`
- `net\mqtt\MQTTPropAdd_AuthMethod`
- `net\mqtt\MQTTPropGet_AuthData`
- `net\mqtt\MQTTPropGet_AuthMethod`

<a id="purpose-subscription"></a>
## Подписки

Подписка связывает фильтр тем с доставкой входящих сообщений; unsubscribe снимает эту связь.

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
## Публикация и сообщения

Публикация задаёт тему, payload и QoS; подтверждения относятся к конкретным сообщениям.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\mqtt\MQTTPropAdd_MessageExpiry`
- `net\mqtt\MQTTPropAdd_PayloadFormat`
- `net\mqtt\MQTTPropAdd_ResponseTopic`
- `net\mqtt\MQTTPropAdd_TopicAlias`
- `net\mqtt\MQTTPropAdd_TopicAliasMax`
- `net\mqtt\MQTT_CalculateStatePublish`
- `net\mqtt\MQTT_DeserializePublish`
- `net\mqtt\MQTT_MatchTopic` — Проверить соответствие фильтра имени темы по правилам MQTT 5.0.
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

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\mqtt\MQTTPropGet_MessageExpiryInterval`
- `net\mqtt\MQTTPropGet_PayloadFormatIndicator`
- `net\mqtt\MQTTPropGet_ResponseTopic`
- `net\mqtt\MQTTPropGet_TopicAlias`
- `net\mqtt\MQTTPropGet_TopicAliasMax`
- `net\mqtt\MQTT_GetPublishPacketSize`

<a id="purpose-configuration"></a>
## Свойства, callback и диагностика

Свойства дополняют сообщения и сеанс, а callback сообщает о поступивших данных и смене состояния.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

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
- `net\mqtt\MQTT_SkipNextProperty` — Пропустить следующее свойство в конструкторе свойств, не извлекая его значение.
- `net\mqtt\MQTT_State_strerror`
- `net\mqtt\MQTT_Status_strerror`
- `net\mqtt\MQTT_UpdateStateAck`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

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
- `net\mqtt\MQTT_GetNextPropertyType` — Получить тип свойства по текущему индексу в построителе свойств.
- `net\mqtt\MQTT_GetPacketId`
- `net\mqtt\MQTT_GetPacketTypeString` — Получить читаемое строковое представление типа пакета MQTT.
- `net\mqtt\MQTT_GetPingreqPacketSize`
- `net\mqtt\MQTT_GetSubAckStatusCodes`
- `net\mqtt\MQTT_GetUnsubAckStatusCodes`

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

- `net\mqtt\MQTTPropertyBuilder_Init`
- `net\mqtt\MQTT_Init`
- `net\mqtt\MQTT_InitRetransmits`
- `net\mqtt\MQTT_InitStatefulQoS`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\mqtt\MQTT_CancelCallback`

[Все группы операторов](../operators.ru.md)
