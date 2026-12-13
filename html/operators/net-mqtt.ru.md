# Сообщения MQTT

Сообщения MQTT — библиотека coreMQTT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\mqtt`.

MQTT передаёт сообщения через broker по именованным темам. Подключитесь, оформите подписки, публикуйте сообщения и обслуживайте сетевой цикл. QoS и идентификаторы пакетов определяют подтверждения доставки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| coreMQTT | [Справка](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L27969) | Клиентское состояние MQTT с функциями транспорта, часов и обработки событий, предоставленными приложением. |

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

- [`net\mqtt\MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28844)

  @[declare_mqttpropadd_sessionexpiry]

  **Форма вызова [`MQTTPropAdd_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L28844):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_SessionExpiry(input_pPropertyBuilder input_sessionExpiry input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-805)

  Источник: [core_mqtt_serializer.h:2116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2116) · [Адаптер LMX: net.lm2:28833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28833) · [core_mqtt_serializer.h:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2117) · [Адаптер LMX: net.lm2:28833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28833)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_020adaadf5d8cbec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2117 (coremqtt: MQTTPropAdd_SessionExpiry)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2117) · [Адаптер LMX: net.lm2:28833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28833)

- [`net\mqtt\MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L28875)

  @[declare_mqttpropadd_willdelayinterval]

  **Форма вызова [`MQTTPropAdd_WillDelayInterval`](../../docs/core_catalog/bindings/net.lm2#L28875):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_WillDelayInterval(input_pPropertyBuilder input_willDelayInterval input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1017)

  Источник: [core_mqtt_serializer.h:2341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2341) · [Адаптер LMX: net.lm2:28864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28864) · [core_mqtt_serializer.h:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2342) · [Адаптер LMX: net.lm2:28864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28864)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_5d34096de6257af0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2342 (coremqtt: MQTTPropAdd_WillDelayInterval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2342) · [Адаптер LMX: net.lm2:28864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28864)

- [`net\mqtt\MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L29965)

  @[declare_mqtt_checkconnectstatus]

  **Форма вызова [`MQTT_CheckConnectStatus`](../../docs/core_catalog/bindings/net.lm2#L29965):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CheckConnectStatus(input_pContext)
  ```

  <a id="worked-capi_df2fdfdc9ff9f04e"></a>
  **Пример на LMX · `MQTT_CheckConnectStatus`**

  Вызовем `MQTT_CheckConnectStatus` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_CheckConnectStatus(pContext)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt.c:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4385)

  Источник: [core_mqtt.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-735) · [Адаптер LMX: net.lm2:29959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29959) · [core_mqtt.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-736) · [Адаптер LMX: net.lm2:29959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29959)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_df2fdfdc9ff9f04e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:736 (coremqtt: MQTT_CheckConnectStatus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-736) · [Адаптер LMX: net.lm2:29959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29959)

- [`net\mqtt\MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L28483)

  @[declare_mqtt_connect]

  **Форма вызова [`MQTT_Connect`](../../docs/core_catalog/bindings/net.lm2#L28483):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Connect(input_pContext input_pConnectInfo input_pWillInfo input_timeoutMs input_pSessionPresent input_pPropertyBuilder input_pWillPropertyBuilder)
  ```

  **Реализация C:** [core_mqtt.c:4426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4426)

  Источник: [core_mqtt.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-897) · [Адаптер LMX: net.lm2:28462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28462) · [core_mqtt.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-898) · [Адаптер LMX: net.lm2:28462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28462)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9c0abddd63d2f0e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:898 (coremqtt: MQTT_Connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-898) · [Адаптер LMX: net.lm2:28462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28462)

- [`net\mqtt\MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L29151)

  @[declare_mqtt_deserializedisconnect]

  **Форма вызова [`MQTT_DeserializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L29151):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeDisconnect(input_pPacket input_maxPacketSize input_pDisconnectInfo input_pPropBuffer)
  ```

  **Реализация C:** [core_mqtt_serializer.c:5952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5952)

  Источник: [core_mqtt_serializer.h:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3208) · [Адаптер LMX: net.lm2:29139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29139) · [core_mqtt_serializer.h:3209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3209) · [Адаптер LMX: net.lm2:29139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29139)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_bd30f87c1b39ba8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3209 (coremqtt: MQTT_DeserializeDisconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3209) · [Адаптер LMX: net.lm2:29139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29139)

- [`net\mqtt\MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L28499)

  @[declare_mqtt_disconnect]

  **Форма вызова [`MQTT_Disconnect`](../../docs/core_catalog/bindings/net.lm2#L28499):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Disconnect(input_pContext input_pPropertyBuilder input_pReasonCode)
  ```

  **Реализация C:** [core_mqtt.c:5060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5060)

  Источник: [core_mqtt.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1222) · [Адаптер LMX: net.lm2:28488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28488) · [core_mqtt.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1223) · [Адаптер LMX: net.lm2:28488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28488)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_8afa7f80f26697ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1223 (coremqtt: MQTT_Disconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1223) · [Адаптер LMX: net.lm2:28488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28488)

- [`net\mqtt\MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L29938)

  @[declare_mqtt_processloop]

  **Форма вызова [`MQTT_ProcessLoop`](../../docs/core_catalog/bindings/net.lm2#L29938):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ProcessLoop(input_pContext)
  ```

  **Реализация C:** [core_mqtt.c:5140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5140)

  Источник: [core_mqtt.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1293) · [Адаптер LMX: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29926) · [core_mqtt.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1294) · [Адаптер LMX: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29926)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1a5922107cc84476).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1294 (coremqtt: MQTT_ProcessLoop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1294) · [Адаптер LMX: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29926)

- [`net\mqtt\MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L29944)

  @[declare_mqtt_receiveloop]

  **Форма вызова [`MQTT_ReceiveLoop`](../../docs/core_catalog/bindings/net.lm2#L29944):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ReceiveLoop(input_pContext)
  ```

  **Реализация C:** [core_mqtt.c:5167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5167)

  Источник: [core_mqtt.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1368) · [Адаптер LMX: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29926) · [core_mqtt.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1369) · [Адаптер LMX: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29926)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_0d2932f6e9ac996c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1369 (coremqtt: MQTT_ReceiveLoop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1369) · [Адаптер LMX: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29926)

- [`net\mqtt\MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L28914)

  @[declare_mqtt_serializeconnect]

  **Форма вызова [`MQTT_SerializeConnect`](../../docs/core_catalog/bindings/net.lm2#L28914):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeConnect(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_remainingLength input_pFixedBuffer)
  ```

  **Реализация C:** [core_mqtt_serializer.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3455)

  Источник: [core_mqtt_serializer.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-931) · [Адаптер LMX: net.lm2:28899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28899) · [core_mqtt_serializer.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-932) · [Адаптер LMX: net.lm2:28899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28899)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a2636d6222da806e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:932 (coremqtt: MQTT_SerializeConnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-932) · [Адаптер LMX: net.lm2:28899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28899)

- [`net\mqtt\MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L29205)

  @[declare_mqtt_serializedisconnect]

  **Форма вызова [`MQTT_SerializeDisconnect`](../../docs/core_catalog/bindings/net.lm2#L29205):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeDisconnect(input_pDisconnectProperties input_pReasonCode input_remainingLength input_pFixedBuffer)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4476)

  Источник: [core_mqtt_serializer.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1641) · [Адаптер LMX: net.lm2:29190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29190) · [core_mqtt_serializer.h:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1642) · [Адаптер LMX: net.lm2:29190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29190)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9ee650ab19994f55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1642 (coremqtt: MQTT_SerializeDisconnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1642) · [Адаптер LMX: net.lm2:29190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29190)

- [`net\mqtt\MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29222)

  @[declare_mqtt_validateconnectproperties]

  **Форма вызова [`MQTT_ValidateConnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29222):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateConnectProperties(input_pPropertyBuilder input_isRequestProblemInfoSet input_pPacketMaxSizeValue)
  ```

  **Реализация C:** [core_mqtt_serializer.c:5434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5434)

  Источник: [core_mqtt_serializer.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2027) · [Адаптер LMX: net.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29210) · [core_mqtt_serializer.h:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2028) · [Адаптер LMX: net.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29210)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_538191ebd0e4a50f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2028 (coremqtt: MQTT_ValidateConnectProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2028) · [Адаптер LMX: net.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29210)

- [`net\mqtt\MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29910)

  @[declare_mqtt_validatedisconnectproperties]

  **Форма вызова [`MQTT_ValidateDisconnectProperties`](../../docs/core_catalog/bindings/net.lm2#L29910):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateDisconnectProperties(input_connectSessionExpiry input_pPropertyBuilder)
  ```

  **Реализация C:** [core_mqtt_serializer.c:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5877)

  Источник: [core_mqtt_serializer.h:3166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3166) · [Адаптер LMX: net.lm2:29900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29900) · [core_mqtt_serializer.h:3167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3167) · [Адаптер LMX: net.lm2:29900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29900)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9c32cba12688eeba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3167 (coremqtt: MQTT_ValidateDisconnectProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3167) · [Адаптер LMX: net.lm2:29900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29900)

- [`net\mqtt\MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L30002)

  @[declare_mqtt_validatewillproperties]

  **Форма вызова [`MQTT_ValidateWillProperties`](../../docs/core_catalog/bindings/net.lm2#L30002):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateWillProperties(input_pPropertyBuilder)
  ```

  **Реализация C:** [core_mqtt_serializer.c:5081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5081)

  Источник: [core_mqtt_serializer.h:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2010) · [Адаптер LMX: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29981) · [core_mqtt_serializer.h:2011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2011) · [Адаптер LMX: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29981)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_de7bafee284594c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2011 (coremqtt: MQTT_ValidateWillProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2011) · [Адаптер LMX: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29981)

- [`net\mqtt\updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L29185)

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

  **Форма вызова [`updateContextWithConnectProps`](../../docs/core_catalog/bindings/net.lm2#L29185):**

  ```lm2
  net\mqtt\coremqtt\updateContextWithConnectProps(input_pPropBuilder input_pConnectProperties)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function обрабатывает построитель свойств и обновляет свойства подключения в context MQTT. Он обрабатывает преобразование и проверку свойств из конструктора свойств в structure свойств подключения.

  </details>

  **Реализация C:** [core_mqtt_serializer.c:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3012)

  Источник: [core_mqtt_serializer.h:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2481) · [Адаптер LMX: net.lm2:29173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29173) · [core_mqtt_serializer.h:2517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2517) · [Адаптер LMX: net.lm2:29173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29173)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_67837a5665a0b094).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2517 (coremqtt: updateContextWithConnectProps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2517) · [Адаптер LMX: net.lm2:29173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29173)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex`, `pSessionExpiry` | Get читает свойство из конструктора по currentIndex, продвигает индекс после успеха и возвращает срок сеанса в секундах через pSessionExpiry. |
| `pConnectInfo`, `pWillInfo`, `pConnectProperties`, `pWillProperties`, `pDisconnectProperties`, `pReasonCode` | Входные параметры подключения, завещания или отключения и их свойства определяют размер соответствующего пакета. |
| `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Выходы получают поле Remaining Length и полный размер пакета; maxPacketSize задаёт допустимый максимум. Все размеры — байты. |

- [`net\mqtt\MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L29516)

  @[declare_mqttpropget_sessionexpiry]

  **Форма вызова [`MQTTPropGet_SessionExpiry`](../../docs/core_catalog/bindings/net.lm2#L29516):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SessionExpiry(input_pPropertyBuilder input_currentIndex input_pSessionExpiry)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-623)

  Источник: [core_mqtt_serializer.h:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2640) · [Адаптер LMX: net.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29505) · [core_mqtt_serializer.h:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2641) · [Адаптер LMX: net.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29505)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_37af41d7ad40d16b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2641 (coremqtt: MQTTPropGet_SessionExpiry)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2641) · [Адаптер LMX: net.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29505)

- [`net\mqtt\MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28894)

  @[declare_mqtt_getconnectpacketsize]

  **Форма вызова [`MQTT_GetConnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28894):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetConnectPacketSize(input_pConnectInfo input_pWillInfo input_pConnectProperties input_pWillProperties input_pRemainingLength input_pPacketSize)
  ```

  **Реализация C:** [core_mqtt_serializer.c:3124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3124)

  Источник: [core_mqtt_serializer.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-860) · [Адаптер LMX: net.lm2:28880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28880) · [core_mqtt_serializer.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-861) · [Адаптер LMX: net.lm2:28880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28880)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1c723857b704eeea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:861 (coremqtt: MQTT_GetConnectPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-861) · [Адаптер LMX: net.lm2:28880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28880)

- [`net\mqtt\MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29642)

  @[declare_mqtt_getdisconnectpacketsize]

  **Форма вызова [`MQTT_GetDisconnectPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29642):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(input_pDisconnectProperties input_pRemainingLength input_pPacketSize input_maxPacketSize input_pReasonCode)
  ```

  <a id="worked-capi_1c3e6a9551739f29"></a>
  **Пример на LMX · `MQTT_GetDisconnectPacketSize`**

  Вызовем `MQTT_GetDisconnectPacketSize` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_GetDisconnectPacketSize(pDisconnectProperties pRemainingLength pPacketSize maxPacketSize pReasonCode)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt_serializer.c:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4365)

  Источник: [core_mqtt_serializer.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1579) · [Адаптер LMX: net.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29627) · [core_mqtt_serializer.h:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1580) · [Адаптер LMX: net.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29627)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1c3e6a9551739f29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1580 (coremqtt: MQTT_GetDisconnectPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1580) · [Адаптер LMX: net.lm2:29627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29627)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`pConnectProperties` — изменяемая структура MQTTConnectionProperties_t; MQTT_InitConnect задаёт её начальные значения.

- [`net\mqtt\MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L29921)

  @[declare_mqtt_initconnect]

  **Форма вызова [`MQTT_InitConnect`](../../docs/core_catalog/bindings/net.lm2#L29921):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitConnect(input_pConnectProperties)
  ```

  <a id="worked-capi_113d7732d9142bd0"></a>
  **Пример на LMX · `MQTT_InitConnect`**

  Вызовем `MQTT_InitConnect` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_InitConnect(pConnectProperties)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt_serializer.c:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5011)

  Источник: [core_mqtt_serializer.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1981) · [Адаптер LMX: net.lm2:29915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29915) · [core_mqtt_serializer.h:1982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1982) · [Адаптер LMX: net.lm2:29915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29915)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_113d7732d9142bd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1982 (coremqtt: MQTT_InitConnect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1982) · [Адаптер LMX: net.lm2:29915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29915)

<a id="purpose-security"></a>
## Идентификация и защищённый канал

Идентификатор клиента, учётные данные и TLS-настройки задаются до подключения.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `pOptionalMqttPacketType`, `currentIndex` | Конструктор хранит свойства аутентификации. Add может проверять их допустимость для pOptionalMqttPacketType; Get читает по currentIndex и продвигает его после успеха. |
| `authData`, `authDataLength`, `authMethod`, `authMethodLength` | Входные данные и имя метода аутентификации передаются с отдельными длинами в байтах. |
| `pAuthData`, `pAuthDataLen`, `pAuthMethod`, `pAuthMethodLen` | Выходные указатели и длины получают данные и имя метода из свойства; строки передаются вместе с длиной. |

- [`net\mqtt\MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28587)

  @[declare_mqttpropadd_authdata]

  **Форма вызова [`MQTTPropAdd_AuthData`](../../docs/core_catalog/bindings/net.lm2#L28587):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_AuthData(input_pPropertyBuilder input_authData input_authDataLength input_pOptionalMqttPacketType)
  ```

  <a id="worked-capi_9590823e0c0b715a"></a>
  **Пример на LMX · `MQTTPropAdd_AuthData`**

  Вызовем `MQTTPropAdd_AuthData` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTTPropAdd_AuthData(pPropertyBuilder authData authDataLength pOptionalMqttPacketType)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt_prop_serializer.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-941)

  Источник: [core_mqtt_serializer.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2274) · [Адаптер LMX: net.lm2:28574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28574) · [core_mqtt_serializer.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2275) · [Адаптер LMX: net.lm2:28574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28574)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9590823e0c0b715a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2275 (coremqtt: MQTTPropAdd_AuthData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2275) · [Адаптер LMX: net.lm2:28574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28574)

- [`net\mqtt\MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28604)

  @[declare_mqttpropadd_authmethod]

  **Форма вызова [`MQTTPropAdd_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L28604):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_AuthMethod(input_pPropertyBuilder input_authMethod input_authMethodLength input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-913)

  Источник: [core_mqtt_serializer.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2250) · [Адаптер LMX: net.lm2:28591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28591) · [core_mqtt_serializer.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2251) · [Адаптер LMX: net.lm2:28591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28591)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_d36690a449e2d66d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2251 (coremqtt: MQTTPropAdd_AuthMethod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2251) · [Адаптер LMX: net.lm2:28591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28591)

- [`net\mqtt\MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L29257)

  @[declare_mqttpropget_authdata]

  **Форма вызова [`MQTTPropGet_AuthData`](../../docs/core_catalog/bindings/net.lm2#L29257):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AuthData(input_pPropertyBuilder input_currentIndex input_pAuthData input_pAuthDataLen)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-763)

  Источник: [core_mqtt_serializer.h:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2891) · [Адаптер LMX: net.lm2:29244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29244) · [core_mqtt_serializer.h:2892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2892) · [Адаптер LMX: net.lm2:29244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29244)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_f5d4a3ead5ec06ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2892 (coremqtt: MQTTPropGet_AuthData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2892) · [Адаптер LMX: net.lm2:29244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29244)

- [`net\mqtt\MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L29274)

  @[declare_mqttpropget_authmethod]

  **Форма вызова [`MQTTPropGet_AuthMethod`](../../docs/core_catalog/bindings/net.lm2#L29274):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AuthMethod(input_pPropertyBuilder input_currentIndex input_pAuthMethod input_pAuthMethodLen)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-753)

  Источник: [core_mqtt_serializer.h:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2873) · [Адаптер LMX: net.lm2:29261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29261) · [core_mqtt_serializer.h:2874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2874) · [Адаптер LMX: net.lm2:29261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29261)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_66dfc5b4549f9771).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2874 (coremqtt: MQTTPropGet_AuthMethod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2874) · [Адаптер LMX: net.lm2:29261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29261)

<a id="purpose-subscription"></a>
## Подписки

Подписка связывает фильтр тем с доставкой входящих сообщений; unsubscribe снимает эту связь.

| Аргументы | Назначение и применение |
| --- | --- |
| `pContext`, `pSubscriptionList`, `subscriptionCount`, `packetId` | Контекст отправляет subscriptionCount записей подписки или отписки из pSubscriptionList. packetId связывает запрос с SUBACK/UNSUBACK. |
| `pPropertyBuilder`, `pSubscribeProperties`, `pUnsubscribeProperties`, `propBuilder`, `pOptionalMqttPacketType` | Конструкторы задают свойства пакета. Необязательный тип позволяет Add проверить допустимость свойства; Validate проверяет набор перед отправкой. |
| `subscriptionId`, `pSubscriptionId`, `currentIndex`, `isSubscriptionIdAvailable` | subscriptionId добавляется в свойства; Get возвращает его через pSubscriptionId и продвигает currentIndex. isSubscriptionIdAvailable сообщает, разрешает ли сервер такие идентификаторы. |
| `pRemainingLength`, `pPacketSize`, `remainingLength`, `maxPacketSize`, `pFixedBuffer` | Get вычисляет Remaining Length и полный размер в байтах с учётом maxPacketSize; Serialize получает рассчитанный remainingLength и записывает пакет в pFixedBuffer. |

- [`net\mqtt\MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28860)

  @[declare_mqttpropadd_subscriptionid]

  **Форма вызова [`MQTTPropAdd_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L28860):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_SubscriptionId(input_pPropertyBuilder input_subscriptionId input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-615)

  Источник: [core_mqtt_serializer.h:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2073) · [Адаптер LMX: net.lm2:28848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28848) · [core_mqtt_serializer.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2074) · [Адаптер LMX: net.lm2:28848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28848)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_f2eeb239943134d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2074 (coremqtt: MQTTPropAdd_SubscriptionId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2074) · [Адаптер LMX: net.lm2:28848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28848)

- [`net\mqtt\MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L29531)

  @[declare_mqttpropget_subscriptionid]

  **Форма вызова [`MQTTPropGet_SubscriptionId`](../../docs/core_catalog/bindings/net.lm2#L29531):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SubscriptionId(input_pPropertyBuilder input_currentIndex input_pSubscriptionId)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-820)

  Источник: [core_mqtt_serializer.h:2992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2992) · [Адаптер LMX: net.lm2:29520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29520) · [core_mqtt_serializer.h:2993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2993) · [Адаптер LMX: net.lm2:29520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29520)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c647db9401085c99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2993 (coremqtt: MQTTPropGet_SubscriptionId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2993) · [Адаптер LMX: net.lm2:29520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29520)

- [`net\mqtt\MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29802)

  @[declare_mqtt_getsubscribepacketsize]

  **Форма вызова [`MQTT_GetSubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29802):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetSubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  **Реализация C:** [core_mqtt_serializer.c:3537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3537)

  Источник: [core_mqtt_serializer.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1006) · [Адаптер LMX: net.lm2:29786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29786) · [core_mqtt_serializer.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1007) · [Адаптер LMX: net.lm2:29786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29786)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9a79bd3e8d2cd692).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1007 (coremqtt: MQTT_GetSubscribePacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1007) · [Адаптер LMX: net.lm2:29786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29786)

- [`net\mqtt\MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29822)

  @[declare_mqtt_getunsubscribepacketsize]

  **Форма вызова [`MQTT_GetUnsubscribePacketSize`](../../docs/core_catalog/bindings/net.lm2#L29822):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetUnsubscribePacketSize(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  **Реализация C:** [core_mqtt_serializer.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3728)

  Источник: [core_mqtt_serializer.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1146) · [Адаптер LMX: net.lm2:29806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29806) · [core_mqtt_serializer.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1147) · [Адаптер LMX: net.lm2:29806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29806)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a7215df37926e9d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1147 (coremqtt: MQTT_GetUnsubscribePacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1147) · [Адаптер LMX: net.lm2:29806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29806)

- [`net\mqtt\MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L29759)

  @[declare_mqtt_serializesubscribe]

  **Форма вызова [`MQTT_SerializeSubscribe`](../../docs/core_catalog/bindings/net.lm2#L29759):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeSubscribe(input_pSubscriptionList input_subscriptionCount input_pSubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  **Реализация C:** [core_mqtt_serializer.c:3604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3604)

  Источник: [core_mqtt_serializer.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1081) · [Адаптер LMX: net.lm2:29742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29742) · [core_mqtt_serializer.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1082) · [Адаптер LMX: net.lm2:29742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29742)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_265485ba9a9cc30f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1082 (coremqtt: MQTT_SerializeSubscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1082) · [Адаптер LMX: net.lm2:29742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29742)

- [`net\mqtt\MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L29781)

  @[declare_mqtt_serializeunsubscribe]

  **Форма вызова [`MQTT_SerializeUnsubscribe`](../../docs/core_catalog/bindings/net.lm2#L29781):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeUnsubscribe(input_pSubscriptionList input_subscriptionCount input_pUnsubscribeProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  **Реализация C:** [core_mqtt_serializer.c:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3852)

  Источник: [core_mqtt_serializer.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1231) · [Адаптер LMX: net.lm2:29763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29763) · [core_mqtt_serializer.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1232) · [Адаптер LMX: net.lm2:29763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29763)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c4646e035c9f179a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1232 (coremqtt: MQTT_SerializeUnsubscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1232) · [Адаптер LMX: net.lm2:29763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29763)

- [`net\mqtt\MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L28535)

  @[declare_mqtt_subscribe]

  **Форма вызова [`MQTT_Subscribe`](../../docs/core_catalog/bindings/net.lm2#L28535):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Subscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
  ```

  **Реализация C:** [core_mqtt.c:4659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4659)

  Источник: [core_mqtt.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-972) · [Адаптер LMX: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28521) · [core_mqtt.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-974) · [Адаптер LMX: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28521)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_03699fb2de384032).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:974 (coremqtt: MQTT_Subscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-974) · [Адаптер LMX: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28521)

- [`net\mqtt\MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L28545)

  @[declare_mqtt_unsubscribe]

  **Форма вызова [`MQTT_Unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L28545):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Unsubscribe(input_pContext input_pSubscriptionList input_subscriptionCount input_packetId input_pPropertyBuilder)
  ```

  **Реализация C:** [core_mqtt.c:4993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4993)

  Источник: [core_mqtt.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1168) · [Адаптер LMX: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28521) · [core_mqtt.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1169) · [Адаптер LMX: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28521)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_24bb9501aa341744).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1169 (coremqtt: MQTT_Unsubscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1169) · [Адаптер LMX: net.lm2:28521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28521)

- [`net\mqtt\MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L28410)

  @[declare_mqtt_validatesubscribeproperties]

  **Форма вызова [`MQTT_ValidateSubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L28410):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateSubscribeProperties(input_isSubscriptionIdAvailable input_propBuilder)
  ```

  **Реализация C:** [core_mqtt_serializer.c:5489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5489)

  Источник: [core_mqtt_serializer.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2476) · [Адаптер LMX: net.lm2:28402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28402) · [core_mqtt_serializer.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2477) · [Адаптер LMX: net.lm2:28402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28402)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b0dfb4fc79c2b83c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2477 (coremqtt: MQTT_ValidateSubscribeProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2477) · [Адаптер LMX: net.lm2:28402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28402)

- [`net\mqtt\MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L29995)

  @[declare_mqtt_validateunsubscribeproperties]

  **Форма вызова [`MQTT_ValidateUnsubscribeProperties`](../../docs/core_catalog/bindings/net.lm2#L29995):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(input_pPropertyBuilder)
  ```

  <a id="worked-capi_3e23495357a397c9"></a>
  **Пример на LMX · `MQTT_ValidateUnsubscribeProperties`**

  Вызовем `MQTT_ValidateUnsubscribeProperties` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_ValidateUnsubscribeProperties(pPropertyBuilder)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt_serializer.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3796)

  Источник: [core_mqtt_serializer.h:3106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3106) · [Адаптер LMX: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29981) · [core_mqtt_serializer.h:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3107) · [Адаптер LMX: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29981)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_3e23495357a397c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3107 (coremqtt: MQTT_ValidateUnsubscribeProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3107) · [Адаптер LMX: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29981)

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

- [`net\mqtt\MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L28829)

  @[declare_mqttpropadd_messageexpiry]

  **Форма вызова [`MQTTPropAdd_MessageExpiry`](../../docs/core_catalog/bindings/net.lm2#L28829):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_MessageExpiry(input_pPropertyBuilder input_messageExpiry input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1004)

  Источник: [core_mqtt_serializer.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2319) · [Адаптер LMX: net.lm2:28818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28818) · [core_mqtt_serializer.h:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2320) · [Адаптер LMX: net.lm2:28818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28818)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_2c930bdfdfc96837).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2320 (coremqtt: MQTTPropAdd_MessageExpiry)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2320) · [Адаптер LMX: net.lm2:28818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28818)

- [`net\mqtt\MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L28690)

  @[declare_mqttpropadd_payloadformat]

  **Форма вызова [`MQTTPropAdd_PayloadFormat`](../../docs/core_catalog/bindings/net.lm2#L28690):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_PayloadFormat(input_pPropertyBuilder input_payloadFormat input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-989)

  Источник: [core_mqtt_serializer.h:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2297) · [Адаптер LMX: net.lm2:28678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28678) · [core_mqtt_serializer.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2298) · [Адаптер LMX: net.lm2:28678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28678)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b7dfa846bf6e3535).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2298 (coremqtt: MQTTPropAdd_PayloadFormat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2298) · [Адаптер LMX: net.lm2:28678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28678)

- [`net\mqtt\MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28655)

  @[declare_mqttpropadd_responsetopic]

  **Форма вызова [`MQTTPropAdd_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L28655):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ResponseTopic(input_pPropertyBuilder input_responseTopic input_responseTopicLength input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1055)

  Источник: [core_mqtt_serializer.h:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2386) · [Адаптер LMX: net.lm2:28642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28642) · [core_mqtt_serializer.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2387) · [Адаптер LMX: net.lm2:28642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28642)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_62aad1d266c3c4bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2387 (coremqtt: MQTTPropAdd_ResponseTopic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2387) · [Адаптер LMX: net.lm2:28642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28642)

- [`net\mqtt\MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28798)

  @[declare_mqttpropadd_topicalias]

  **Форма вызова [`MQTTPropAdd_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L28798):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_TopicAlias(input_pPropertyBuilder input_topicAlias input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1030)

  Источник: [core_mqtt_serializer.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2363) · [Адаптер LMX: net.lm2:28787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28787) · [core_mqtt_serializer.h:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2364) · [Адаптер LMX: net.lm2:28787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28787)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_ad3351b550a5c591).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2364 (coremqtt: MQTTPropAdd_TopicAlias)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2364) · [Адаптер LMX: net.lm2:28787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28787)

- [`net\mqtt\MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28783)

  @[declare_mqttpropadd_topicaliasmax]

  **Форма вызова [`MQTTPropAdd_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L28783):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_TopicAliasMax(input_pPropertyBuilder input_topicAliasMax input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-869)

  Источник: [core_mqtt_serializer.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2183) · [Адаптер LMX: net.lm2:28772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28772) · [core_mqtt_serializer.h:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2184) · [Адаптер LMX: net.lm2:28772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28772)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c776ab01a844035e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2184 (coremqtt: MQTTPropAdd_TopicAliasMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2184) · [Адаптер LMX: net.lm2:28772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28772)

- [`net\mqtt\MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L28341)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_CalculateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L28341):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CalculateStatePublish(input_opType input_qos)
  ```

  **Реализация C:** [core_mqtt_state.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-851)

  Источник: [core_mqtt_state.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:28333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28333) · [core_mqtt_state.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:28333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28333)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a4fb5bb74c01c85d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:100 (coremqtt: MQTT_CalculateStatePublish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:28333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28333)

- [`net\mqtt\MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L29112)

  @[declare_mqtt_deserializepublish]

  **Форма вызова [`MQTT_DeserializePublish`](../../docs/core_catalog/bindings/net.lm2#L29112):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializePublish(input_pIncomingPacket input_pPacketId input_pPublishInfo input_propBuffer input_maxPacketSize input_topicAliasMax)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4625)

  Источник: [core_mqtt_serializer.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1785) · [Адаптер LMX: net.lm2:29096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29096) · [core_mqtt_serializer.h:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1786) · [Адаптер LMX: net.lm2:29096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29096)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_69ffa011f7f90bc5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1786 (coremqtt: MQTT_DeserializePublish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1786) · [Адаптер LMX: net.lm2:29096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29096)

- [`net\mqtt\MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L28382)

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

  **Форма вызова [`MQTT_MatchTopic`](../../docs/core_catalog/bindings/net.lm2#L28382):**

  ```lm2
  net\mqtt\coremqtt\MQTT_MatchTopic(input_pTopicName input_topicNameLength input_pTopicFilter input_topicFilterLength input_pIsMatch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. API предполагает, что переданное имя темы действительно и соответствует требованиям спецификации MQTT 5.0 . Недопустимые имена тем (например, содержащие подстановочные знаки) не следует передавать в function.
  Кроме того, API проверяет правильность фильтра темы для подстановочных знаков, только если переданное имя темы и фильтр темы не имеют точного совпадения string.

  Примечание. Как указано в разделе MQTT 5.0 4.7.1 , уровень темы может быть пустым, и
  подстановочный знак '#' также соответствует родительскому уровню. Например, "sport/" соответствует "sport/+" и "+/+", а "sport" соответствует "sport/#".

  </details>

  **Реализация C:** [core_mqtt.c:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5222)

  Источник: [core_mqtt.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1383) · [Адаптер LMX: net.lm2:28362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28362) · [core_mqtt.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1431) · [Адаптер LMX: net.lm2:28362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28362)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_629031c47f1f59fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1431 (coremqtt: MQTT_MatchTopic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1431) · [Адаптер LMX: net.lm2:28362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28362)

  <a id="scenario-more_systems_mqtt_topic_filter"></a>
  **Проверить фильтры подписки MQTT**

  Сравним тему home/kitchen/temp с фильтрами подписки. Знак + заменяет один уровень темы, а # — оставшуюся часть пути.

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

  Фильтры home/+/temp и home/# подходят. home/+/humidity и другой корневой уровень не подходят.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mqtt_topic_filter.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mqtt_topic_filter.lm3&lang=ru&ref=main#line-1)

- [`net\mqtt\MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L28516)

  @[declare_mqtt_publish]

  **Форма вызова [`MQTT_Publish`](../../docs/core_catalog/bindings/net.lm2#L28516):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Publish(input_pContext input_pPublishInfo input_packetId input_pPropertyBuilder)
  ```

  **Реализация C:** [core_mqtt.c:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4731)

  Источник: [core_mqtt.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1052) · [Адаптер LMX: net.lm2:28504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28504) · [core_mqtt.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1053) · [Адаптер LMX: net.lm2:28504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28504)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_e77f66c41ce981fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1053 (coremqtt: MQTT_Publish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1053) · [Адаптер LMX: net.lm2:28504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28504)

- [`net\mqtt\MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L28927)

  @[declare_mqtt_publishtoresend]

  **Форма вызова [`MQTT_PublishToResend`](../../docs/core_catalog/bindings/net.lm2#L28927):**

  ```lm2
  net\mqtt\coremqtt\MQTT_PublishToResend(input_pMqttContext input_pCursor)
  ```

  **Реализация C:** [core_mqtt_state.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1120)

  Источник: [core_mqtt_state.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-283) · [Адаптер LMX: net.lm2:28919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28919) · [core_mqtt_state.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-284) · [Адаптер LMX: net.lm2:28919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28919)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c7ab69fbaf6e928b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:284 (coremqtt: MQTT_PublishToResend)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-284) · [Адаптер LMX: net.lm2:28919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28919)

- [`net\mqtt\MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L29702)

  @[declare_mqtt_serializepublish]

  **Форма вызова [`MQTT_SerializePublish`](../../docs/core_catalog/bindings/net.lm2#L29702):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublish(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer)
  ```

  **Реализация C:** [core_mqtt_serializer.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3981)

  Источник: [core_mqtt_serializer.h:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1374) · [Адаптер LMX: net.lm2:29687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29687) · [core_mqtt_serializer.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1375) · [Адаптер LMX: net.lm2:29687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29687)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_6aa76bec08a441b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1375 (coremqtt: MQTT_SerializePublish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1375) · [Адаптер LMX: net.lm2:29687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29687)

- [`net\mqtt\MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L29682)

  @[declare_mqtt_serializepublishheader]

  **Форма вызова [`MQTT_SerializePublishHeader`](../../docs/core_catalog/bindings/net.lm2#L29682):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublishHeader(input_pPublishInfo input_pPublishProperties input_packetId input_remainingLength input_pFixedBuffer input_pHeaderSize)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4086)

  Источник: [core_mqtt_serializer.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1479) · [Адаптер LMX: net.lm2:29665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29665) · [core_mqtt_serializer.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1480) · [Адаптер LMX: net.lm2:29665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29665)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_ea8ea10bc5c8b4b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1480 (coremqtt: MQTT_SerializePublishHeader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1480) · [Адаптер LMX: net.lm2:29665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29665)

- [`net\mqtt\MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L29719)

  @[declare_mqtt_serializepublishheaderwithouttopic]

  **Форма вызова [`MQTT_SerializePublishHeaderWithoutTopic`](../../docs/core_catalog/bindings/net.lm2#L29719):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePublishHeaderWithoutTopic(input_pPublishInfo input_remainingLength input_pBuffer input_headerSize)
  ```

  **Реализация C:** [core_mqtt_serializer.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-916)

  Источник: [core_mqtt_serializer.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1395) · [Адаптер LMX: net.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29707) · [core_mqtt_serializer.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1396) · [Адаптер LMX: net.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29707)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_938530d19bceb4f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1396 (coremqtt: MQTT_SerializePublishHeaderWithoutTopic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1396) · [Адаптер LMX: net.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29707)

- [`net\mqtt\MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L29866)

  @[declare_mqtt_updateduplicatepublishflag]

  **Форма вызова [`MQTT_UpdateDuplicatePublishFlag`](../../docs/core_catalog/bindings/net.lm2#L29866):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateDuplicatePublishFlag(input_pHeader input_set)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4924)

  Источник: [core_mqtt_serializer.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1963) · [Адаптер LMX: net.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29858) · [core_mqtt_serializer.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1964) · [Адаптер LMX: net.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29858)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_bcd4ef9be2a65be0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1964 (coremqtt: MQTT_UpdateDuplicatePublishFlag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1964) · [Адаптер LMX: net.lm2:29858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29858)

- [`net\mqtt\MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L29020)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_UpdateStatePublish`](../../docs/core_catalog/bindings/net.lm2#L29020):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateStatePublish(input_pMqttContext input_packetId input_opType input_qos input_pNewState)
  ```

  **Реализация C:** [core_mqtt_state.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-880)

  Источник: [core_mqtt_state.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29006) · [core_mqtt_state.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29006)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1e182755fee5f5cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:122 (coremqtt: MQTT_UpdateStatePublish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:29006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29006)

- [`net\mqtt\MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L29988)

  @[declare_mqtt_validatepublishackproperties]

  **Форма вызова [`MQTT_ValidatePublishAckProperties`](../../docs/core_catalog/bindings/net.lm2#L29988):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(input_pPropertyBuilder)
  ```

  <a id="worked-capi_d0381a9f9e922e05"></a>
  **Пример на LMX · `MQTT_ValidatePublishAckProperties`**

  Вызовем `MQTT_ValidatePublishAckProperties` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_ValidatePublishAckProperties(pPropertyBuilder)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt_serializer.c:5747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5747)

  Источник: [core_mqtt_serializer.h:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3094) · [Адаптер LMX: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29981) · [core_mqtt_serializer.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3095) · [Адаптер LMX: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29981)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_d0381a9f9e922e05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3095 (coremqtt: MQTT_ValidatePublishAckProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3095) · [Адаптер LMX: net.lm2:29981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29981)

- [`net\mqtt\MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L29737)

  @[declare_mqtt_validatepublishparams]

  **Форма вызова [`MQTT_ValidatePublishParams`](../../docs/core_catalog/bindings/net.lm2#L29737):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishParams(input_pPublishInfo input_retainAvailable input_maxQos input_topicAlias input_maxPacketSize)
  ```

  **Реализация C:** [core_mqtt_serializer.c:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5687)

  Источник: [core_mqtt_serializer.h:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3078) · [Адаптер LMX: net.lm2:29724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29724) · [core_mqtt_serializer.h:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3079) · [Адаптер LMX: net.lm2:29724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29724)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b41a2e035354b90f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3079 (coremqtt: MQTT_ValidatePublishParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3079) · [Адаптер LMX: net.lm2:29724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29724)

- [`net\mqtt\MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L29895)

  @[declare_mqtt_validatepublishproperties]

  **Форма вызова [`MQTT_ValidatePublishProperties`](../../docs/core_catalog/bindings/net.lm2#L29895):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ValidatePublishProperties(input_serverTopicAliasMax input_propBuilder input_topicAlias)
  ```

  **Реализация C:** [core_mqtt_serializer.c:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5586)

  Источник: [core_mqtt_serializer.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3035) · [Адаптер LMX: net.lm2:29885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29885) · [core_mqtt_serializer.h:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3036) · [Адаптер LMX: net.lm2:29885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29885)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_3be22df7f6a27719).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3036 (coremqtt: MQTT_ValidatePublishProperties)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3036) · [Адаптер LMX: net.lm2:29885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29885)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `currentIndex` | Источник свойств и индекс чтения; Get продвигает индекс после успешного извлечения. |
| `pMessageExpiry`, `pPayloadFormat`, `pResponseTopic`, `pResponseTopicLength`, `pTopicAlias`, `pTopicAliasMax` | Выходы получают срок сообщения в секундах, признак формата, тему ответа с байтовой длиной, псевдоним темы или его максимальное значение. |
| `pPublishInfo`, `pPublishProperties`, `pRemainingLength`, `pPacketSize`, `maxPacketSize` | Сведения о публикации и свойства — вход расчёта; Remaining Length и полный размер возвращаются через указатели. maxPacketSize — предел в байтах. |

- [`net\mqtt\MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L29501)

  @[declare_mqttpropget_messageexpiryinterval]

  **Форма вызова [`MQTTPropGet_MessageExpiryInterval`](../../docs/core_catalog/bindings/net.lm2#L29501):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MessageExpiryInterval(input_pPropertyBuilder input_currentIndex input_pMessageExpiry)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-782)

  Источник: [core_mqtt_serializer.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2924) · [Адаптер LMX: net.lm2:29490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29490) · [core_mqtt_serializer.h:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2925) · [Адаптер LMX: net.lm2:29490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29490)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_6c4768da95a75b52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2925 (coremqtt: MQTTPropGet_MessageExpiryInterval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2925) · [Адаптер LMX: net.lm2:29490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29490)

- [`net\mqtt\MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L29562)

  @[declare_mqttpropget_payloadformatindicator]

  **Форма вызова [`MQTTPropGet_PayloadFormatIndicator`](../../docs/core_catalog/bindings/net.lm2#L29562):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_PayloadFormatIndicator(input_pPropertyBuilder input_currentIndex input_pPayloadFormat)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-773)

  Источник: [core_mqtt_serializer.h:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2908) · [Адаптер LMX: net.lm2:29551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29551) · [core_mqtt_serializer.h:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2909) · [Адаптер LMX: net.lm2:29551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29551)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_8b36683648f32e7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2909 (coremqtt: MQTTPropGet_PayloadFormatIndicator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2909) · [Адаптер LMX: net.lm2:29551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29551)

- [`net\mqtt\MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L29376)

  @[declare_mqttpropget_responsetopic]

  **Форма вызова [`MQTTPropGet_ResponseTopic`](../../docs/core_catalog/bindings/net.lm2#L29376):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ResponseTopic(input_pPropertyBuilder input_currentIndex input_pResponseTopic input_pResponseTopicLength)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-800)

  Источник: [core_mqtt_serializer.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2957) · [Адаптер LMX: net.lm2:29363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29363) · [core_mqtt_serializer.h:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2958) · [Адаптер LMX: net.lm2:29363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29363)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_718501402e74148a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2958 (coremqtt: MQTTPropGet_ResponseTopic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2958) · [Адаптер LMX: net.lm2:29363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29363)

- [`net\mqtt\MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L29470)

  @[declare_mqttpropget_topicalias]

  **Форма вызова [`MQTTPropGet_TopicAlias`](../../docs/core_catalog/bindings/net.lm2#L29470):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_TopicAlias(input_pPropertyBuilder input_currentIndex input_pTopicAlias)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-791)

  Источник: [core_mqtt_serializer.h:2940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2940) · [Адаптер LMX: net.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29459) · [core_mqtt_serializer.h:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2941) · [Адаптер LMX: net.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29459)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_51b14ea12f0a4d41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2941 (coremqtt: MQTTPropGet_TopicAlias)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2941) · [Адаптер LMX: net.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29459)

- [`net\mqtt\MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L29455)

  @[declare_mqttpropget_topicaliasmax]

  **Форма вызова [`MQTTPropGet_TopicAliasMax`](../../docs/core_catalog/bindings/net.lm2#L29455):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_TopicAliasMax(input_pPropertyBuilder input_currentIndex input_pTopicAliasMax)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-678)

  Источник: [core_mqtt_serializer.h:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2738) · [Адаптер LMX: net.lm2:29444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29444) · [core_mqtt_serializer.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2739) · [Адаптер LMX: net.lm2:29444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29444)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_50ab2678c1a342fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2739 (coremqtt: MQTTPropGet_TopicAliasMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2739) · [Адаптер LMX: net.lm2:29444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29444)

- [`net\mqtt\MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29660)

  @[declare_mqtt_getpublishpacketsize]

  **Форма вызова [`MQTT_GetPublishPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29660):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPublishPacketSize(input_pPublishInfo input_pPublishProperties input_pRemainingLength input_pPacketSize input_maxPacketSize)
  ```

  <a id="worked-capi_61316868c9086e7e"></a>
  **Пример на LMX · `MQTT_GetPublishPacketSize`**

  Вызовем `MQTT_GetPublishPacketSize` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_GetPublishPacketSize(pPublishInfo pPublishProperties pRemainingLength pPacketSize maxPacketSize)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt_serializer.c:3921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-3921)

  Источник: [core_mqtt_serializer.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1299) · [Адаптер LMX: net.lm2:29647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29647) · [core_mqtt_serializer.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1300) · [Адаптер LMX: net.lm2:29647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29647)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_61316868c9086e7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1300 (coremqtt: MQTT_GetPublishPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1300) · [Адаптер LMX: net.lm2:29647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29647)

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

- [`net\mqtt\MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28621)

  @[declare_mqttpropadd_contenttype]

  **Форма вызова [`MQTTPropAdd_ContentType`](../../docs/core_catalog/bindings/net.lm2#L28621):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ContentType(input_pPropertyBuilder input_contentType input_contentTypeLength input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1126)

  Источник: [core_mqtt_serializer.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2433) · [Адаптер LMX: net.lm2:28608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28608) · [core_mqtt_serializer.h:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2434) · [Адаптер LMX: net.lm2:28608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28608)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_2a3ca48202837f0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2434 (coremqtt: MQTTPropAdd_ContentType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2434) · [Адаптер LMX: net.lm2:28608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28608)

- [`net\mqtt\MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28673)

  @[declare_mqttpropadd_correlationdata]

  **Форма вызова [`MQTTPropAdd_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L28673):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_CorrelationData(input_pPropertyBuilder input_pCorrelationData input_correlationLength input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1098)

  Источник: [core_mqtt_serializer.h:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2409) · [Адаптер LMX: net.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28660) · [core_mqtt_serializer.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2410) · [Адаптер LMX: net.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28660)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_d743d891e5e74115).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2410 (coremqtt: MQTTPropAdd_CorrelationData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2410) · [Адаптер LMX: net.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28660)

- [`net\mqtt\MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28814)

  @[declare_mqttpropadd_maxpacketsize]

  **Форма вызова [`MQTTPropAdd_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L28814):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(input_pPropertyBuilder input_maxPacketSize input_pOptionalMqttPacketType)
  ```

  <a id="worked-capi_8ff26d4df14604b6"></a>
  **Пример на LMX · `MQTTPropAdd_MaxPacketSize`**

  Вызовем `MQTTPropAdd_MaxPacketSize` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTTPropAdd_MaxPacketSize(pPropertyBuilder maxPacketSize pOptionalMqttPacketType)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt_prop_serializer.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-844)

  Источник: [core_mqtt_serializer.h:2161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2161) · [Адаптер LMX: net.lm2:28803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28803) · [core_mqtt_serializer.h:2162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2162) · [Адаптер LMX: net.lm2:28803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28803)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_8ff26d4df14604b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2162 (coremqtt: MQTTPropAdd_MaxPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2162) · [Адаптер LMX: net.lm2:28803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28803)

- [`net\mqtt\MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28638)

  @[declare_mqttpropadd_reasonstring]

  **Форма вызова [`MQTTPropAdd_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L28638):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ReasonString(input_pPropertyBuilder input_pReasonString input_reasonStringLength input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-1154)

  Источник: [core_mqtt_serializer.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2457) · [Адаптер LMX: net.lm2:28625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28625) · [core_mqtt_serializer.h:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2458) · [Адаптер LMX: net.lm2:28625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28625)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a6358408d2ebaee5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2458 (coremqtt: MQTTPropAdd_ReasonString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2458) · [Адаптер LMX: net.lm2:28625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28625)

- [`net\mqtt\MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28768)

  @[declare_mqttpropadd_receivemax]

  **Форма вызова [`MQTTPropAdd_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L28768):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_ReceiveMax(input_pPropertyBuilder input_receiveMax input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-819)

  Источник: [core_mqtt_serializer.h:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2139) · [Адаптер LMX: net.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28756) · [core_mqtt_serializer.h:2140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2140) · [Адаптер LMX: net.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28756)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_2f2fc5cf39ceddfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2140 (coremqtt: MQTTPropAdd_ReceiveMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2140) · [Адаптер LMX: net.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28756)

- [`net\mqtt\MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L28705)

  @[declare_mqttpropadd_requestprobinfo]

  **Форма вызова [`MQTTPropAdd_RequestProbInfo`](../../docs/core_catalog/bindings/net.lm2#L28705):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_RequestProbInfo(input_pPropertyBuilder input_requestProblemInfo input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-898)

  Источник: [core_mqtt_serializer.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2227) · [Адаптер LMX: net.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28694) · [core_mqtt_serializer.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2228) · [Адаптер LMX: net.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28694)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b537bf9daa59358a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2228 (coremqtt: MQTTPropAdd_RequestProbInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2228) · [Адаптер LMX: net.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28694)

- [`net\mqtt\MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L28720)

  @[declare_mqttpropadd_requestrespinfo]

  **Форма вызова [`MQTTPropAdd_RequestRespInfo`](../../docs/core_catalog/bindings/net.lm2#L28720):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_RequestRespInfo(input_pPropertyBuilder input_requestResponseInfo input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-883)

  Источник: [core_mqtt_serializer.h:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2205) · [Адаптер LMX: net.lm2:28709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28709) · [core_mqtt_serializer.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2206) · [Адаптер LMX: net.lm2:28709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28709)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_0e6d8357c5b44597).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2206 (coremqtt: MQTTPropAdd_RequestRespInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2206) · [Адаптер LMX: net.lm2:28709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28709)

- [`net\mqtt\MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28736)

  @[declare_mqttpropadd_userprop]

  **Форма вызова [`MQTTPropAdd_UserProp`](../../docs/core_catalog/bindings/net.lm2#L28736):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropAdd_UserProp(input_pPropertyBuilder input_userProperty input_pOptionalMqttPacketType)
  ```

  **Реализация C:** [core_mqtt_prop_serializer.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_serializer.c&lang=ru#line-694)

  Источник: [core_mqtt_serializer.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2095) · [Адаптер LMX: net.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28725) · [core_mqtt_serializer.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2096) · [Адаптер LMX: net.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28725)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_30ec8b5e42c644d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2096 (coremqtt: MQTTPropAdd_UserProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2096) · [Адаптер LMX: net.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28725)

- [`net\mqtt\MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28328)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_CalculateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28328):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CalculateStateAck(input_packetType input_opType input_qos)
  ```

  **Реализация C:** [core_mqtt_state.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-654)

  Источник: [core_mqtt_state.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-158) · [Адаптер LMX: net.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28318) · [core_mqtt_state.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28318)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_7c8d14d19559ee84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:162 (coremqtt: MQTT_CalculateStateAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28318)

- [`net\mqtt\MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L29134)

  @[declare_mqtt_deserializeack]

  **Форма вызова [`MQTT_DeserializeAck`](../../docs/core_catalog/bindings/net.lm2#L29134):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeAck(input_pIncomingPacket input_pPacketId input_pReasonCode input_pPropBuffer input_pConnectProperties)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4747)

  Источник: [core_mqtt_serializer.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1837) · [Адаптер LMX: net.lm2:29117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29117) · [core_mqtt_serializer.h:1838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1838) · [Адаптер LMX: net.lm2:29117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29117)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9364256606c4f124).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1838 (coremqtt: MQTT_DeserializeAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1838) · [Адаптер LMX: net.lm2:29117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29117)

- [`net\mqtt\MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L29058)

  @[declare_mqtt_deserializeconnack]

  **Форма вызова [`MQTT_DeserializeConnAck`](../../docs/core_catalog/bindings/net.lm2#L29058):**

  ```lm2
  net\mqtt\coremqtt\MQTT_DeserializeConnAck(input_pIncomingPacket input_pSessionPresent input_pPropBuffer input_pConnectProperties)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4677)

  Источник: [core_mqtt_serializer.h:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1857) · [Адаптер LMX: net.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29044) · [core_mqtt_serializer.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1858) · [Адаптер LMX: net.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29044)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c2e44f110d6ae810).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1858 (coremqtt: MQTT_DeserializeConnAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1858) · [Адаптер LMX: net.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29044)

- [`net\mqtt\MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L29932)

  @[declare_mqtt_ping]

  **Форма вызова [`MQTT_Ping`](../../docs/core_catalog/bindings/net.lm2#L29932):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Ping(input_pContext)
  ```

  **Реализация C:** [core_mqtt.c:4904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4904)

  Источник: [core_mqtt.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1094) · [Адаптер LMX: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29926) · [core_mqtt.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1095) · [Адаптер LMX: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29926)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_a331a14a130a92ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1095 (coremqtt: MQTT_Ping)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1095) · [Адаптер LMX: net.lm2:29926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29926)

- [`net\mqtt\MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L28397)

  @[declare_mqtt_processincomingpackettypeandlength]

  **Форма вызова [`MQTT_ProcessIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L28397):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ProcessIncomingPacketTypeAndLength(input_pBuffer input_pIndex input_pIncomingPacket)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4953)

  Источник: [core_mqtt_serializer.h:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1948) · [Адаптер LMX: net.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28387) · [core_mqtt_serializer.h:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1949) · [Адаптер LMX: net.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28387)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_c7d4d4533a225913).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1949 (coremqtt: MQTT_ProcessIncomingPacketTypeAndLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1949) · [Адаптер LMX: net.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28387)

- [`net\mqtt\MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L28942)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_PubrelToResend`](../../docs/core_catalog/bindings/net.lm2#L28942):**

  ```lm2
  net\mqtt\coremqtt\MQTT_PubrelToResend(input_pMqttContext input_pCursor input_pState)
  ```

  **Реализация C:** [core_mqtt_state.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1084)

  Источник: [core_mqtt_state.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-208) · [Адаптер LMX: net.lm2:28932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28932) · [core_mqtt_state.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-212) · [Адаптер LMX: net.lm2:28932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28932)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_33f9218425ddcd0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:212 (coremqtt: MQTT_PubrelToResend)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-212) · [Адаптер LMX: net.lm2:28932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28932)

- [`net\mqtt\MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L28967)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_RemoveStateRecord`](../../docs/core_catalog/bindings/net.lm2#L28967):**

  ```lm2
  net\mqtt\coremqtt\MQTT_RemoveStateRecord(input_pMqttContext input_packetId)
  ```

  **Реализация C:** [core_mqtt_state.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-954)

  Источник: [core_mqtt_state.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:28959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28959) · [core_mqtt_state.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-143) · [Адаптер LMX: net.lm2:28959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28959)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_e79566c946346920).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:143 (coremqtt: MQTT_RemoveStateRecord)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-143) · [Адаптер LMX: net.lm2:28959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28959)

- [`net\mqtt\MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L29001)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_ReserveState`](../../docs/core_catalog/bindings/net.lm2#L29001):**

  ```lm2
  net\mqtt\coremqtt\MQTT_ReserveState(input_pMqttContext input_packetId input_qos)
  ```

  **Реализация C:** [core_mqtt_state.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-822)

  Источник: [core_mqtt_state.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:28991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991) · [core_mqtt_state.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:28991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_25cd881128422a01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:81 (coremqtt: MQTT_ReserveState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:28991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28991)

- [`net\mqtt\MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L29039)

  @[declare_mqtt_serializeack]

  **Форма вызова [`MQTT_SerializeAck`](../../docs/core_catalog/bindings/net.lm2#L29039):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeAck(input_pFixedBuffer input_packetType input_packetId input_pAckProperties input_pReasonCode)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4295)

  Источник: [core_mqtt_serializer.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1534) · [Адаптер LMX: net.lm2:29025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29025) · [core_mqtt_serializer.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1535) · [Адаптер LMX: net.lm2:29025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29025)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_444d9d9c84ecc699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1535 (coremqtt: MQTT_SerializeAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1535) · [Адаптер LMX: net.lm2:29025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29025)

- [`net\mqtt\MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29880)

  @[declare_mqtt_serializemqttvec]

  **Форма вызова [`MQTT_SerializeMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29880):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializeMQTTVec(input_pAllocatedMem input_pVec)
  ```

  **Реализация C:** [core_mqtt.c:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5587)

  Источник: [core_mqtt.h:1664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1664) · [Адаптер LMX: net.lm2:29871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29871) · [core_mqtt.h:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1665) · [Адаптер LMX: net.lm2:29871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29871)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_27b90dde8054491a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1665 (coremqtt: MQTT_SerializeMQTTVec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1665) · [Адаптер LMX: net.lm2:29871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29871)

- [`net\mqtt\MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L29976)

  @[declare_mqtt_serializepingreq]

  **Форма вызова [`MQTT_SerializePingreq`](../../docs/core_catalog/bindings/net.lm2#L29976):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SerializePingreq(input_pFixedBuffer)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4582)

  Источник: [core_mqtt_serializer.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1714) · [Адаптер LMX: net.lm2:29970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29970) · [core_mqtt_serializer.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1715) · [Адаптер LMX: net.lm2:29970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29970)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_0689370d10704bef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1715 (coremqtt: MQTT_SerializePingreq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1715) · [Адаптер LMX: net.lm2:29970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29970)

- [`net\mqtt\MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L29239)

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

  **Форма вызова [`MQTT_SkipNextProperty`](../../docs/core_catalog/bindings/net.lm2#L29239):**

  ```lm2
  net\mqtt\coremqtt\MQTT_SkipNextProperty(input_pPropertyBuilder input_currentIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function перемещает текущий index за свойство в текущей позиции в buffer свойств. Он проверяет свойство ID и гарантирует, что данные свойства находятся в пределах границ, но не извлекает и не возвращает значение свойства. Это полезно для перебора свойств, когда необходимо извлечь только определенные свойства.

  предупреждение: при переборе свойств с #MQTT_GetNextPropertyType вы должны вызывать эту function для любого свойства, которое вы не обрабатываете с помощью function MQTTPropGet_*.
  Без этого index не выйдет за пределы необработанного свойства, что приведет к бесконечному циклу.

  </details>

  **Реализация C:** [core_mqtt_prop_deserializer.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-448)

  Источник: [core_mqtt_serializer.h:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2545) · [Адаптер LMX: net.lm2:29227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29227) · [core_mqtt_serializer.h:2611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2611) · [Адаптер LMX: net.lm2:29227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29227)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_4d65f54fae9159ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2611 (coremqtt: MQTT_SkipNextProperty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2611) · [Адаптер LMX: net.lm2:29227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29227)

- [`net\mqtt\MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L28134)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_State_strerror`](../../docs/core_catalog/bindings/net.lm2#L28134):**

  ```lm2
  net\mqtt\coremqtt\MQTT_State_strerror(input_state)
  ```

  **Реализация C:** [core_mqtt_state.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1150)

  Источник: [core_mqtt_state.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-297) · [Адаптер LMX: net.lm2:28128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28128) · [core_mqtt_state.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:28128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28128)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_bda955c889a987e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:301 (coremqtt: MQTT_State_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:28128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28128)

- [`net\mqtt\MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L28217)

  @[declare_mqtt_status_strerror]

  **Форма вызова [`MQTT_Status_strerror`](../../docs/core_catalog/bindings/net.lm2#L28217):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Status_strerror(input_status)
  ```

  **Реализация C:** [core_mqtt.c:5467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5467)

  Источник: [core_mqtt.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1633) · [Адаптер LMX: net.lm2:28211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28211) · [core_mqtt.h:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1634) · [Адаптер LMX: net.lm2:28211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28211)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_e18f22aa6bc5b44f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1634 (coremqtt: MQTT_Status_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1634) · [Адаптер LMX: net.lm2:28211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28211)

- [`net\mqtt\MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28986)

  DOXYGEN_IGNORE Doxygen следует игнорировать это определение, эта function является частной.

  **Форма вызова [`MQTT_UpdateStateAck`](../../docs/core_catalog/bindings/net.lm2#L28986):**

  ```lm2
  net\mqtt\coremqtt\MQTT_UpdateStateAck(input_pMqttContext input_packetId input_packetType input_opType input_pNewState)
  ```

  **Реализация C:** [core_mqtt_state.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_state.c&lang=ru#line-1002)

  Источник: [core_mqtt_state.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-183) · [Адаптер LMX: net.lm2:28972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28972) · [core_mqtt_state.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-187) · [Адаптер LMX: net.lm2:28972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28972)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_636a1cb2ae4111e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_state.h:187 (coremqtt: MQTT_UpdateStateAck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_state.h&lang=ru#line-187) · [Адаптер LMX: net.lm2:28972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28972)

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

- [`net\mqtt\MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L29291)

  @[declare_mqttpropget_assignedclientid]

  **Форма вызова [`MQTTPropGet_AssignedClientId`](../../docs/core_catalog/bindings/net.lm2#L29291):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_AssignedClientId(input_pPropertyBuilder input_currentIndex input_pClientId input_pClientIdLength)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-668)

  Источник: [core_mqtt_serializer.h:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2721) · [Адаптер LMX: net.lm2:29278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29278) · [core_mqtt_serializer.h:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2722) · [Адаптер LMX: net.lm2:29278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29278)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_4df13b8cc858d3dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2722 (coremqtt: MQTTPropGet_AssignedClientId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2722) · [Адаптер LMX: net.lm2:29278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29278)

- [`net\mqtt\MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L29308)

  @[declare_mqttpropget_contenttype]

  **Форма вызова [`MQTTPropGet_ContentType`](../../docs/core_catalog/bindings/net.lm2#L29308):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ContentType(input_pPropertyBuilder input_currentIndex input_pContentType input_pContentTypeLength)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-872)

  Источник: [core_mqtt_serializer.h:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3014) · [Адаптер LMX: net.lm2:29295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29295) · [core_mqtt_serializer.h:3015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3015) · [Адаптер LMX: net.lm2:29295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29295)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_1bce9e276fbf2c61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3015 (coremqtt: MQTTPropGet_ContentType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3015) · [Адаптер LMX: net.lm2:29295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29295)

- [`net\mqtt\MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L29325)

  @[declare_mqttpropget_correlationdata]

  **Форма вызова [`MQTTPropGet_CorrelationData`](../../docs/core_catalog/bindings/net.lm2#L29325):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_CorrelationData(input_pPropertyBuilder input_currentIndex input_pCorrelationData input_pCorrelationDataLength)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-810)

  Источник: [core_mqtt_serializer.h:2975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2975) · [Адаптер LMX: net.lm2:29312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29312) · [core_mqtt_serializer.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2976) · [Адаптер LMX: net.lm2:29312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29312)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_994fcabe5bca3fc0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2976 (coremqtt: MQTTPropGet_CorrelationData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2976) · [Адаптер LMX: net.lm2:29312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29312)

- [`net\mqtt\MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29486)

  @[declare_mqttpropget_maxpacketsize]

  **Форма вызова [`MQTTPropGet_MaxPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29486):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MaxPacketSize(input_pPropertyBuilder input_currentIndex input_pMaxPacketSize)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-659)

  Источник: [core_mqtt_serializer.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2704) · [Адаптер LMX: net.lm2:29475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29475) · [core_mqtt_serializer.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2705) · [Адаптер LMX: net.lm2:29475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29475)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_313dd111494ea9cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2705 (coremqtt: MQTTPropGet_MaxPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2705) · [Адаптер LMX: net.lm2:29475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29475)

- [`net\mqtt\MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L29547)

  @[declare_mqttpropget_maxqos]

  **Форма вызова [`MQTTPropGet_MaxQos`](../../docs/core_catalog/bindings/net.lm2#L29547):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_MaxQos(input_pPropertyBuilder input_currentIndex input_pMaxQos)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-641)

  Источник: [core_mqtt_serializer.h:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2672) · [Адаптер LMX: net.lm2:29536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29536) · [core_mqtt_serializer.h:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2673) · [Адаптер LMX: net.lm2:29536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29536)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_afeb82016f0cac8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2673 (coremqtt: MQTTPropGet_MaxQos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2673) · [Адаптер LMX: net.lm2:29536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29536)

- [`net\mqtt\MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L29342)

  @[declare_mqttpropget_reasonstring]

  **Форма вызова [`MQTTPropGet_ReasonString`](../../docs/core_catalog/bindings/net.lm2#L29342):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ReasonString(input_pPropertyBuilder input_currentIndex input_pReasonString input_pReasonStringLength)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-687)

  Источник: [core_mqtt_serializer.h:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2755) · [Адаптер LMX: net.lm2:29329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29329) · [core_mqtt_serializer.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2756) · [Адаптер LMX: net.lm2:29329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29329)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_af2ceab6c9c14cd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2756 (coremqtt: MQTTPropGet_ReasonString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2756) · [Адаптер LMX: net.lm2:29329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29329)

- [`net\mqtt\MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L29425)

  @[declare_mqttpropget_receivemax]

  **Форма вызова [`MQTTPropGet_ReceiveMax`](../../docs/core_catalog/bindings/net.lm2#L29425):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ReceiveMax(input_pPropertyBuilder input_currentIndex input_pReceiveMax)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-632)

  Источник: [core_mqtt_serializer.h:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2656) · [Адаптер LMX: net.lm2:29414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29414) · [core_mqtt_serializer.h:2657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2657) · [Адаптер LMX: net.lm2:29414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29414)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_ceb36551d122890d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2657 (coremqtt: MQTTPropGet_ReceiveMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2657) · [Адаптер LMX: net.lm2:29414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29414)

- [`net\mqtt\MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L29359)

  @[declare_mqttpropget_responseinfo]

  **Форма вызова [`MQTTPropGet_ResponseInfo`](../../docs/core_catalog/bindings/net.lm2#L29359):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ResponseInfo(input_pPropertyBuilder input_currentIndex input_pResponseInfo input_pResponseInfoLength)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-733)

  Источник: [core_mqtt_serializer.h:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2837) · [Адаптер LMX: net.lm2:29346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29346) · [core_mqtt_serializer.h:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2838) · [Адаптер LMX: net.lm2:29346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29346)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_7085adc8c382cab7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2838 (coremqtt: MQTTPropGet_ResponseInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2838) · [Адаптер LMX: net.lm2:29346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29346)

- [`net\mqtt\MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L29577)

  @[declare_mqttpropget_retainavailable]

  **Форма вызова [`MQTTPropGet_RetainAvailable`](../../docs/core_catalog/bindings/net.lm2#L29577):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_RetainAvailable(input_pPropertyBuilder input_currentIndex input_pRetainAvailable)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-650)

  Источник: [core_mqtt_serializer.h:2688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2688) · [Адаптер LMX: net.lm2:29566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29566) · [core_mqtt_serializer.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2689) · [Адаптер LMX: net.lm2:29566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29566)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_4df11d3c4cb3970e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2689 (coremqtt: MQTTPropGet_RetainAvailable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2689) · [Адаптер LMX: net.lm2:29566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29566)

- [`net\mqtt\MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L29440)

  @[declare_mqttpropget_serverkeepalive]

  **Форма вызова [`MQTTPropGet_ServerKeepAlive`](../../docs/core_catalog/bindings/net.lm2#L29440):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ServerKeepAlive(input_pPropertyBuilder input_currentIndex input_pServerKeepAlive)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-724)

  Источник: [core_mqtt_serializer.h:2820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2820) · [Адаптер LMX: net.lm2:29429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29429) · [core_mqtt_serializer.h:2821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2821) · [Адаптер LMX: net.lm2:29429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29429)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_de796e6810948947).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2821 (coremqtt: MQTTPropGet_ServerKeepAlive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2821) · [Адаптер LMX: net.lm2:29429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29429)

- [`net\mqtt\MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L29393)

  @[declare_mqttpropget_serverref]

  **Форма вызова [`MQTTPropGet_ServerRef`](../../docs/core_catalog/bindings/net.lm2#L29393):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_ServerRef(input_pPropertyBuilder input_currentIndex input_pServerRef input_pServerRefLength)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-743)

  Источник: [core_mqtt_serializer.h:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2855) · [Адаптер LMX: net.lm2:29380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29380) · [core_mqtt_serializer.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2856) · [Адаптер LMX: net.lm2:29380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29380)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_fa824fe3a138a975).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2856 (coremqtt: MQTTPropGet_ServerRef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2856) · [Адаптер LMX: net.lm2:29380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29380)

- [`net\mqtt\MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L29592)

  @[declare_mqttpropget_sharedsubavailable]

  **Форма вызова [`MQTTPropGet_SharedSubAvailable`](../../docs/core_catalog/bindings/net.lm2#L29592):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SharedSubAvailable(input_pPropertyBuilder input_currentIndex input_pSharedSubAvailable)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-715)

  Источник: [core_mqtt_serializer.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2804) · [Адаптер LMX: net.lm2:29581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29581) · [core_mqtt_serializer.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2805) · [Адаптер LMX: net.lm2:29581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29581)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_223da0a4e30d4087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2805 (coremqtt: MQTTPropGet_SharedSubAvailable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2805) · [Адаптер LMX: net.lm2:29581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29581)

- [`net\mqtt\MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L29607)

  @[declare_mqttpropget_subsidavailable]

  **Форма вызова [`MQTTPropGet_SubsIdAvailable`](../../docs/core_catalog/bindings/net.lm2#L29607):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_SubsIdAvailable(input_pPropertyBuilder input_currentIndex input_pSubsIdAvailable)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-706)

  Источник: [core_mqtt_serializer.h:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2788) · [Адаптер LMX: net.lm2:29596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29596) · [core_mqtt_serializer.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2789) · [Адаптер LMX: net.lm2:29596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29596)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_aa57318c129bd9f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2789 (coremqtt: MQTTPropGet_SubsIdAvailable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2789) · [Адаптер LMX: net.lm2:29596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29596)

- [`net\mqtt\MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L29409)

  @[declare_mqttpropget_userprop]

  **Форма вызова [`MQTTPropGet_UserProp`](../../docs/core_catalog/bindings/net.lm2#L29409):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_UserProp(input_pPropertyBuilder input_currentIndex input_pUserProperty)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-566)

  Источник: [core_mqtt_serializer.h:2624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2624) · [Адаптер LMX: net.lm2:29398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29398) · [core_mqtt_serializer.h:2625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2625) · [Адаптер LMX: net.lm2:29398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29398)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_49382cee898c331d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2625 (coremqtt: MQTTPropGet_UserProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2625) · [Адаптер LMX: net.lm2:29398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29398)

- [`net\mqtt\MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L29622)

  @[declare_mqttpropget_wildcardid]

  **Форма вызова [`MQTTPropGet_WildcardId`](../../docs/core_catalog/bindings/net.lm2#L29622):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropGet_WildcardId(input_pPropertyBuilder input_currentIndex input_pWildcardAvailable)
  ```

  **Реализация C:** [core_mqtt_prop_deserializer.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-697)

  Источник: [core_mqtt_serializer.h:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2772) · [Адаптер LMX: net.lm2:29611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29611) · [core_mqtt_serializer.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2773) · [Адаптер LMX: net.lm2:29611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29611)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_7bce458e30f97dc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2773 (coremqtt: MQTTPropGet_WildcardId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2773) · [Адаптер LMX: net.lm2:29611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29611)

- [`net\mqtt\MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29853)

  @[declare_mqtt_getackpacketsize]

  **Форма вызова [`MQTT_GetAckPacketSize`](../../docs/core_catalog/bindings/net.lm2#L29853):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetAckPacketSize(input_pRemainingLength input_pPacketSize input_maxPacketSize input_ackPropertyLength)
  ```

  **Реализация C:** [core_mqtt_serializer.c:5808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5808)

  Источник: [core_mqtt_serializer.h:3147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3147) · [Адаптер LMX: net.lm2:29842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29842) · [core_mqtt_serializer.h:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3148) · [Адаптер LMX: net.lm2:29842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29842)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9a52b004f97be573).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:3148 (coremqtt: MQTT_GetAckPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-3148) · [Адаптер LMX: net.lm2:29842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29842)

- [`net\mqtt\MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29837)

  @[declare_mqtt_getbytesinmqttvec]

  **Форма вызова [`MQTT_GetBytesInMQTTVec`](../../docs/core_catalog/bindings/net.lm2#L29837):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetBytesInMQTTVec(input_pVec input_pOutput)
  ```

  **Реализация C:** [core_mqtt.c:5551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5551)

  Источник: [core_mqtt.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1650) · [Адаптер LMX: net.lm2:29827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29827) · [core_mqtt.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1651) · [Адаптер LMX: net.lm2:29827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29827)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_268ae07e5f160dd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1651 (coremqtt: MQTT_GetBytesInMQTTVec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1651) · [Адаптер LMX: net.lm2:29827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29827)

- [`net\mqtt\MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L28357)

  @[declare_mqtt_getincomingpackettypeandlength]

  **Форма вызова [`MQTT_GetIncomingPacketTypeAndLength`](../../docs/core_catalog/bindings/net.lm2#L28357):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetIncomingPacketTypeAndLength(input_readFunc input_pNetworkContext input_pIncomingPacket)
  ```

  **Реализация C:** [core_mqtt_serializer.c:4859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4859)

  Источник: [core_mqtt_serializer.h:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1924) · [Адаптер LMX: net.lm2:28346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28346) · [core_mqtt_serializer.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1925) · [Адаптер LMX: net.lm2:28346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28346)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_507192d317d912c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1925 (coremqtt: MQTT_GetIncomingPacketTypeAndLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1925) · [Адаптер LMX: net.lm2:28346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28346)

- [`net\mqtt\MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L29168)

  Получите type свойства по текущему index в конструкторе свойств.

  **Результат:** #MQTTSuccess, если type свойства получен и действителен;
  #MQTTBadParameter, если переданы недопустимые parameter, index выходит за пределы или type свойства не распознан.

  **Форма вызова [`MQTT_GetNextPropertyType`](../../docs/core_catalog/bindings/net.lm2#L29168):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetNextPropertyType(input_pPropertyBuilder input_currentIndex input_property)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function извлекает byte идентификатора свойства по указанному index и проверяет, что это распознанный type свойства MQTT v5. index не увеличивается с помощью этой function — используйте соответствующую function MQTTPropGet_* для получения значения свойства и продвижения index.

  предупреждение: при переборе свойств в цикле каждое свойство, возвращаемое этой function, должно быть использовано путем вызова соответствующей function MQTTPropGet_* или #MQTT_SkipNextProperty. Если этого не сделать, index останется неизменным, что приведет к бесконечному циклу.

  </details>

  **Реализация C:** [core_mqtt_prop_deserializer.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_prop_deserializer.c&lang=ru#line-386)

  Источник: [core_mqtt_serializer.h:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2520) · [Адаптер LMX: net.lm2:29156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29156) · [core_mqtt_serializer.h:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2541) · [Адаптер LMX: net.lm2:29156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29156)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_b1fbea9814f0582d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:2541 (coremqtt: MQTT_GetNextPropertyType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-2541) · [Адаптер LMX: net.lm2:29156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29156)

- [`net\mqtt\MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L29954)

  @[declare_mqtt_getpacketid]

  **Форма вызова [`MQTT_GetPacketId`](../../docs/core_catalog/bindings/net.lm2#L29954):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPacketId(input_pContext)
  ```

  **Реализация C:** [core_mqtt.c:5193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5193)

  Источник: [core_mqtt.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1379) · [Адаптер LMX: net.lm2:29948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29948) · [core_mqtt.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1380) · [Адаптер LMX: net.lm2:29948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29948)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_587391547ed397fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1380 (coremqtt: MQTT_GetPacketId)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1380) · [Адаптер LMX: net.lm2:29948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29948)

- [`net\mqtt\MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L30026)

  Получите удобочитаемое строковое представление type packet MQTT.

  **Результат:** pointer на константную string, содержащую имя type packet.
  Возвращает "UNKNOWN", если type packet не распознан.

  **Пример из документации:**

  ```c
  uint8_t packetType = MQTT_PACKET_TYPE_PUBLISH;
  const char * packetName = MQTT_GetPacketTypeString( packetType );
  printf( "Received packet: %s\n", packetName ); // Prints "Received packet: PUBLISH"
  ```

  **Форма вызова [`MQTT_GetPacketTypeString`](../../docs/core_catalog/bindings/net.lm2#L30026):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPacketTypeString(input_packetType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function преобразует byte type packet MQTT в соответствующее строковое представление для целей отладки и регистрации.

  Примечание. Возвращаемая string распределяется статически и не должна освобождаться.
  Примечание. Для packet PUBLISH function маскирует младшие bit 4 (flag) и возвращает "PUBLISH" независимо от значений flag QoS, DUP или RETAIN.

  Пример

  </details>

  **Реализация C:** [core_mqtt.c:5610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5610)

  Источник: [core_mqtt.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1669) · [Адаптер LMX: net.lm2:30018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30018) · [core_mqtt.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1691) · [Адаптер LMX: net.lm2:30018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30018)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_7f8485c0a53372a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1691 (coremqtt: MQTT_GetPacketTypeString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1691) · [Адаптер LMX: net.lm2:30018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30018)

- [`net\mqtt\MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L30013)

  @[declare_mqtt_getpingreqpacketsize]

  **Форма вызова [`MQTT_GetPingreqPacketSize`](../../docs/core_catalog/bindings/net.lm2#L30013):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(input_pPacketSize)
  ```

  <a id="worked-capi_f145150c079a04d4"></a>
  **Пример на LMX · `MQTT_GetPingreqPacketSize`**

  Вызовем `MQTT_GetPingreqPacketSize` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_GetPingreqPacketSize(pPacketSize)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt_serializer.c:4562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-4562)

  Источник: [core_mqtt_serializer.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1672) · [Адаптер LMX: net.lm2:30007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30007) · [core_mqtt_serializer.h:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1673) · [Адаптер LMX: net.lm2:30007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30007)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_f145150c079a04d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1673 (coremqtt: MQTT_GetPingreqPacketSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1673) · [Адаптер LMX: net.lm2:30007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-30007)

- [`net\mqtt\MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L29075)

  @[declare_mqtt_getsubackstatuscodes]

  **Форма вызова [`MQTT_GetSubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L29075):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetSubAckStatusCodes(input_pSubackPacket input_pPayloadStart input_pPayloadSize)
  ```

  **Реализация C:** [core_mqtt.c:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5301)

  Источник: [core_mqtt.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1544) · [Адаптер LMX: net.lm2:29063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29063) · [core_mqtt.h:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1545) · [Адаптер LMX: net.lm2:29063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29063)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_3871823bbc064420).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1545 (coremqtt: MQTT_GetSubAckStatusCodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1545) · [Адаптер LMX: net.lm2:29063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29063)

- [`net\mqtt\MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L29091)

  @[declare_mqtt_getunsubackstatuscodes]

  **Форма вызова [`MQTT_GetUnsubAckStatusCodes`](../../docs/core_catalog/bindings/net.lm2#L29091):**

  ```lm2
  net\mqtt\coremqtt\MQTT_GetUnsubAckStatusCodes(input_pUnsubackPacket input_pPayloadStart input_pPayloadSize)
  ```

  **Реализация C:** [core_mqtt.c:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-5392)

  Источник: [core_mqtt.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1620) · [Адаптер LMX: net.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29079) · [core_mqtt.h:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1621) · [Адаптер LMX: net.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_f53d371c4c9ebf5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1621 (coremqtt: MQTT_GetUnsubAckStatusCodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1621) · [Адаптер LMX: net.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-29079)

<a id="example-capi_587391547ed397fb"></a>
#### Пример на LMX · `MQTT_GetPacketId`

В новой сессии MQTT следующий номер пакета равен 1. Запросим номер для отправки сообщения.

```lm2
PacketNumber:
    @net\mqtt\coremqtt\MQTTContext_t: session
    return: uint16_t
    run:
        return: net\mqtt\coremqtt\MQTT_GetPacketId(session)
```

Метод возвращает 1 и продвигает счётчик сессии. Второй вызов на том же объекте даст 2.

[`MQTT_GetPacketId`](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_587391547ed397fb) · [Исходные данные](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2#L58) · [Проверка вызова](../../docs/core_catalog/bindings/control_extra_coremqtt.help.lm2#L79)

**Практические примеры**

- [Проверить фильтры подписки MQTT](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#scenario-more_systems_mqtt_topic_filter)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `pPropertyBuilder`, `buffer`, `length` | Конструктор использует переданный буфер свойств ёмкостью length байтов. |
| `pContext`, `pTransportInterface`, `getTimeFunction`, `userCallback`, `pNetworkBuffer` | Инициализируемый контекст получает транспорт send/recv, часы в миллисекундах, обработчик событий и рабочий сетевой буфер. |
| `storeFunction`, `retrieveFunction`, `clearFunction` | Обработчики сохраняют, извлекают и удаляют пакеты, ожидающие повторной передачи. |
| `pOutgoingPublishRecords`, `outgoingPublishCount`, `pIncomingPublishRecords`, `incomingPublishCount`, `pAckPropsBuf`, `ackPropsBufLength` | Массивы записей QoS и их ёмкости в элементах хранят исходящие/входящие публикации; pAckPropsBuf — буфер свойств ACK ёмкостью ackPropsBufLength байтов. |

- [`net\mqtt\MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L28751)

  @[declare_mqttpropertybuilder_init]

  **Форма вызова [`MQTTPropertyBuilder_Init`](../../docs/core_catalog/bindings/net.lm2#L28751):**

  ```lm2
  net\mqtt\coremqtt\MQTTPropertyBuilder_Init(input_pPropertyBuilder input_buffer input_length)
  ```

  <a id="worked-capi_496dc9102fa575a2"></a>
  **Пример на LMX · `MQTTPropertyBuilder_Init`**

  Вызовем `MQTTPropertyBuilder_Init` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTTPropertyBuilder_Init(pPropertyBuilder buffer length)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt_serializer.c:5044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt_serializer.c&lang=ru#line-5044)

  Источник: [core_mqtt_serializer.h:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1996) · [Адаптер LMX: net.lm2:28741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28741) · [core_mqtt_serializer.h:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1997) · [Адаптер LMX: net.lm2:28741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28741)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_496dc9102fa575a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt_serializer.h:1997 (coremqtt: MQTTPropertyBuilder_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt_serializer.h&lang=ru#line-1997) · [Адаптер LMX: net.lm2:28741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28741)

- [`net\mqtt\MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L28569)

  @[declare_mqtt_init]

  **Форма вызова [`MQTT_Init`](../../docs/core_catalog/bindings/net.lm2#L28569):**

  ```lm2
  net\mqtt\coremqtt\MQTT_Init(input_pContext input_pTransportInterface input_getTimeFunction input_userCallback input_pNetworkBuffer)
  ```

  **Реализация C:** [core_mqtt.c:4179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4179)

  Источник: [core_mqtt.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-532) · [Адаптер LMX: net.lm2:28550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28550) · [core_mqtt.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-533) · [Адаптер LMX: net.lm2:28550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28550)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_9490d2c3e51fdb36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:533 (coremqtt: MQTT_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-533) · [Адаптер LMX: net.lm2:28550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28550)

- [`net\mqtt\MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L28429)

  @[declare_mqtt_initretransmits]

  **Форма вызова [`MQTT_InitRetransmits`](../../docs/core_catalog/bindings/net.lm2#L28429):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitRetransmits(input_pContext input_storeFunction input_retrieveFunction input_clearFunction)
  ```

  **Реализация C:** [core_mqtt.c:4313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4313)

  Источник: [core_mqtt.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-718) · [Адаптер LMX: net.lm2:28415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28415) · [core_mqtt.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-719) · [Адаптер LMX: net.lm2:28415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28415)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_415dc71e34f909ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:719 (coremqtt: MQTT_InitRetransmits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-719) · [Адаптер LMX: net.lm2:28415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28415)

- [`net\mqtt\MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L28457)

  @[declare_mqtt_initstatefulqos]

  **Форма вызова [`MQTT_InitStatefulQoS`](../../docs/core_catalog/bindings/net.lm2#L28457):**

  ```lm2
  net\mqtt\coremqtt\MQTT_InitStatefulQoS(input_pContext input_pOutgoingPublishRecords input_outgoingPublishCount input_pIncomingPublishRecords input_incomingPublishCount input_pAckPropsBuf input_ackPropsBufLength)
  ```

  **Реализация C:** [core_mqtt.c:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4242)

  Источник: [core_mqtt.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-619) · [Адаптер LMX: net.lm2:28434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28434) · [core_mqtt.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-620) · [Адаптер LMX: net.lm2:28434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28434)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_0121c0739081b371).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:620 (coremqtt: MQTT_InitStatefulQoS)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-620) · [Адаптер LMX: net.lm2:28434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28434)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`pContext` и `packetId` выбирают ожидающую подтверждения публикацию QoS > 0. CancelCallback снимает её callback с ожидания; уже отправленную публикацию он не отменяет.

- [`net\mqtt\MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L28955)

  @[declare_mqtt_cancelcallback]

  **Форма вызова [`MQTT_CancelCallback`](../../docs/core_catalog/bindings/net.lm2#L28955):**

  ```lm2
  net\mqtt\coremqtt\MQTT_CancelCallback(input_pContext input_packetId)
  ```

  <a id="worked-capi_199a2d89cd1ea87e"></a>
  **Пример на LMX · `MQTT_CancelCallback`**

  Вызовем `MQTT_CancelCallback` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  net\mqtt\coremqtt\MQTTStatus_t: observed := net\mqtt\coremqtt\MQTT_CancelCallback(pContext packetId)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [core_mqtt.c:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Fcore_mqtt.c&lang=ru#line-4353)

  Источник: [core_mqtt.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1076) · [Адаптер LMX: net.lm2:28947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947) · [core_mqtt.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1077) · [Адаптер LMX: net.lm2:28947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#method-capi_199a2d89cd1ea87e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MQTT](https://ru.wikipedia.org/wiki/MQTT) · [Исходник C: core_mqtt.h:1077 (coremqtt: MQTT_CancelCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcoremqtt%2Fsource%2Finclude%2Fcore_mqtt.h&lang=ru#line-1077) · [Адаптер LMX: net.lm2:28947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-28947)

[Все группы операторов](../operators.ru.md)
