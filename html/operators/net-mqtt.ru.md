# Сообщения MQTT

Сообщения MQTT — библиотека coreMQTT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\mqtt`.

MQTT передаёт сообщения через broker по именованным темам. Подключитесь, оформите подписки, публикуйте сообщения и обслуживайте сетевой цикл. QoS и идентификаторы пакетов определяют подтверждения доставки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| coreMQTT | [Справка](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L27409) | Клиентское состояние MQTT с функциями транспорта, часов и обработки событий, предоставленными приложением. |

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

- [`net\mqtt\MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28290)

  @[declare_mqttpropadd_sessionexpiry]

  **Форма вызова [`MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28290):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_SessionExpiry(input_pPropertyBuilder input_sessionExpiry input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-805)

  Источник: [core_mqtt_serializer.h:2116](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2116) · [core_mqtt_serializer.h:2117](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2117)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_020adaadf5d8cbec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_SessionExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2117)

- [`net\mqtt\MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L28321)

  @[declare_mqttpropadd_willdelayinterval]

  **Форма вызова [`MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L28321):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_WillDelayInterval(input_pPropertyBuilder input_willDelayInterval input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1017)

  Источник: [core_mqtt_serializer.h:2341](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2341) · [core_mqtt_serializer.h:2342](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2342)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_5d34096de6257af0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_WillDelayInterval](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2342)

- [`net\mqtt\MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L29420)

  @[declare_mqtt_checkconnectstatus]

  **Форма вызова [`MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L29420):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CheckConnectStatus(input_pContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4385)

  Источник: [core_mqtt.h:735](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L735) · [core_mqtt.h:736](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L736)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_df2fdfdc9ff9f04e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_CheckConnectStatus](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L736)

- [`net\mqtt\MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L27929)

  @[declare_mqtt_connect]

  **Форма вызова [`MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L27929):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Connect(input_pContext input_pConnectInfo input_pWillInfo input_timeoutMs input_pSessionPresent input_pPropertyBuilder input_pWillPropertyBuilder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4426)

  Источник: [core_mqtt.h:897](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L897) · [core_mqtt.h:898](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L898)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9c0abddd63d2f0e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Connect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L898)

- [`net\mqtt\MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L28600)

  @[declare_mqtt_deserializedisconnect]

  **Форма вызова [`MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L28600):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeDisconnect(input_pPacket input_maxPacketSize input_pDisconnectInfo input_pPropBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5952)

  Источник: [core_mqtt_serializer.h:3208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3208) · [core_mqtt_serializer.h:3209](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3209)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_bd30f87c1b39ba8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_DeserializeDisconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3209)

- [`net\mqtt\MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L27945)

  @[declare_mqtt_disconnect]

  **Форма вызова [`MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L27945):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Disconnect(input_pContext input_pPropertyBuilder input_pReasonCode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5060)

  Источник: [core_mqtt.h:1222](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1222) · [core_mqtt.h:1223](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1223)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_8afa7f80f26697ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Disconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1223)

- [`net\mqtt\MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L29393)

  @[declare_mqtt_processloop]

  **Форма вызова [`MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L29393):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ProcessLoop(input_pContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5140)

  Источник: [core_mqtt.h:1293](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1293) · [core_mqtt.h:1294](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1294)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1a5922107cc84476).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ProcessLoop](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1294)

- [`net\mqtt\MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L29399)

  @[declare_mqtt_receiveloop]

  **Форма вызова [`MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L29399):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ReceiveLoop(input_pContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5167)

  Источник: [core_mqtt.h:1368](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1368) · [core_mqtt.h:1369](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1369)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_0d2932f6e9ac996c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ReceiveLoop](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1369)

- [`net\mqtt\MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L28363)

  @[declare_mqtt_serializeconnect]

  **Форма вызова [`MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L28363):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeConnect(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_remainingLength input_pFixedBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3455)

  Источник: [core_mqtt_serializer.h:931](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L931) · [core_mqtt_serializer.h:932](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L932)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a2636d6222da806e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeConnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L932)

- [`net\mqtt\MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L28654)

  @[declare_mqtt_serializedisconnect]

  **Форма вызова [`MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L28654):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeDisconnect(input_pDisconnectProperties input_pReasonCode input_remainingLength input_pFixedBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4476)

  Источник: [core_mqtt_serializer.h:1641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1641) · [core_mqtt_serializer.h:1642](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1642)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9ee650ab19994f55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeDisconnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1642)

- [`net\mqtt\MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L28671)

  @[declare_mqtt_validateconnectproperties]

  **Форма вызова [`MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L28671):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateConnectProperties(input_pPropertyBuilder input_isRequestProblemInfoSet input_pPacketMaxSizeValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5434)

  Источник: [core_mqtt_serializer.h:2027](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2027) · [core_mqtt_serializer.h:2028](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2028)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_538191ebd0e4a50f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateConnectProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2028)

- [`net\mqtt\MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29365)

  @[declare_mqtt_validatedisconnectproperties]

  **Форма вызова [`MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29365):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateDisconnectProperties(input_connectSessionExpiry input_pPropertyBuilder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5877)

  Источник: [core_mqtt_serializer.h:3166](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3166) · [core_mqtt_serializer.h:3167](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3167)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9c32cba12688eeba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateDisconnectProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3167)

- [`net\mqtt\MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L29457)

  @[declare_mqtt_validatewillproperties]

  **Форма вызова [`MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L29457):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateWillProperties(input_pPropertyBuilder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5081)

  Источник: [core_mqtt_serializer.h:2010](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2010) · [core_mqtt_serializer.h:2011](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2011)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_de7bafee284594c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateWillProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2011)

- [`net\mqtt\updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L28634)

  Обновляет context MQTT свойствами подключения из конструктора свойств.

  **Результат:** Возвращает одно из следующих значений:
  - #MQTTSuccess, если свойства были успешно обновлены
  - #MQTTBadParameter, MQTTBadResponse, если переданы недопустимые parameter.

  Пример

  **Пример из документации:**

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

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L28634):**

  ```lm2
  net\mqtt\coremqtt\updateContextWithConnectProps(input_pPropBuilder input_pConnectProperties)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3012)

  Источник: [core_mqtt_serializer.h:2481](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2481) · [core_mqtt_serializer.h:2517](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2517)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_67837a5665a0b094).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: updateContextWithConnectProps](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2517)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `pSessionExpiry` | Get читает свойство из конструктора по currentIndex, продвигает индекс после успеха и возвращает срок сеанса в секундах через pSessionExpiry. |
| `pConnectInfo`, `pWillInfo`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pReasonCode` | Входные параметры подключения, завещания или отключения и их свойства определяют размер соответствующего пакета. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Выходы получают поле Remaining Length и полный размер пакета; maxPacketSize задаёт допустимый максимум. Все размеры — байты. |

- [`net\mqtt\MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28965)

  @[declare_mqttpropget_sessionexpiry]

  **Форма вызова [`MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28965):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SessionExpiry(input_pPropertyBuilder input_currentIndex input_pSessionExpiry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-623)

  Источник: [core_mqtt_serializer.h:2640](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2640) · [core_mqtt_serializer.h:2641](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2641)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_37af41d7ad40d16b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_SessionExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2641)

- [`net\mqtt\MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28342)

  @[declare_mqtt_getconnectpacketsize]

  **Форма вызова [`MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28342):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetConnectPacketSize(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_pRemainingLength input_pPacketSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3124)

  Источник: [core_mqtt_serializer.h:860](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L860) · [core_mqtt_serializer.h:861](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L861)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1c723857b704eeea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetConnectPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L861)

- [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29092)

  @[declare_mqtt_getdisconnectpacketsize]

  **Форма вызова [`MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29092):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(input_pDisconnectProperties input_pRemainingLength input_pPacketSize input_maxPacketSize input_pReasonCode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4365)

  Источник: [core_mqtt_serializer.h:1579](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1579) · [core_mqtt_serializer.h:1580](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1580)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1c3e6a9551739f29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetDisconnectPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1580)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`pConnectProperties` — изменяемая структура MQTTConnectionProperties_t; MQTT_InitConnect задаёт её начальные значения.

- [`net\mqtt\MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L29376)

  @[declare_mqtt_initconnect]

  **Форма вызова [`MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L29376):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitConnect(input_pConnectProperties)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5011)

  Источник: [core_mqtt_serializer.h:1981](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1981) · [core_mqtt_serializer.h:1982](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1982)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_113d7732d9142bd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_InitConnect](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1982)

<a id="purpose-security"></a>
## Идентификация и защищённый канал

Идентификатор клиента, учётные данные и TLS-настройки задаются до подключения.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `pOptionalMqttPacketType`, `currentIndex` | Конструктор хранит свойства аутентификации. Add может проверять их допустимость для pOptionalMqttPacketType; Get читает по currentIndex и продвигает его после успеха. |
| `authData`, `authDataLength`, `authMethod`, `authMethodLength` | Входные данные и имя метода аутентификации передаются с отдельными длинами в байтах. |
| `pAuthData`, `pAuthDataLen`, `pAuthMethod`, `pAuthMethodLen` | Выходные указатели и длины получают данные и имя метода из свойства; строки передаются вместе с длиной. |

- [`net\mqtt\MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28033)

  @[declare_mqttpropadd_authdata]

  **Форма вызова [`MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28033):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_AuthData(input_pPropertyBuilder input_authData input_authDataLength input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-941)

  Источник: [core_mqtt_serializer.h:2274](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2274) · [core_mqtt_serializer.h:2275](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2275)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9590823e0c0b715a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_AuthData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2275)

- [`net\mqtt\MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28050)

  @[declare_mqttpropadd_authmethod]

  **Форма вызова [`MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28050):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_AuthMethod(input_pPropertyBuilder input_authMethod input_authMethodLength input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-913)

  Источник: [core_mqtt_serializer.h:2250](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2250) · [core_mqtt_serializer.h:2251](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2251)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_d36690a449e2d66d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_AuthMethod](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2251)

- [`net\mqtt\MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28706)

  @[declare_mqttpropget_authdata]

  **Форма вызова [`MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28706):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AuthData(input_pPropertyBuilder input_currentIndex input_pAuthData input_pAuthDataLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-763)

  Источник: [core_mqtt_serializer.h:2891](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2891) · [core_mqtt_serializer.h:2892](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2892)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_f5d4a3ead5ec06ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_AuthData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2892)

- [`net\mqtt\MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28723)

  @[declare_mqttpropget_authmethod]

  **Форма вызова [`MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28723):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AuthMethod(input_pPropertyBuilder input_currentIndex input_pAuthMethod input_pAuthMethodLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-753)

  Источник: [core_mqtt_serializer.h:2873](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2873) · [core_mqtt_serializer.h:2874](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2874)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_66dfc5b4549f9771).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_AuthMethod](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2874)

<a id="purpose-subscription"></a>
## Подписки

Подписка связывает фильтр тем с доставкой входящих сообщений; unsubscribe снимает эту связь.

| Аргументы | Назначение и применение |
| --- | --- |
| `pContext`, `pSubscriptionList`, `subscriptionCount`, `packetId` | Контекст отправляет subscriptionCount записей подписки или отписки из pSubscriptionList. packetId связывает запрос с SUBACK/UNSUBACK. |
| `pPropertyBuilder`, `pSubscribeProperties`, `pUnsubscribeProperties`, `propBuilder`, `pOptionalMqttPacketType` | Конструкторы задают свойства пакета. Необязательный тип позволяет Add проверить допустимость свойства; Validate проверяет набор перед отправкой. |
| `subscriptionId`, `pSubscriptionId`, `currentIndex`, `isSubscriptionIdAvailable` | subscriptionId добавляется в свойства; Get возвращает его через pSubscriptionId и продвигает currentIndex. isSubscriptionIdAvailable сообщает, разрешает ли сервер такие идентификаторы. |
| `pRemainingLength`, `pPacketSize`, `remainingLength`, `maxPacketSize`, `pFixedBuffer` | Get вычисляет Remaining Length и полный размер в байтах с учётом maxPacketSize; Serialize получает рассчитанный remainingLength и записывает пакет в pFixedBuffer. |

- [`net\mqtt\MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28306)

  @[declare_mqttpropadd_subscriptionid]

  **Форма вызова [`MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28306):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_SubscriptionId(input_pPropertyBuilder input_subscriptionId input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-615)

  Источник: [core_mqtt_serializer.h:2073](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2073) · [core_mqtt_serializer.h:2074](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2074)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_f2eeb239943134d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_SubscriptionId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2074)

- [`net\mqtt\MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28980)

  @[declare_mqttpropget_subscriptionid]

  **Форма вызова [`MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28980):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SubscriptionId(input_pPropertyBuilder input_currentIndex input_pSubscriptionId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-820)

  Источник: [core_mqtt_serializer.h:2992](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2992) · [core_mqtt_serializer.h:2993](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2993)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c647db9401085c99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_SubscriptionId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2993)

- [`net\mqtt\MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29255)

  @[declare_mqtt_getsubscribepacketsize]

  **Форма вызова [`MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29255):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetSubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3537)

  Источник: [core_mqtt_serializer.h:1006](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1006) · [core_mqtt_serializer.h:1007](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1007)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9a79bd3e8d2cd692).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetSubscribePacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1007)

- [`net\mqtt\MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29276)

  @[declare_mqtt_getunsubscribepacketsize]

  **Форма вызова [`MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29276):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetUnsubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3728)

  Источник: [core_mqtt_serializer.h:1146](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1146) · [core_mqtt_serializer.h:1147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1147)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a7215df37926e9d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetUnsubscribePacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1147)

- [`net\mqtt\MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L29211)

  @[declare_mqtt_serializesubscribe]

  **Форма вызова [`MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L29211):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeSubscribe(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3604)

  Источник: [core_mqtt_serializer.h:1081](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1081) · [core_mqtt_serializer.h:1082](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1082)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_265485ba9a9cc30f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeSubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1082)

- [`net\mqtt\MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L29233)

  @[declare_mqtt_serializeunsubscribe]

  **Форма вызова [`MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L29233):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeUnsubscribe(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3852)

  Источник: [core_mqtt_serializer.h:1231](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1231) · [core_mqtt_serializer.h:1232](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1232)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c4646e035c9f179a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeUnsubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1232)

- [`net\mqtt\MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L27981)

  @[declare_mqtt_subscribe]

  **Форма вызова [`MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L27981):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Subscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4659)

  Источник: [core_mqtt.h:972](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L972) · [core_mqtt.h:974](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_03699fb2de384032).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Subscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L974)

- [`net\mqtt\MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L27991)

  @[declare_mqtt_unsubscribe]

  **Форма вызова [`MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L27991):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Unsubscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4993)

  Источник: [core_mqtt.h:1168](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1168) · [core_mqtt.h:1169](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1169)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_24bb9501aa341744).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Unsubscribe](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1169)

- [`net\mqtt\MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L27856)

  @[declare_mqtt_validatesubscribeproperties]

  **Форма вызова [`MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L27856):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateSubscribeProperties(input_isSubscriptionIdAvailable input_propBuilder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5489)

  Источник: [core_mqtt_serializer.h:2476](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2476) · [core_mqtt_serializer.h:2477](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2477)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b0dfb4fc79c2b83c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateSubscribeProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2477)

- [`net\mqtt\MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L29450)

  @[declare_mqtt_validateunsubscribeproperties]

  **Форма вызова [`MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L29450):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(input_pPropertyBuilder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3796)

  Источник: [core_mqtt_serializer.h:3106](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3106) · [core_mqtt_serializer.h:3107](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3107)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_3e23495357a397c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidateUnsubscribeProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3107)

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

- [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L28275)

  @[declare_mqttpropadd_messageexpiry]

  **Форма вызова [`MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L28275):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_MessageExpiry(input_pPropertyBuilder input_messageExpiry input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1004)

  Источник: [core_mqtt_serializer.h:2319](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2319) · [core_mqtt_serializer.h:2320](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2320)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_2c930bdfdfc96837).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_MessageExpiry](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2320)

- [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L28136)

  @[declare_mqttpropadd_payloadformat]

  **Форма вызова [`MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L28136):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_PayloadFormat(input_pPropertyBuilder input_payloadFormat input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-989)

  Источник: [core_mqtt_serializer.h:2297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2297) · [core_mqtt_serializer.h:2298](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2298)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b7dfa846bf6e3535).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_PayloadFormat](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2298)

- [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28101)

  @[declare_mqttpropadd_responsetopic]

  **Форма вызова [`MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28101):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ResponseTopic(input_pPropertyBuilder input_responseTopic input_responseTopicLength input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1055)

  Источник: [core_mqtt_serializer.h:2386](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2386) · [core_mqtt_serializer.h:2387](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2387)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_62aad1d266c3c4bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_ResponseTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2387)

- [`net\mqtt\MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28244)

  @[declare_mqttpropadd_topicalias]

  **Форма вызова [`MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28244):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_TopicAlias(input_pPropertyBuilder input_topicAlias input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1030)

  Источник: [core_mqtt_serializer.h:2363](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2363) · [core_mqtt_serializer.h:2364](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2364)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_ad3351b550a5c591).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_TopicAlias](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2364)

- [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28229)

  @[declare_mqttpropadd_topicaliasmax]

  **Форма вызова [`MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28229):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_TopicAliasMax(input_pPropertyBuilder input_topicAliasMax input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-869)

  Источник: [core_mqtt_serializer.h:2183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2183) · [core_mqtt_serializer.h:2184](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2184)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c776ab01a844035e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_TopicAliasMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2184)

- [`net\mqtt\MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L27787)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L27787):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CalculateStatePublish(input_opType input_qos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_state.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-851)

  Источник: [core_mqtt_state.h:96](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L96) · [core_mqtt_state.h:100](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a4fb5bb74c01c85d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_CalculateStatePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L100)

- [`net\mqtt\MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L28561)

  @[declare_mqtt_deserializepublish]

  **Форма вызова [`MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L28561):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializePublish(input_pIncomingPacket input_pPacketId input_pPublishInfo input_propBuffer input_maxPacketSize input_topicAliasMax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4625)

  Источник: [core_mqtt_serializer.h:1785](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1785) · [core_mqtt_serializer.h:1786](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1786)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_69ffa011f7f90bc5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_DeserializePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1786)

- [`net\mqtt\MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L27828)

  Вспомогательная function, определяющая соответствие переданного фильтра темы и имени темы спецификации протокола MQTT 5.0 .

  **Результат:** Возвращает одно из следующих значений:
  - #MQTTBadParameter, если какой-либо из входных parameter недействителен.
  - #MQTTSuccess, если операция сопоставления была выполнена.

  Пример

  **Пример из документации:**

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

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L27828):**

  ```lm2
  net\mqtt\coremqtt\MQTT_MatchTopic(input_pTopicName input_topicNameLength input_pTopicFilter input_topicFilterLength input_pIsMatch)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5222)

  Источник: [core_mqtt.h:1383](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1383) · [core_mqtt.h:1431](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1431)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_629031c47f1f59fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_MatchTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1431)

- [`net\mqtt\MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L27962)

  @[declare_mqtt_publish]

  **Форма вызова [`MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L27962):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Publish(input_pContext input_pPublishInfo input_packetId input_pPropertyBuilder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4731)

  Источник: [core_mqtt.h:1052](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1052) · [core_mqtt.h:1053](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1053)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_e77f66c41ce981fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Publish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1053)

- [`net\mqtt\MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L28376)

  @[declare_mqtt_publishtoresend]

  **Форма вызова [`MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L28376):**

  ```lm2
  net\mqtt\coremqtt\MQTT_PublishToResend(input_pMqttContext input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_state.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1120)

  Источник: [core_mqtt_state.h:283](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L283) · [core_mqtt_state.h:284](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c7ab69fbaf6e928b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_PublishToResend](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L284)

- [`net\mqtt\MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L29153)

  @[declare_mqtt_serializepublish]

  **Форма вызова [`MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L29153):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublish(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3981)

  Источник: [core_mqtt_serializer.h:1374](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1374) · [core_mqtt_serializer.h:1375](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1375)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_6aa76bec08a441b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1375)

- [`net\mqtt\MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L29133)

  @[declare_mqtt_serializepublishheader]

  **Форма вызова [`MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L29133):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublishHeader(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer input_pHeaderSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4086)

  Источник: [core_mqtt_serializer.h:1479](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1479) · [core_mqtt_serializer.h:1480](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1480)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_ea8ea10bc5c8b4b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializePublishHeader](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1480)

- [`net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L29170)

  @[declare_mqtt_serializepublishheaderwithouttopic]

  **Форма вызова [`MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L29170):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublishHeaderWithoutTopic(input_pPublishInfo input_remainingLength input_pBuffer input_headerSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-916)

  Источник: [core_mqtt_serializer.h:1395](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1395) · [core_mqtt_serializer.h:1396](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1396)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_938530d19bceb4f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializePublishHeaderWithoutTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1396)

- [`net\mqtt\MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L29321)

  @[declare_mqtt_updateduplicatepublishflag]

  **Форма вызова [`MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L29321):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateDuplicatePublishFlag(input_pHeader input_set)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4924)

  Источник: [core_mqtt_serializer.h:1963](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1963) · [core_mqtt_serializer.h:1964](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1964)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_bcd4ef9be2a65be0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_UpdateDuplicatePublishFlag](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1964)

- [`net\mqtt\MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L28469)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L28469):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateStatePublish(input_pMqttContext input_packetId input_opType input_qos input_pNewState)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_state.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-880)

  Источник: [core_mqtt_state.h:118](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L118) · [core_mqtt_state.h:122](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1e182755fee5f5cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_UpdateStatePublish](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L122)

- [`net\mqtt\MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L29443)

  @[declare_mqtt_validatepublishackproperties]

  **Форма вызова [`MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L29443):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(input_pPropertyBuilder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5747)

  Источник: [core_mqtt_serializer.h:3094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3094) · [core_mqtt_serializer.h:3095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3095)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_d0381a9f9e922e05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidatePublishAckProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3095)

- [`net\mqtt\MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L29189)

  @[declare_mqtt_validatepublishparams]

  **Форма вызова [`MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L29189):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishParams(input_pPublishInfo input_retainAvailable input_maxQos input_topicAlias input_maxPacketSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5687)

  Источник: [core_mqtt_serializer.h:3078](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3078) · [core_mqtt_serializer.h:3079](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3079)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b41a2e035354b90f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidatePublishParams](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3079)

- [`net\mqtt\MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L29350)

  @[declare_mqtt_validatepublishproperties]

  **Форма вызова [`MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L29350):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishProperties(input_serverTopicAliasMax input_propBuilder input_topicAlias)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5586)

  Источник: [core_mqtt_serializer.h:3035](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3035) · [core_mqtt_serializer.h:3036](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3036)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_3be22df7f6a27719).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ValidatePublishProperties](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3036)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex` | Источник свойств и индекс чтения; Get продвигает индекс после успешного извлечения. |
| `pMessageExpiry`, `pPayloadFormat`, `pResponseTopic`, `pResponseTopicLength`, `pTopicAlias`, `pTopicAliasMax` | Выходы получают срок сообщения в секундах, признак формата, тему ответа с байтовой длиной, псевдоним темы или его максимальное значение. |
| `pPublishInfo`, `pPublishProperties`, `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Сведения о публикации и свойства — вход расчёта; Remaining Length и полный размер возвращаются через указатели. maxPacketSize — предел в байтах. |

- [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L28950)

  @[declare_mqttpropget_messageexpiryinterval]

  **Форма вызова [`MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L28950):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MessageExpiryInterval(input_pPropertyBuilder input_currentIndex input_pMessageExpiry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-782)

  Источник: [core_mqtt_serializer.h:2924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2924) · [core_mqtt_serializer.h:2925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2925)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_6c4768da95a75b52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_MessageExpiryInterval](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2925)

- [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L29011)

  @[declare_mqttpropget_payloadformatindicator]

  **Форма вызова [`MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L29011):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_PayloadFormatIndicator(input_pPropertyBuilder input_currentIndex input_pPayloadFormat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-773)

  Источник: [core_mqtt_serializer.h:2908](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2908) · [core_mqtt_serializer.h:2909](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2909)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_8b36683648f32e7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_PayloadFormatIndicator](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2909)

- [`net\mqtt\MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28825)

  @[declare_mqttpropget_responsetopic]

  **Форма вызова [`MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28825):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ResponseTopic(input_pPropertyBuilder input_currentIndex input_pResponseTopic input_pResponseTopicLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-800)

  Источник: [core_mqtt_serializer.h:2957](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2957) · [core_mqtt_serializer.h:2958](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2958)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_718501402e74148a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ResponseTopic](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2958)

- [`net\mqtt\MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28919)

  @[declare_mqttpropget_topicalias]

  **Форма вызова [`MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28919):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_TopicAlias(input_pPropertyBuilder input_currentIndex input_pTopicAlias)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-791)

  Источник: [core_mqtt_serializer.h:2940](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2940) · [core_mqtt_serializer.h:2941](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2941)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_51b14ea12f0a4d41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_TopicAlias](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2941)

- [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28904)

  @[declare_mqttpropget_topicaliasmax]

  **Форма вызова [`MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28904):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_TopicAliasMax(input_pPropertyBuilder input_currentIndex input_pTopicAliasMax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-678)

  Источник: [core_mqtt_serializer.h:2738](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2738) · [core_mqtt_serializer.h:2739](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2739)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_50ab2678c1a342fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_TopicAliasMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2739)

- [`net\mqtt\MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29111)

  @[declare_mqtt_getpublishpacketsize]

  **Форма вызова [`MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29111):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPublishPacketSize(input_pPublishInfo input_pPublishProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:3921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3921)

  Источник: [core_mqtt_serializer.h:1299](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1299) · [core_mqtt_serializer.h:1300](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1300)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_61316868c9086e7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetPublishPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1300)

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

- [`net\mqtt\MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28067)

  @[declare_mqttpropadd_contenttype]

  **Форма вызова [`MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28067):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ContentType(input_pPropertyBuilder input_contentType input_contentTypeLength input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1126)

  Источник: [core_mqtt_serializer.h:2433](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2433) · [core_mqtt_serializer.h:2434](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2434)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_2a3ca48202837f0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_ContentType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2434)

- [`net\mqtt\MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28119)

  @[declare_mqttpropadd_correlationdata]

  **Форма вызова [`MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28119):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_CorrelationData(input_pPropertyBuilder input_pCorrelationData input_correlationLength input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1098)

  Источник: [core_mqtt_serializer.h:2409](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2409) · [core_mqtt_serializer.h:2410](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2410)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_d743d891e5e74115).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_CorrelationData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2410)

- [`net\mqtt\MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28260)

  @[declare_mqttpropadd_maxpacketsize]

  **Форма вызова [`MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28260):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(input_pPropertyBuilder input_maxPacketSize input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-844)

  Источник: [core_mqtt_serializer.h:2161](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2161) · [core_mqtt_serializer.h:2162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2162)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_8ff26d4df14604b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_MaxPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2162)

- [`net\mqtt\MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28084)

  @[declare_mqttpropadd_reasonstring]

  **Форма вызова [`MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28084):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ReasonString(input_pPropertyBuilder input_pReasonString input_reasonStringLength input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1154)

  Источник: [core_mqtt_serializer.h:2457](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2457) · [core_mqtt_serializer.h:2458](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2458)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a6358408d2ebaee5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_ReasonString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2458)

- [`net\mqtt\MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28214)

  @[declare_mqttpropadd_receivemax]

  **Форма вызова [`MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28214):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ReceiveMax(input_pPropertyBuilder input_receiveMax input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-819)

  Источник: [core_mqtt_serializer.h:2139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2139) · [core_mqtt_serializer.h:2140](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2140)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_2f2fc5cf39ceddfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_ReceiveMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2140)

- [`net\mqtt\MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L28151)

  @[declare_mqttpropadd_requestprobinfo]

  **Форма вызова [`MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L28151):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_RequestProbInfo(input_pPropertyBuilder input_requestProblemInfo input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-898)

  Источник: [core_mqtt_serializer.h:2227](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2227) · [core_mqtt_serializer.h:2228](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2228)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b537bf9daa59358a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_RequestProbInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2228)

- [`net\mqtt\MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L28166)

  @[declare_mqttpropadd_requestrespinfo]

  **Форма вызова [`MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L28166):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_RequestRespInfo(input_pPropertyBuilder input_requestResponseInfo input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-883)

  Источник: [core_mqtt_serializer.h:2205](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2205) · [core_mqtt_serializer.h:2206](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2206)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_0e6d8357c5b44597).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_RequestRespInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2206)

- [`net\mqtt\MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28182)

  @[declare_mqttpropadd_userprop]

  **Форма вызова [`MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28182):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_UserProp(input_pPropertyBuilder input_userProperty input_pOptionalMqttPacketType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_serializer.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-694)

  Источник: [core_mqtt_serializer.h:2095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2095) · [core_mqtt_serializer.h:2096](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2096)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_30ec8b5e42c644d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropAdd_UserProp](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2096)

- [`net\mqtt\MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L27774)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L27774):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CalculateStateAck(input_packetType input_opType input_qos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_state.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-654)

  Источник: [core_mqtt_state.h:158](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L158) · [core_mqtt_state.h:162](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_7c8d14d19559ee84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_CalculateStateAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L162)

- [`net\mqtt\MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L28583)

  @[declare_mqtt_deserializeack]

  **Форма вызова [`MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L28583):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeAck(input_pIncomingPacket input_pPacketId input_pReasonCode input_pPropBuffer input_pConnectProperties)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4747)

  Источник: [core_mqtt_serializer.h:1837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1837) · [core_mqtt_serializer.h:1838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1838)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9364256606c4f124).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_DeserializeAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1838)

- [`net\mqtt\MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L28507)

  @[declare_mqtt_deserializeconnack]

  **Форма вызова [`MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L28507):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeConnAck(input_pIncomingPacket input_pSessionPresent input_pPropBuffer input_pConnectProperties)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4677)

  Источник: [core_mqtt_serializer.h:1857](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1857) · [core_mqtt_serializer.h:1858](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1858)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c2e44f110d6ae810).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_DeserializeConnAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1858)

- [`net\mqtt\MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L29387)

  @[declare_mqtt_ping]

  **Форма вызова [`MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L29387):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Ping(input_pContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4904)

  Источник: [core_mqtt.h:1094](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1094) · [core_mqtt.h:1095](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1095)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a331a14a130a92ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Ping](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1095)

- [`net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L27843)

  @[declare_mqtt_processincomingpackettypeandlength]

  **Форма вызова [`MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L27843):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ProcessIncomingPacketTypeAndLength(input_pBuffer input_pIndex input_pIncomingPacket)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4953)

  Источник: [core_mqtt_serializer.h:1948](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1948) · [core_mqtt_serializer.h:1949](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1949)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c7d4d4533a225913).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ProcessIncomingPacketTypeAndLength](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1949)

- [`net\mqtt\MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L28391)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L28391):**

  ```lm2
  net\mqtt\coremqtt\MQTT_PubrelToResend(input_pMqttContext input_pCursor input_pState)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_state.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1084)

  Источник: [core_mqtt_state.h:208](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L208) · [core_mqtt_state.h:212](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_33f9218425ddcd0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_PubrelToResend](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L212)

- [`net\mqtt\MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L28416)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L28416):**

  ```lm2
  net\mqtt\coremqtt\MQTT_RemoveStateRecord(input_pMqttContext input_packetId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_state.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-954)

  Источник: [core_mqtt_state.h:139](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L139) · [core_mqtt_state.h:143](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_e79566c946346920).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_RemoveStateRecord](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L143)

- [`net\mqtt\MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L28450)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L28450):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ReserveState(input_pMqttContext input_packetId input_qos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_state.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-822)

  Источник: [core_mqtt_state.h:77](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L77) · [core_mqtt_state.h:81](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_25cd881128422a01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_ReserveState](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L81)

- [`net\mqtt\MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L28488)

  @[declare_mqtt_serializeack]

  **Форма вызова [`MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L28488):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeAck(input_pFixedBuffer input_packetType input_packetId input_pAckProperties input_pReasonCode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4295)

  Источник: [core_mqtt_serializer.h:1534](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1534) · [core_mqtt_serializer.h:1535](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1535)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_444d9d9c84ecc699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1535)

- [`net\mqtt\MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29335)

  @[declare_mqtt_serializemqttvec]

  **Форма вызова [`MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29335):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeMQTTVec(input_pAllocatedMem input_pVec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5587)

  Источник: [core_mqtt.h:1664](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1664) · [core_mqtt.h:1665](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1665)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_27b90dde8054491a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializeMQTTVec](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1665)

- [`net\mqtt\MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L29431)

  @[declare_mqtt_serializepingreq]

  **Форма вызова [`MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L29431):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePingreq(input_pFixedBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4582)

  Источник: [core_mqtt_serializer.h:1714](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1714) · [core_mqtt_serializer.h:1715](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1715)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_0689370d10704bef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SerializePingreq](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1715)

- [`net\mqtt\MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L28688)

  Пропустите следующее свойство в конструкторе свойств, не извлекая его значение.

  **Результат:** #MQTTSuccess, если свойство успешно пропущено;
  #MQTTBadParameter, если parameter недопустимы, свойство ID неизвестно или данные свойства выходят за пределы buffer;
  #MQTTEndOfProperties, если currentIndex уже находится в конце свойств или за ним.

  Пример

  **Пример из документации:**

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

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L28688):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SkipNextProperty(input_pPropertyBuilder input_currentIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-448)

  Источник: [core_mqtt_serializer.h:2545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2545) · [core_mqtt_serializer.h:2611](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2611)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_4d65f54fae9159ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_SkipNextProperty](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2611)

- [`net\mqtt\MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L27528)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L27528):**

  ```lm2
  net\mqtt\coremqtt\MQTT_State_strerror(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_state.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1150)

  Источник: [core_mqtt_state.h:297](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L297) · [core_mqtt_state.h:301](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_bda955c889a987e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_State_strerror](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L301)

- [`net\mqtt\MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L27599)

  @[declare_mqtt_status_strerror]

  **Форма вызова [`MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L27599):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Status_strerror(input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5467)

  Источник: [core_mqtt.h:1633](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1633) · [core_mqtt.h:1634](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1634)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_e18f22aa6bc5b44f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Status_strerror](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1634)

- [`net\mqtt\MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28435)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28435):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateStateAck(input_pMqttContext input_packetId input_packetType input_opType input_pNewState)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_state.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1002)

  Источник: [core_mqtt_state.h:183](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L183) · [core_mqtt_state.h:187](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_636a1cb2ae4111e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_UpdateStateAck](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_state.h#L187)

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

- [`net\mqtt\MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L28740)

  @[declare_mqttpropget_assignedclientid]

  **Форма вызова [`MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L28740):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AssignedClientId(input_pPropertyBuilder input_currentIndex input_pClientId input_pClientIdLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-668)

  Источник: [core_mqtt_serializer.h:2721](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2721) · [core_mqtt_serializer.h:2722](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2722)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_4df13b8cc858d3dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_AssignedClientId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2722)

- [`net\mqtt\MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28757)

  @[declare_mqttpropget_contenttype]

  **Форма вызова [`MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28757):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ContentType(input_pPropertyBuilder input_currentIndex input_pContentType input_pContentTypeLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-872)

  Источник: [core_mqtt_serializer.h:3014](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3014) · [core_mqtt_serializer.h:3015](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3015)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1bce9e276fbf2c61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ContentType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3015)

- [`net\mqtt\MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28774)

  @[declare_mqttpropget_correlationdata]

  **Форма вызова [`MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28774):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_CorrelationData(input_pPropertyBuilder input_currentIndex input_pCorrelationData input_pCorrelationDataLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-810)

  Источник: [core_mqtt_serializer.h:2975](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2975) · [core_mqtt_serializer.h:2976](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2976)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_994fcabe5bca3fc0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_CorrelationData](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2976)

- [`net\mqtt\MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28935)

  @[declare_mqttpropget_maxpacketsize]

  **Форма вызова [`MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28935):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MaxPacketSize(input_pPropertyBuilder input_currentIndex input_pMaxPacketSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-659)

  Источник: [core_mqtt_serializer.h:2704](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2704) · [core_mqtt_serializer.h:2705](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2705)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_313dd111494ea9cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_MaxPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2705)

- [`net\mqtt\MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L28996)

  @[declare_mqttpropget_maxqos]

  **Форма вызова [`MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L28996):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MaxQos(input_pPropertyBuilder input_currentIndex input_pMaxQos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-641)

  Источник: [core_mqtt_serializer.h:2672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2672) · [core_mqtt_serializer.h:2673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2673)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_afeb82016f0cac8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_MaxQos](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2673)

- [`net\mqtt\MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28791)

  @[declare_mqttpropget_reasonstring]

  **Форма вызова [`MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28791):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ReasonString(input_pPropertyBuilder input_currentIndex input_pReasonString input_pReasonStringLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-687)

  Источник: [core_mqtt_serializer.h:2755](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2755) · [core_mqtt_serializer.h:2756](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2756)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_af2ceab6c9c14cd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ReasonString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2756)

- [`net\mqtt\MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28874)

  @[declare_mqttpropget_receivemax]

  **Форма вызова [`MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28874):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ReceiveMax(input_pPropertyBuilder input_currentIndex input_pReceiveMax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-632)

  Источник: [core_mqtt_serializer.h:2656](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2656) · [core_mqtt_serializer.h:2657](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2657)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_ceb36551d122890d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ReceiveMax](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2657)

- [`net\mqtt\MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L28808)

  @[declare_mqttpropget_responseinfo]

  **Форма вызова [`MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L28808):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ResponseInfo(input_pPropertyBuilder input_currentIndex input_pResponseInfo input_pResponseInfoLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-733)

  Источник: [core_mqtt_serializer.h:2837](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2837) · [core_mqtt_serializer.h:2838](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2838)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_7085adc8c382cab7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ResponseInfo](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2838)

- [`net\mqtt\MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L29026)

  @[declare_mqttpropget_retainavailable]

  **Форма вызова [`MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L29026):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_RetainAvailable(input_pPropertyBuilder input_currentIndex input_pRetainAvailable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-650)

  Источник: [core_mqtt_serializer.h:2688](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2688) · [core_mqtt_serializer.h:2689](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2689)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_4df11d3c4cb3970e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_RetainAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2689)

- [`net\mqtt\MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L28889)

  @[declare_mqttpropget_serverkeepalive]

  **Форма вызова [`MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L28889):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ServerKeepAlive(input_pPropertyBuilder input_currentIndex input_pServerKeepAlive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-724)

  Источник: [core_mqtt_serializer.h:2820](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2820) · [core_mqtt_serializer.h:2821](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2821)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_de796e6810948947).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ServerKeepAlive](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2821)

- [`net\mqtt\MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L28842)

  @[declare_mqttpropget_serverref]

  **Форма вызова [`MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L28842):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ServerRef(input_pPropertyBuilder input_currentIndex input_pServerRef input_pServerRefLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-743)

  Источник: [core_mqtt_serializer.h:2855](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2855) · [core_mqtt_serializer.h:2856](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2856)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_fa824fe3a138a975).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_ServerRef](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2856)

- [`net\mqtt\MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L29041)

  @[declare_mqttpropget_sharedsubavailable]

  **Форма вызова [`MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L29041):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SharedSubAvailable(input_pPropertyBuilder input_currentIndex input_pSharedSubAvailable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-715)

  Источник: [core_mqtt_serializer.h:2804](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2804) · [core_mqtt_serializer.h:2805](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2805)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_223da0a4e30d4087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_SharedSubAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2805)

- [`net\mqtt\MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L29056)

  @[declare_mqttpropget_subsidavailable]

  **Форма вызова [`MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L29056):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SubsIdAvailable(input_pPropertyBuilder input_currentIndex input_pSubsIdAvailable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-706)

  Источник: [core_mqtt_serializer.h:2788](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2788) · [core_mqtt_serializer.h:2789](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2789)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_aa57318c129bd9f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_SubsIdAvailable](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2789)

- [`net\mqtt\MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28858)

  @[declare_mqttpropget_userprop]

  **Форма вызова [`MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28858):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_UserProp(input_pPropertyBuilder input_currentIndex input_pUserProperty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-566)

  Источник: [core_mqtt_serializer.h:2624](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2624) · [core_mqtt_serializer.h:2625](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2625)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_49382cee898c331d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_UserProp](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2625)

- [`net\mqtt\MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L29071)

  @[declare_mqttpropget_wildcardid]

  **Форма вызова [`MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L29071):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_WildcardId(input_pPropertyBuilder input_currentIndex input_pWildcardAvailable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-697)

  Источник: [core_mqtt_serializer.h:2772](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2772) · [core_mqtt_serializer.h:2773](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2773)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_7bce458e30f97dc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropGet_WildcardId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2773)

- [`net\mqtt\MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29308)

  @[declare_mqtt_getackpacketsize]

  **Форма вызова [`MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29308):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetAckPacketSize(input_pRemainingLength input_pPacketSize input_maxPacketSize input_ackPropertyLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5808)

  Источник: [core_mqtt_serializer.h:3147](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3147) · [core_mqtt_serializer.h:3148](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3148)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9a52b004f97be573).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetAckPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L3148)

- [`net\mqtt\MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29291)

  @[declare_mqtt_getbytesinmqttvec]

  **Форма вызова [`MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29291):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetBytesInMQTTVec(input_pVec input_pOutput)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5551)

  Источник: [core_mqtt.h:1650](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1650) · [core_mqtt.h:1651](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1651)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_268ae07e5f160dd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetBytesInMQTTVec](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1651)

- [`net\mqtt\MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L27803)

  @[declare_mqtt_getincomingpackettypeandlength]

  **Форма вызова [`MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L27803):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetIncomingPacketTypeAndLength(input_readFunc input_pNetworkContext input_pIncomingPacket)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4859)

  Источник: [core_mqtt_serializer.h:1924](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1924) · [core_mqtt_serializer.h:1925](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1925)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_507192d317d912c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetIncomingPacketTypeAndLength](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1925)

- [`net\mqtt\MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L28617)

  Получите type свойства по текущему index в конструкторе свойств.

  **Результат:** #MQTTSuccess, если type свойства получен и действителен;
  #MQTTBadParameter, если переданы недопустимые parameter, index выходит за пределы или type свойства не распознан.

  **Форма вызова [`MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L28617):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetNextPropertyType(input_pPropertyBuilder input_currentIndex input_property)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_prop_deserializer.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-386)

  Источник: [core_mqtt_serializer.h:2520](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2520) · [core_mqtt_serializer.h:2541](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2541)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b1fbea9814f0582d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetNextPropertyType](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L2541)

- [`net\mqtt\MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L29409)

  @[declare_mqtt_getpacketid]

  **Форма вызова [`MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L29409):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPacketId(input_pContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5193)

  Источник: [core_mqtt.h:1379](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1379) · [core_mqtt.h:1380](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1380)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_587391547ed397fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetPacketId](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1380)

- [`net\mqtt\MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L29481)

  Получите удобочитаемое строковое представление type packet MQTT.

  **Результат:** pointer на константную string, содержащую имя type packet.
  Возвращает "UNKNOWN", если type packet не распознан.

  **Пример из документации:**

  ```c
  uint8_t packetType = MQTT_PACKET_TYPE_PUBLISH;
  const char * packetName = MQTT_GetPacketTypeString( packetType );
  printf( "Received packet: %s\n", packetName ); // Prints "Received packet: PUBLISH"
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L29481):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPacketTypeString(input_packetType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5610)

  Источник: [core_mqtt.h:1669](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1669) · [core_mqtt.h:1691](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1691)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_7f8485c0a53372a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetPacketTypeString](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1691)

- [`net\mqtt\MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29468)

  @[declare_mqtt_getpingreqpacketsize]

  **Форма вызова [`MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29468):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(input_pPacketSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:4562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4562)

  Источник: [core_mqtt_serializer.h:1672](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1672) · [core_mqtt_serializer.h:1673](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1673)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_f145150c079a04d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetPingreqPacketSize](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1673)

- [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L28524)

  @[declare_mqtt_getsubackstatuscodes]

  **Форма вызова [`MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L28524):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetSubAckStatusCodes(input_pSubackPacket input_pPayloadStart input_pPayloadSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5301)

  Источник: [core_mqtt.h:1544](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1544) · [core_mqtt.h:1545](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1545)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_3871823bbc064420).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetSubAckStatusCodes](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1545)

- [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L28540)

  @[declare_mqtt_getunsubackstatuscodes]

  **Форма вызова [`MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L28540):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetUnsubAckStatusCodes(input_pUnsubackPacket input_pPayloadStart input_pPayloadSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5392)

  Источник: [core_mqtt.h:1620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1620) · [core_mqtt.h:1621](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1621)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_f53d371c4c9ebf5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_GetUnsubAckStatusCodes](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1621)

<a id="example-capi_587391547ed397fb"></a>
#### Шаблон вызова: `net\mqtt\MQTT_GetPacketId`

Чтение первого идентификатора пакета подготовленного контекста с продвижением счётчика.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @net\mqtt\coremqtt\MQTTContext_t: pContext
        return: uint16_t
        run:
            return: net\mqtt\MQTT_GetPacketId(pContext)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `pContext` | A valid initialized MQTTContext_t with nextPacketId = 1 and no active operations, reset before this test. |

Условия этого примера:

- Use the configured pre/post state hooks and exclusive context ownership; the call advances the counter but sends no packet.

Проверка ожидает нативный результат: `1`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the actual updated context field nextPacketId. | `2` |

[Пример LMX](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2#L52) · [Проверка LMX](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2#L71)

Статус исполнения проверок: `NOT_RUN`.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `buffer`, `length` | Конструктор использует переданный буфер свойств ёмкостью length байтов. |
| `pContext`, `pTransportInterface`, `getTimeFunction`, `userCallback`, `pNetworkBuffer` | Инициализируемый контекст получает транспорт send/recv, часы в миллисекундах, обработчик событий и рабочий сетевой буфер. |
| `storeFunction`, `retrieveFunction`, `clearFunction` | Обработчики сохраняют, извлекают и удаляют пакеты, ожидающие повторной передачи. |
| `pOutgoingPublishRecords`, `outgoingPublishCount`, `pIncomingPublishRecords`, `incomingPublishCount`, `pAckPropsBuf`, `ackPropsBufLength` | Массивы записей QoS и их ёмкости в элементах хранят исходящие/входящие публикации; pAckPropsBuf — буфер свойств ACK ёмкостью ackPropsBufLength байтов. |

- [`net\mqtt\MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L28197)

  @[declare_mqttpropertybuilder_init]

  **Форма вызова [`MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L28197):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropertyBuilder_Init(input_pPropertyBuilder input_buffer input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt_serializer.c:5044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5044)

  Источник: [core_mqtt_serializer.h:1996](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1996) · [core_mqtt_serializer.h:1997](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1997)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_496dc9102fa575a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTTPropertyBuilder_Init](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt_serializer.h#L1997)

- [`net\mqtt\MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L28015)

  @[declare_mqtt_init]

  **Форма вызова [`MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L28015):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Init(input_pContext input_pTransportInterface input_getTimeFunction input_userCallback input_pNetworkBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4179)

  Источник: [core_mqtt.h:532](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L532) · [core_mqtt.h:533](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9490d2c3e51fdb36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_Init](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L533)

- [`net\mqtt\MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L27875)

  @[declare_mqtt_initretransmits]

  **Форма вызова [`MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L27875):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitRetransmits(input_pContext input_storeFunction input_retrieveFunction input_clearFunction)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4313)

  Источник: [core_mqtt.h:718](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L718) · [core_mqtt.h:719](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L719)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_415dc71e34f909ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_InitRetransmits](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L719)

- [`net\mqtt\MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L27903)

  @[declare_mqtt_initstatefulqos]

  **Форма вызова [`MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L27903):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitStatefulQoS(input_pContext input_pOutgoingPublishRecords input_outgoingPublishCount input_pIncomingPublishRecords input_incomingPublishCount input_pAckPropsBuf input_ackPropsBufLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4242)

  Источник: [core_mqtt.h:619](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L619) · [core_mqtt.h:620](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L620)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_0121c0739081b371).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_InitStatefulQoS](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L620)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`pContext` и `packetId` выбирают ожидающую подтверждения публикацию QoS > 0. CancelCallback снимает её callback с ожидания; уже отправленную публикацию он не отменяет.

- [`net\mqtt\MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L28404)

  @[declare_mqtt_cancelcallback]

  **Форма вызова [`MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L28404):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CancelCallback(input_pContext input_packetId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_mqtt.c:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4353)

  Источник: [core_mqtt.h:1076](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1076) · [core_mqtt.h:1077](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1077)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_199a2d89cd1ea87e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Репозиторий: coremqtt: MQTT_CancelCallback](https://github.com/FreeRTOS/coreMQTT/blob/1d2a3eac563466663454ccabd15facb2ec29ebb8/source/include/core_mqtt.h#L1077)

[Все группы операторов](../operators.ru.md)
