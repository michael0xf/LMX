# Обмен данными по CAN

Обмен данными по CAN — библиотека libcanard.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `net.can`.

CAN передаёт короткие кадры с идентификаторами. Сначала настраивают транспорт и адресацию, затем помещают исходящие данные в очередь и обрабатывают принятые кадры. Контрольная сумма и идентификатор типа связывают кадры с форматом сообщения.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libcanard | [Справка](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L1087) | Транспорт Cyphal/CAN и версионированные типы данных с явными подписками, временем жизни передач и аллокаторами. |

## Содержание

- [Кадры и передача](#purpose-frames)
- [Фильтры и адресация](#purpose-filters)
- [Каналы и параметры](#purpose-connection)

<a id="purpose-frames"></a>
## Кадры и передача

Кадры поступают в очередь отправки или обработку приёма с идентификатором и полезными байтами.

`self` — Canard instance. `timestamp` — монотонное время приёма в микросекундах; `iface_index` выбирает интерфейс. `extended_can_id` содержит 29-битный CAN ID, `can_data` — payload кадра.

- [`net.can\canard_ingest_frame`](../../docs/core_catalog/bindings/net.lm2#L1617)

  True, если обработка прошла успешно, и false, если какой-либо из argument недействителен. О других сбоях сообщают счетчики. Эту function не следует вызывать из callback. callback подписки могут выполняться синхронно до возврата этой function. lifetime can_data может закончиться после возврата этой function. Доминирующими затратами в устойчивом состоянии являются поиск по подписке/сеансу во время регистрации; memory RX выделяется только тогда, когда требуется новое состояние, а владение payload нескольких frame передается через источник.

  **Форма вызова [`canard_ingest_frame`](../../docs/core_catalog/bindings/net.lm2#L1617):**

  ```lm2
  net.can\libcanard\canard_ingest_frame(input_self input_timestamp input_iface_index input_extended_can_id input_can_data)
  ```

  <a id="worked-capi_458b5233f44f5823"></a>
  **Пример на LMX · `canard_ingest_frame`**

  Сохраним ответ `canard_ingest_frame` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool net.can\libcanard\canard_ingest_frame(self timestamp iface_index extended_can_id can_data)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [canard.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-2071)

  Источник: [canard.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-422) · [LMX adapter: net.lm2:1599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1599) · [canard.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-429) · [LMX adapter: net.lm2:1599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1599)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_458b5233f44f5823).

  <a id="reading-method-capi_458b5233f44f5823"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

<a id="purpose-filters"></a>
## Фильтры и адресация

Фильтр выбирает принимаемые идентификаторы; адресация связывает кадры с узлами и видами сообщений.

`self` выбирает Canard instance; `node_id` задаёт локальный node ID по правилам используемой версии протокола.

- [`net.can\canard_set_node_id`](../../docs/core_catalog/bindings/net.lm2#L1756)

  Его можно вызвать после инициализации, чтобы вручную назначить нужный узел — ID. Это не отключает мониторинг занятости/столкновений; назначенный ID будет изменен, если будет обнаружено столкновение. Начатые многокадровые продолжения TX отменяются, а реконфигурация фильтра запланирована на следующий canard_poll(). Анонимный узел ID не разрешен. Ноль подходит только в том случае, если не требуется совместимость с устаревшим протоколом. Возвращает false, если какой-либо из argument недействителен.

  **Форма вызова [`canard_set_node_id`](../../docs/core_catalog/bindings/net.lm2#L1756):**

  ```lm2
  net.can\libcanard\canard_set_node_id(input_self input_node_id)
  ```

  <a id="worked-capi_746362f4d7058aec"></a>
  **Пример на LMX · `canard_set_node_id`**

  Сохраним ответ `canard_set_node_id` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool net.can\libcanard\canard_set_node_id(self node_id)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [canard.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-2010)

  Источник: [canard.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-404) · [LMX adapter: net.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1744) · [canard.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-409) · [LMX adapter: net.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1744)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_746362f4d7058aec).

  <a id="reading-method-capi_746362f4d7058aec"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

<a id="purpose-connection"></a>
## Каналы и параметры

Параметры транспорта задают размеры, идентификаторы и рабочие ограничения канала.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`self` — Canard instance, ресурсы которого освобождаются через установленный memory interface.

- [`net.can\canard_destroy`](../../docs/core_catalog/bindings/net.lm2#L1199)

  Приложение должно уничтожить все подписки, прежде чем вызывать это (это утверждается). Приложение также должно освободить все сохраненные представления frame TX, прежде чем вызывать это. queue TX будет очищена автоматически, если она не пуста.

  **Форма вызова [`canard_destroy`](../../docs/core_catalog/bindings/net.lm2#L1199):**

  ```lm2
  net.can\libcanard\canard_destroy(input_self)
  ```

  <a id="worked-capi_6517eaa0e95eb228"></a>
  **Пример на LMX · `canard_destroy`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net.can\libcanard\canard_destroy(self)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `canard_destroy`.

  **Реализация C:** [canard.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1994)

  Источник: [canard.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-399) · [LMX adapter: net.lm2:1191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1191) · [canard.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-402) · [LMX adapter: net.lm2:1191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1191)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_6517eaa0e95eb228).

  <a id="reading-method-capi_6517eaa0e95eb228"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `self`, `subscription`, `vtable`, `user_context`, `obj` | Self хранит состояние Canard; subscription — объект подписки с callbacks из vtable. User_context сопровождает отправляемую передачу. Obj — участок с изменяемым счётчиком ссылок. |
| `deadline`, `transfer_id_timeout` | Deadline — предельное время отправки, transfer_id_timeout — интервал различения transfer ID; оба используют микросекунды. |
| `tx_ready_iface_bitmap`, `iface_bitmap` | Битовые маски интерфейсов: tx_ready_iface_bitmap сообщает готовность передачи, iface_bitmap выбирает интерфейсы публикации. |
| `kind`, `port_id`, `subject_id`, `service_id`, `server_node_id`, `client_node_id`, `priority`, `transfer_id` | Kind и port_id выбирают подписку; subject/service ID — порт сообщения/службы, node ID — получателя запроса/ответа. Priority и transfer_id относятся к отправляемой передаче. |
| `payload`, `extent` | Payload — цепочка отправляемых байтов. Extent ограничивает объём payload, сохраняемый при приёме, в байтах. |
| `data_type_signature`, `data_type_id`, `crc_seed` | Для UAVCAN v0 data_type_id выбирает тип сообщения/службы; data_type_signature преобразуется в crc_seed для проверки передачи. |

- [`net.can\canard_find_subscription`](../../docs/core_catalog/bindings/net.lm2#L1789)

  Возвращает установленную подписку, если она найдена, в противном случае NULL. Недопустимые значения типа также возвращают NULL. Сложность — это время регистрации в наборе подписок запрошенного типа.

  **Форма вызова [`canard_find_subscription`](../../docs/core_catalog/bindings/net.lm2#L1789):**

  ```lm2
  net.can\libcanard\canard_find_subscription(input_self input_kind input_port_id)
  ```

  **Реализация C:** [canard.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1843)

  Источник: [canard.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-540) · [LMX adapter: net.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1776) · [canard.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-542) · [LMX adapter: net.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1776)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_73fbbec55f05cc4f).

  <a id="reading-method-capi_73fbbec55f05cc4f"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_pending_ifaces`](../../docs/core_catalog/bindings/net.lm2#L1234)

  Возвращает растровое изображение интерфейсов, ожидающих передачи. Это полезно для мультиплексирования IO.

  **Форма вызова [`canard_pending_ifaces`](../../docs/core_catalog/bindings/net.lm2#L1234):**

  ```lm2
  net.can\libcanard\canard_pending_ifaces(input_self)
  ```

  **Реализация C:** [canard.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-870)

  Источник: [canard.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-419) · [LMX adapter: net.lm2:1227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1227) · [canard.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-420) · [LMX adapter: net.lm2:1227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1227)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_f2b5fba630c4bf1f).

  <a id="reading-method-capi_f2b5fba630c4bf1f"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_poll`](../../docs/core_catalog/bindings/net.lm2#L1771)

  Это необходимо периодически вызывать, чтобы обеспечить живость. function должна вызываться как можно скорее, как только любой из интерфейсов, для которых имеются ожидающие исходящие передачи, станет доступным для записи, и не реже, чем раз в несколько миллисекунд. Частота вызовов определяет разрешение обработки крайнего срока. Работа пропорциональна истекшей/ожидающей работе TX; грязные фильтры RX могут привести к увеличению единовременной платы в зависимости от подписки. Здесь также предпринимаются попытки отложенной реконфигурации аппаратного фильтра.

  **Форма вызова [`canard_poll`](../../docs/core_catalog/bindings/net.lm2#L1771):**

  ```lm2
  net.can\libcanard\canard_poll(input_self input_tx_ready_iface_bitmap)
  ```

  **Реализация C:** [canard.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-2023)

  Источник: [canard.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-411) · [LMX adapter: net.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1760) · [canard.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-417) · [LMX adapter: net.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1760)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_0fa886432a59bebe).

  <a id="reading-method-capi_0fa886432a59bebe"></a>

  [По теме: Как event loop и asynchronous I/O позволяют продолжать работу](../read.html?doc=html/reading/events-async.ru.md&lang=ru)

- [`net.can\canard_publish_13b`](../../docs/core_catalog/bindings/net.lm2#L1649)

  **Форма вызова [`canard_publish_13b`](../../docs/core_catalog/bindings/net.lm2#L1649):**

  ```lm2
  net.can\libcanard\canard_publish_13b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-916)

  Источник: [canard.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-465) · [LMX adapter: net.lm2:1622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1622)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_8a00fee45bf17b3d).

  <a id="reading-method-capi_8a00fee45bf17b3d"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_publish_16b`](../../docs/core_catalog/bindings/net.lm2#L1673)

  Поставьте в очередь передачу сообщений на указанных интерфейсах. Используйте CANARD_IFACE_BITMAP_ALL для отправки на все интерфейсы. Bitmap объединяется побитовой операцией AND с доступными интерфейсами узла, установленными в init; передача, нацеленная на отсутствие доступного интерфейса, нигде не ставится в очередь, и возвращается false. Порядок сообщений, наблюдаемый на шине, гарантируется для каждого субъекта до тех пор, пока приоритет более поздних сообщений не выше (в численном отношении не ниже), чем у более ранних сообщений. context передается в function vtable tx().

  **Форма вызова [`canard_publish_16b`](../../docs/core_catalog/bindings/net.lm2#L1673):**

  ```lm2
  net.can\libcanard\canard_publish_16b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Стоимость примерно линейна в зависимости от количества отправленных frame банки плюс индексация queue во время регистрации.
  Использование memory составляет один object передачи TX плюс один общий object frame TX на каждый выпущенный frame банки.

  Возвращает true в случае успеха; false при недопустимых argument, исчерпании queue OOM, TX  или отсутствии доступного интерфейса.
  См. err.oom и err.tx_capacity для OOM/сбоев емкости; падение, поскольку ни один запрошенный интерфейс не доступен, не увеличивает счетчик.

  </details>

  **Реализация C:** [canard.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-881)

  Источник: [canard.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-444) · [LMX adapter: net.lm2:1622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1622) · [canard.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-457) · [LMX adapter: net.lm2:1622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1622)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_e58831eb81f471a7).

  <a id="reading-method-capi_e58831eb81f471a7"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_refcount_dec`](../../docs/core_catalog/bindings/net.lm2#L1464)

  Выпустите frame TX, сохраненный ранее. self должен владеть базовым ресурсом tx_frame. Это не применимо к представлениям payload RX.

  **Форма вызова [`canard_refcount_dec`](../../docs/core_catalog/bindings/net.lm2#L1464):**

  ```lm2
  net.can\libcanard\canard_refcount_dec(input_self input_obj)
  ```

  <a id="worked-capi_e3ddba7cf40ddc84"></a>
  **Пример на LMX · `canard_refcount_dec`**

  Посчитаем вызовы `canard_refcount_dec` при обработке очередного элемента.

  ```lm2
  if: hasItem
      net.can\libcanard\canard_refcount_dec(self obj)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [canard.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-388)

  Источник: [canard.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-440) · [LMX adapter: net.lm2:1455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1455) · [canard.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-442) · [LMX adapter: net.lm2:1455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1455)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_e3ddba7cf40ddc84).

  <a id="reading-method-capi_e3ddba7cf40ddc84"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_refcount_inc`](../../docs/core_catalog/bindings/net.lm2#L1211)

  Сохраните представление frame TX, полученное из tx(), чтобы оно могло пережить callback и запись в queue TX. Сохраненное представление должно быть освобождено до вызова canard_destroy() на instance-владельце. Это не применимо к представлениям payload RX.

  **Форма вызова [`canard_refcount_inc`](../../docs/core_catalog/bindings/net.lm2#L1211):**

  ```lm2
  net.can\libcanard\canard_refcount_inc(input_obj)
  ```

  **Реализация C:** [canard.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-379)

  Источник: [canard.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-435) · [LMX adapter: net.lm2:1204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1204) · [canard.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-438) · [LMX adapter: net.lm2:1204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1204)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_e575c723ba17d47c).

  <a id="reading-method-capi_e575c723ba17d47c"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_request`](../../docs/core_catalog/bindings/net.lm2#L1527)

  Поставить запрос на обслуживание на всех ifaces; другая семантика, режимы сбоя и модель memory соответствуют canard_publish().

  **Форма вызова [`canard_request`](../../docs/core_catalog/bindings/net.lm2#L1527):**

  ```lm2
  net.can\libcanard\canard_request(input_self input_deadline input_priority input_service_id input_server_node_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-960)

  Источник: [canard.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-474) · [LMX adapter: net.lm2:1500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1500) · [canard.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-475) · [LMX adapter: net.lm2:1500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1500)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_f80451e2c334d396).

  <a id="reading-method-capi_f80451e2c334d396"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_respond`](../../docs/core_catalog/bindings/net.lm2#L1496)

  Поставить в очередь ответ службы на всех ifaces; другая семантика, режимы сбоя и модель memory соответствуют canard_publish().

  **Форма вызова [`canard_respond`](../../docs/core_catalog/bindings/net.lm2#L1496):**

  ```lm2
  net.can\libcanard\canard_respond(input_self input_deadline input_priority input_service_id input_client_node_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-973)

  Источник: [canard.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-484) · [LMX adapter: net.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1469) · [canard.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-485) · [LMX adapter: net.lm2:1469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1469)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_ad6fb6be0c2e7b5c).

  <a id="reading-method-capi_ad6fb6be0c2e7b5c"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_subscribe_13b`](../../docs/core_catalog/bindings/net.lm2#L1317)

  **Форма вызова [`canard_subscribe_13b`](../../docs/core_catalog/bindings/net.lm2#L1317):**

  ```lm2
  net.can\libcanard\canard_subscribe_13b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
  ```

  **Реализация C:** [canard.c:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1801)

  Источник: [canard.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-510) · [LMX adapter: net.lm2:1296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1296)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_429562ab10d6ee24).

  <a id="reading-method-capi_429562ab10d6ee24"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_subscribe_16b`](../../docs/core_catalog/bindings/net.lm2#L1336)

  Зарегистрируйте новую подписку на тему с 13-bit или 16-bit ID. На каждую тему может быть не более одной подписки — ID под каждый размер ID; Идентификаторы разных размеров не конфликтуют. instance подписки нельзя перемещать во время использования.

  **Форма вызова [`canard_subscribe_16b`](../../docs/core_catalog/bindings/net.lm2#L1336):**

  ```lm2
  net.can\libcanard\canard_subscribe_16b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экстент определяет максимальный размер сообщения, которое может быть получено от субъекта; более длинные сообщения будут усекаться в соответствии с неявным правилом усечения (см. Спецификацию).
  Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию.

  Возвращает переданную подписку в случае успеха, действующую подписку, если уже существует подписка на тот же предмет, или NULL, если какой-либо из argument недействителен. Забивает пройденную подписку при сбое.

  </details>

  **Реализация C:** [canard.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1790)

  Источник: [canard.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-494) · [LMX adapter: net.lm2:1296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1296) · [canard.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-504) · [LMX adapter: net.lm2:1296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1296)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_9818ddd012a577a6).

  <a id="reading-method-capi_9818ddd012a577a6"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1292)

  Одноадресные передачи в Cyphal/can v1.1 должны моделироваться как запросы к сервису-ID 511,  с array элементов 128 счетчиков передачи-ID, по одному на каждый удаленный компьютер. Для удовлетворения требований дедупликации требуется некоторый большой ненулевой timeout передачи-ID. Это выходит за рамки данной библиотеки, поэтому здесь не реализовано. Для каждой услуги может быть не более одной подписки по запросу — ID. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

  **Форма вызова [`canard_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1292):**

  ```lm2
  net.can\libcanard\canard_subscribe_request(input_self input_subscription input_service_id input_extent input_transfer_id_timeout input_vtable)
  ```

  **Реализация C:** [canard.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1819)

  Источник: [canard.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-517) · [LMX adapter: net.lm2:1267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1267) · [canard.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-523) · [LMX adapter: net.lm2:1267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1267)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_33b0b9606b7943bd).

  <a id="reading-method-capi_33b0b9606b7943bd"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1392)

  На каждую услугу может быть не более одной подписки на ответ — ID. Передачи ответов обязательно имеют нулевое timeout передачи — ID: https://github.com/OpenCyphal/libcanard/issues/247. Обновления подписки записываются во время журнала; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

  **Форма вызова [`canard_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1392):**

  ```lm2
  net.can\libcanard\canard_subscribe_response(input_self input_subscription input_service_id input_extent input_vtable)
  ```

  **Реализация C:** [canard.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1832)

  Источник: [canard.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-530) · [LMX adapter: net.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1371) · [canard.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-534) · [LMX adapter: net.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1371)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_9b821bbc59d88c26).

  <a id="reading-method-capi_9b821bbc59d88c26"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L1262)

  Это можно использовать для отмены всех видов подписок, в т.ч. v0. Сложность зависит от времени регистрации в наборе подписок плюс линейно от количества принадлежащих ему удаленных сеансов.

  **Форма вызова [`canard_unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L1262):**

  ```lm2
  net.can\libcanard\canard_unsubscribe(input_self input_subscription)
  ```

  **Реализация C:** [canard.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1891)

  Источник: [canard.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-546) · [LMX adapter: net.lm2:1252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1252) · [canard.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-548) · [LMX adapter: net.lm2:1252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1252)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_273567bd55378b53).

  <a id="reading-method-capi_273567bd55378b53"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/net.lm2#L1247)

  Вычисляет контрольную сумму CRC-16/CCITT-FALSE  signature datatype в byte order с прямым byte order. Это значение затем используется для заполнения передачи CRC для передач UAVCAN v0 и DroneCAN.

  **Форма вызова [`canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/net.lm2#L1247):**

  ```lm2
  net.can\libcanard\canard_v0_crc_seed_from_data_type_signature(input_data_type_signature)
  ```

  **Реализация C:** [canard.c:2097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-2097)

  Источник: [canard.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-655) · [LMX adapter: net.lm2:1239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1239) · [canard.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-657) · [LMX adapter: net.lm2:1239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1239)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_15f79afcd27ddaef).

  <a id="reading-method-capi_15f79afcd27ddaef"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_v0_publish`](../../docs/core_catalog/bindings/net.lm2#L1708)

  --------------------------------- UAVCAN v0 и устаревшая совместимость DroneCAN API ---------------------------------

  **Форма вызова [`canard_v0_publish`](../../docs/core_catalog/bindings/net.lm2#L1708):**

  ```lm2
  net.can\libcanard\canard_v0_publish(input_self input_deadline input_iface_bitmap input_priority input_data_type_id input_crc_seed input_transfer_id input_payload input_user_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Внимание: из-за конструкции v0 проблема определения версии протокола для правильного анализа frame при многокадровой передаче неразрешима без наложения ограничений на конфигурацию сети.

  Основная проблема заключается в том, что версия протокола закодирована в начальном состоянии bit переключения, который по определению можно наблюдать только в первом frame передачи; если есть одновременный мультикадр
  передачи, отправленные одним и тем же узлом в рамках одной и той же передачи-ID в разных версиях, и их идентификаторы портов (а в случае передачи услуг также идентификаторы узла назначения со смещением bit 1) патологически совпадают с псевдонимами, удаленные абоненты будут рассматривать две последовательности frame как принадлежащие к одной и той же передаче.

  Существуют различные эвристики, но из-за сложных краевых случаев не существует надежного решения для общего случая.
  Рекомендуемое решение — принять хотя бы одно из следующих ограничений на конфигурацию сети:

  - Один узел-ID может отправлять передачи только одной версии протокола. Проблема устранения неоднозначности решается тем фактом, что конечный автомат многокадровой повторной сборки обязательно индексирует состояния удаленного узла - ID (это не деталь реализации, а требование спецификации как UAVCAN v0, так и Cyphal/CAN).
  Первый frame любой передачи принимается только в том случае, если версия протокола совпадает (в этом случае она надежно отслеживается); последующие frame, даже если они имеют псевдонимы, не приведут к повреждению данных, поскольку без начального frame передача не будет принята. Приложение может поддерживать более одного узла ID с несколькими canard_t.

  - Один узел-ID может отправлять передачи обеих версий одновременно, если результирующие CAN IDs не являются псевдонимами.
  Например, если v0 data type ID выбран так, что bit со значением 1 попадает на позицию зарезервированного bit со значением 0 в v1 CAN ID, неоднозначности не возникает.

  Вышеупомянутое касается только передачи данных. Всегда безопасно получать передачи любой версии от любого узла, если соблюдаются вышеуказанные ограничения на эмиссию.

  Устаревший протокол UAVCAN v0 имеет битовый приоритет 5, который получается из битового приоритета 3 путем сдвига влево.

  Все устаревшие передачи всегда отправляются в режиме Classic CAN независимо от flag FD.

  Чтобы получить начальное число CRC, используйте canard_v0_crc_seed_from_data_type_signature(); если payload не превышает 7 byte, начальное число CRC может быть произвольным, поскольку оно не требуется для передачи одного frame.
  Interface bitmap объединяется побитовой операцией AND с доступными интерфейсами узла, установленными в init, как в canard_publish().
  Возвращает true в случае успеха; false при недопустимых argument, исчерпании queue OOM, TX  или отсутствии доступного интерфейса.
  Требуется ненулевой локальный узел ID.

  </details>

  **Реализация C:** [canard.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-986)

  Источник: [canard.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-550) · [LMX adapter: net.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1678) · [canard.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-587) · [LMX adapter: net.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1678)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_27e9f985243c6dff).

  <a id="reading-method-capi_27e9f985243c6dff"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_v0_request`](../../docs/core_catalog/bindings/net.lm2#L1594)

  Поставьте в очередь запрос на обслуживание устаревшей версии 0 на всех интерфейсах. Требуются ненулевой локальный узел ID и ненулевой целевой узел ID; другая семантика TX соответствует canard_v0_publish().

  **Форма вызова [`canard_v0_request`](../../docs/core_catalog/bindings/net.lm2#L1594):**

  ```lm2
  net.can\libcanard\canard_v0_request(input_self input_deadline input_priority input_data_type_id input_crc_seed input_server_node_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1031)

  Источник: [canard.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-597) · [LMX adapter: net.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1565) · [canard.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-599) · [LMX adapter: net.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1565)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_83b69a62541fde90).

  <a id="reading-method-capi_83b69a62541fde90"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_v0_respond`](../../docs/core_catalog/bindings/net.lm2#L1561)

  Поставьте в очередь ответ службы устаревшей версии 0 на всех интерфейсах. Требуются ненулевой локальный узел ID и ненулевой целевой узел ID; другая семантика TX соответствует canard_v0_publish().

  **Форма вызова [`canard_v0_respond`](../../docs/core_catalog/bindings/net.lm2#L1561):**

  ```lm2
  net.can\libcanard\canard_v0_respond(input_self input_deadline input_priority input_data_type_id input_crc_seed input_client_node_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1045)

  Источник: [canard.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-609) · [LMX adapter: net.lm2:1532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1532) · [canard.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-611) · [LMX adapter: net.lm2:1532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1532)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_c407748969543ebf).

  <a id="reading-method-capi_c407748969543ebf"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_v0_subscribe`](../../docs/core_catalog/bindings/net.lm2#L1366)

  Зарегистрируйте подписку на сообщения устаревшей версии 0. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b(). Анонимные сообщения v0 содержат только младшие bit datatype 2 ID, поэтому их может принимать только data_type_id в [0,3] .

  **Форма вызова [`canard_v0_subscribe`](../../docs/core_catalog/bindings/net.lm2#L1366):**

  ```lm2
  net.can\libcanard\canard_v0_subscribe(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
  ```

  **Реализация C:** [canard.c:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1850)

  Источник: [canard.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-621) · [LMX adapter: net.lm2:1341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1341) · [canard.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-625) · [LMX adapter: net.lm2:1341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1341)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_e5d59546f2ec7acf).

  <a id="reading-method-capi_e5d59546f2ec7acf"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_v0_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1422)

  Зарегистрируйте подписку на запрос устаревшей версии 0. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

  **Форма вызова [`canard_v0_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1422):**

  ```lm2
  net.can\libcanard\canard_v0_subscribe_request(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
  ```

  **Реализация C:** [canard.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1862)

  Источник: [canard.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-633) · [LMX adapter: net.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1397) · [canard.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-636) · [LMX adapter: net.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1397)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_73faa8fb783953bc).

  <a id="reading-method-capi_73faa8fb783953bc"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

- [`net.can\canard_v0_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1450)

  Зарегистрируйте подписку на ответ устаревшей версии 0. Передачи ответов обязательно имеют нулевой timeout передачи — ID. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

  **Форма вызова [`canard_v0_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1450):**

  ```lm2
  net.can\libcanard\canard_v0_subscribe_response(input_self input_subscription input_data_type_id input_crc_seed input_extent input_vtable)
  ```

  **Реализация C:** [canard.c:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1880)

  Источник: [canard.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-644) · [LMX adapter: net.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1427) · [canard.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-648) · [LMX adapter: net.lm2:1427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1427)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_842d7fafd0c42c74).

  <a id="reading-method-capi_842d7fafd0c42c74"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

<a id="example-capi_15f79afcd27ddaef"></a>
#### Пример на LMX · `canard_v0_crc_seed_from_data_type_signature`

В протоколе v0 начальное значение контрольной суммы зависит от числовой подписи типа данных. Возьмём подпись из 64 нулевых битов.

```lm2
InitialChecksum:
    return: uint16_t
    run:
        const: signature :uint64_t 0
        return: net.can\libcanard\canard_v0_crc_seed_from_data_type_signature(signature)
```

Получим 12606. С этого значения начинают расчёт по байтам сообщения.

[`canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_15f79afcd27ddaef) · [Исходные данные](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2#L60)

**Практические примеры**

- [Собрать короткое сообщение в кадр CAN](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#scenario-more_systems_canard_frame)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`kind` — вид передачи Canard; результат сообщает соответствующую ему версию протокола.

- [`net.can\canard_kind_version`](../../docs/core_catalog/bindings/net.lm2#L1222)

  **Форма вызова [`canard_kind_version`](../../docs/core_catalog/bindings/net.lm2#L1222):**

  ```lm2
  net.can\libcanard\canard_kind_version(input_kind)
  ```

  <a id="worked-capi_0429dec83766e5b5"></a>
  **Пример на LMX · `canard_kind_version`**

  Соберём входные данные для `canard_kind_version` в одном описании метода.

  ```lm2
  ReadCanardKindVersion:
      const: kind :net.can\libcanard\canard_kind_t
      return: uint_least8_t
      run:
          return: net.can\libcanard\canard_kind_version(kind)
  ```

  При вызове `run` получим значение типа `uint_least8_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [canard.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-107) · [LMX adapter: net.lm2:1216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1216)

  Источник: [canard.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-107) · [LMX adapter: net.lm2:1216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1216)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_0429dec83766e5b5).

  <a id="reading-method-capi_0429dec83766e5b5"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `self`, `vtable`, `memory` | Self — инициализируемый объект; vtable задаёт callbacks Canard, memory — интерфейсы выделения и освобождения памяти. |
| `iface_bitmap`, `tx_queue_capacity`, `filter_count` | Iface_bitmap выбирает интерфейсы; tx_queue_capacity задаёт ёмкость очереди передачи, filter_count — число аппаратных фильтров, доступных для настройки. |
| `prng_seed` | Начальное состояние внутреннего генератора псевдослучайных чисел. |

- [`net.can\canard_new`](../../docs/core_catalog/bindings/net.lm2#L1739)

  queue TX совместно используется всеми резервными интерфейсами с дедупликацией (каждый frame ставится в queue только один раз). Таким образом, установленная здесь мощность представляет собой общую мощность всех интерфейсов.

  **Форма вызова [`canard_new`](../../docs/core_catalog/bindings/net.lm2#L1739):**

  ```lm2
  net.can\libcanard\canard_new(input_self input_vtable input_memory input_iface_bitmap input_tx_queue_capacity input_prng_seed input_filter_count)
  ```

  <a id="worked-capi_076a70152a96d111"></a>
  **Пример на LMX · `canard_new`**

  Сохраним ответ `canard_new` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool net.can\libcanard\canard_new(self vtable memory iface_bitmap tx_queue_capacity prng_seed filter_count)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Начальное число PRNG должно быть уникальным для каждого узла в сети; это может быть постоянное значение.
  При отсутствии истинного RNG хороший способ получить начальное значение — использовать уникальный аппаратный идентификатор, хешированный до bit 64 с хорошим хэшем, например rapidhash.

  Локальный узел ID будет выбран случайным образом по умолчанию, и stack будет контролировать сеть на предмет занятости узла ID.
  и коллизии, и автоматически перейдет на свободный узел ID, если коллизия будет обнаружена.
  Если требуется ручное распределение, используйте соответствующую function для установки узла ID после инициализации.

  Счетчик фильтров — это количество приемных фильтров, которые может использовать stack. Можно передать нулевые фильтры, если фильтрация не нужна/не поддерживается. Когда количество активных подписок превышает количество
  доступные фильтры, осуществляется объединение фильтров, которое, однако, имеет высокую сложность; поэтому рекомендуется, чтобы количество фильтров было либо достаточно большим, чтобы вместить все подписки, либо достаточно небольшим, состоящим из однозначных чисел, когда нагрузка объединения остается низкой. Конфигурация фильтра пересчитывается и применяется при каждом poll() после изменения набора подписок или локального узла ID.

  Использование heap в устойчивом состоянии составляет O (передачи TX в очереди + frame TX в очереди + активные сеансы RX + слоты RX).
  Каждый слот RX ограничен экстентом подписки; перерасчет фильтра может доминировать только в том случае, если необходимо слияние.

  режим CAN FD выбран по умолчанию для исходящих frame; переопределите flag fd, чтобы изменить режим, если это необходимо.

  iface_bitmap — набор интерфейсов, доступных на этом узле; к каждому interface bitmap при постановке в очередь применяется побитовое AND с iface_bitmap,
  поэтому передача, предназначенная только для недоступных интерфейсов, нигде не ставится в очередь. Ноль делает узел доступным только для прослушивания (без TX).
  Он может использовать только младшие bit CANARD_IFACE_COUNT.

  Возвращает true в случае успеха и false, если какой-либо из parameter недействителен.

  </details>

  **Реализация C:** [canard.c:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1964)

  Источник: [canard.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-363) · [LMX adapter: net.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1713) · [canard.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-391) · [LMX adapter: net.lm2:1713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1713)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_076a70152a96d111).

  <a id="reading-method-capi_076a70152a96d111"></a>

  [По теме: Как CAN, Cyphal и Modbus связывают controllers](../read.html?doc=html/reading/fieldbus.ru.md&lang=ru)

  <a id="scenario-more_systems_canard_frame"></a>
  **Собрать короткое сообщение в кадр CAN**

  Создадим узел Cyphal/CAN с адресом 11 и поставим три байта в очередь передачи. Вместо оборудования обратный вызов копирует готовый кадр в память.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/control_extra_libcanard.lm2"

  MoreSystemsCanardFrame:
      return: int
      run:
          control_extra_libcanard.Bus: bus
          standard.memset(@bus 0 sizeof(bus))
          control_extra_libcanard.Allocator: allocator
          control_extra_libcanard.configureAllocator(@allocator)
          control_extra_libcanard.Memory: memory
          memory\vtable := @allocator
          memory\context := @bus
          control_extra_libcanard.Resources: resources
          resources\tx_transfer := memory
          resources\tx_frame := memory
          resources\rx_session := memory
          resources\rx_payload := memory
          resources\rx_filters := memory
          control_extra_libcanard.Callbacks: callbacks
          control_extra_libcanard.configureCallbacks(@callbacks)
          control_extra_libcanard.Node: node
          standard.assert(net.can\libcanard\canard_new(@node @callbacks resources 1 8 123 0))
          \user_context := @bus
          \tx\fd := 0
          standard.assert(net.can\libcanard\canard_set_node_id(@node 11))
          payload :[]uchar [10 20 30]
          control_extra_libcanard.Payload: data
          data\bytes\size := 3
          data\bytes\data := @payload[0]
          data\next := 0
          standard.assert(net.can\libcanard\canard_publish_13b(@node 2000 1 control_extra_libcanard.canard_prio_nominal() 123 7 data 0))
          standard.assert(net.can\libcanard\canard_pending_ifaces(@node) = 1)
          net.can\libcanard\canard_poll(@node 1)
          standard.assert(net.can\libcanard\canard_pending_ifaces(@node) = 0 && bus\count = 1 && bus\size = 4)
          standard.assert(standard.memcmp(bus\bytes @payload[0] 3) = 0 && bus\bytes[3] = 0xe7)
          net.can\libcanard\canard_destroy(@node)
          standard.assert(bus\allocations = 0)
          standard.puts("CAN frame: 0A 14 1E E7; queue drained")
          return: 0
  ```

  После poll очередь пуста: переданы три байта и хвост 0xE7, отмечающий начало, конец и номер передачи 7. Уничтожение узла возвращает всю выделенную память.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_canard_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_canard_frame.lm3&lang=ru&ref=main#line-1)

[Все группы операторов](../operators.ru.md)
