# Обмен данными по CAN

Обмен данными по CAN — библиотека libcanard.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\can`.

CAN передаёт короткие кадры с идентификаторами. Сначала настраивают транспорт и адресацию, затем помещают исходящие данные в очередь и обрабатывают принятые кадры. Контрольная сумма и идентификатор типа связывают кадры с форматом сообщения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcanard | [Справка](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L1117) | Транспорт Cyphal/CAN и версионированные типы данных с явными подписками, временем жизни передач и аллокаторами. |

## Содержание

- [Кадры и передача](#purpose-frames)
- [Фильтры и адресация](#purpose-filters)
- [Каналы и параметры](#purpose-connection)

<a id="purpose-frames"></a>
## Кадры и передача

Кадры поступают в очередь отправки или обработку приёма с идентификатором и полезными байтами.

`self` — Canard instance. `timestamp` — монотонное время приёма в микросекундах; `iface_index` выбирает интерфейс. `extended_can_id` содержит 29-битный CAN ID, `can_data` — payload кадра.

- [`net\can\canard_ingest_frame`](../../docs/core_catalog/bindings/net.lm2#L1605)

  True, если обработка прошла успешно, и false, если какой-либо из argument недействителен. О других сбоях сообщают счетчики. Эту function не следует вызывать из callback. callback подписки могут выполняться синхронно до возврата этой function. lifetime can_data может закончиться после возврата этой function. Доминирующими затратами в устойчивом состоянии являются поиск по подписке/сеансу во время регистрации; memory RX выделяется только тогда, когда требуется новое состояние, а владение payload нескольких frame передается через источник.

  **Форма вызова [`canard_ingest_frame`](../../docs/core_catalog/bindings/net.lm2#L1605):**

  ```lm2
  net\can\libcanard\canard_ingest_frame(input_self input_timestamp input_iface_index input_extended_can_id input_can_data)
  ```

  <a id="worked-capi_458b5233f44f5823"></a>
  **Пример на LMX · `canard_ingest_frame`**

  Сохраним ответ `canard_ingest_frame` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag net\can\libcanard\canard_ingest_frame(self timestamp iface_index extended_can_id can_data)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [canard.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-2071)

  Источник: [canard.h:422](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L422) · [canard.h:429](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_458b5233f44f5823).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_ingest_frame](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L429)

<a id="purpose-filters"></a>
## Фильтры и адресация

Фильтр выбирает принимаемые идентификаторы; адресация связывает кадры с узлами и видами сообщений.

`self` выбирает Canard instance; `node_id` задаёт локальный node ID по правилам используемой версии протокола.

- [`net\can\canard_set_node_id`](../../docs/core_catalog/bindings/net.lm2#L1713)

  Его можно вызвать после инициализации, чтобы вручную назначить нужный узел — ID. Это не отключает мониторинг занятости/столкновений; назначенный ID будет изменен, если будет обнаружено столкновение. Начатые многокадровые продолжения TX отменяются, а реконфигурация фильтра запланирована на следующий canard_poll(). Анонимный узел ID не разрешен. Ноль подходит только в том случае, если не требуется совместимость с устаревшим протоколом. Возвращает false, если какой-либо из argument недействителен.

  **Форма вызова [`canard_set_node_id`](../../docs/core_catalog/bindings/net.lm2#L1713):**

  ```lm2
  net\can\libcanard\canard_set_node_id(input_self input_node_id)
  ```

  <a id="worked-capi_746362f4d7058aec"></a>
  **Пример на LMX · `canard_set_node_id`**

  Сохраним ответ `canard_set_node_id` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag net\can\libcanard\canard_set_node_id(self node_id)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [canard.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-2010)

  Источник: [canard.h:404](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L404) · [canard.h:409](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_746362f4d7058aec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_set_node_id](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L409)

<a id="purpose-connection"></a>
## Каналы и параметры

Параметры транспорта задают размеры, идентификаторы и рабочие ограничения канала.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`self` — Canard instance, ресурсы которого освобождаются через установленный memory interface.

- [`net\can\canard_destroy`](../../docs/core_catalog/bindings/net.lm2#L1157)

  Приложение должно уничтожить все подписки, прежде чем вызывать это (это утверждается). Приложение также должно освободить все сохраненные представления frame TX, прежде чем вызывать это. queue TX будет очищена автоматически, если она не пуста.

  **Форма вызова [`canard_destroy`](../../docs/core_catalog/bindings/net.lm2#L1157):**

  ```lm2
  net\can\libcanard\canard_destroy(input_self)
  ```

  <a id="worked-capi_6517eaa0e95eb228"></a>
  **Пример на LMX · `canard_destroy`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net\can\libcanard\canard_destroy(self)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `canard_destroy`.

  **Реализация C:** [canard.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1994)

  Источник: [canard.h:399](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L399) · [canard.h:402](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_6517eaa0e95eb228).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_destroy](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L402)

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

- [`net\can\canard_find_subscription`](../../docs/core_catalog/bindings/net.lm2#L1742)

  Возвращает установленную подписку, если она найдена, в противном случае NULL. Недопустимые значения типа также возвращают NULL. Сложность — это время регистрации в наборе подписок запрошенного типа.

  **Форма вызова [`canard_find_subscription`](../../docs/core_catalog/bindings/net.lm2#L1742):**

  ```lm2
  net\can\libcanard\canard_find_subscription(input_self input_kind input_port_id)
  ```

  **Реализация C:** [canard.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1843)

  Источник: [canard.h:540](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L540) · [canard.h:542](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_73fbbec55f05cc4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_find_subscription](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L542)

- [`net\can\canard_pending_ifaces`](../../docs/core_catalog/bindings/net.lm2#L1260)

  Возвращает растровое изображение интерфейсов, ожидающих передачи. Это полезно для мультиплексирования IO.

  **Форма вызова [`canard_pending_ifaces`](../../docs/core_catalog/bindings/net.lm2#L1260):**

  ```lm2
  net\can\libcanard\canard_pending_ifaces(input_self)
  ```

  **Реализация C:** [canard.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-870)

  Источник: [canard.h:419](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L419) · [canard.h:420](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_f2b5fba630c4bf1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_pending_ifaces](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L420)

- [`net\can\canard_poll`](../../docs/core_catalog/bindings/net.lm2#L1726)

  Это необходимо периодически вызывать, чтобы обеспечить живость. function должна вызываться как можно скорее, как только любой из интерфейсов, для которых имеются ожидающие исходящие передачи, станет доступным для записи, и не реже, чем раз в несколько миллисекунд. Частота вызовов определяет разрешение обработки крайнего срока. Работа пропорциональна истекшей/ожидающей работе TX; грязные фильтры RX могут привести к увеличению единовременной платы в зависимости от подписки. Здесь также предпринимаются попытки отложенной реконфигурации аппаратного фильтра.

  **Форма вызова [`canard_poll`](../../docs/core_catalog/bindings/net.lm2#L1726):**

  ```lm2
  net\can\libcanard\canard_poll(input_self input_tx_ready_iface_bitmap)
  ```

  **Реализация C:** [canard.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-2023)

  Источник: [canard.h:411](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L411) · [canard.h:417](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_0fa886432a59bebe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_poll](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L417)

- [`net\can\canard_publish_13b`](../../docs/core_catalog/bindings/net.lm2#L1629)

  **Форма вызова [`canard_publish_13b`](../../docs/core_catalog/bindings/net.lm2#L1629):**

  ```lm2
  net\can\libcanard\canard_publish_13b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-916)

  Источник: [canard.h:465](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_8a00fee45bf17b3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_publish_13b](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L465)

- [`net\can\canard_publish_16b`](../../docs/core_catalog/bindings/net.lm2#L1645)

  Поставьте в очередь передачу сообщений на указанных интерфейсах. Используйте CANARD_IFACE_BITMAP_ALL для отправки на все интерфейсы. Bitmap объединяется побитовой операцией AND с доступными интерфейсами узла, установленными в init; передача, нацеленная на отсутствие доступного интерфейса, нигде не ставится в очередь, и возвращается false. Порядок сообщений, наблюдаемый на шине, гарантируется для каждого субъекта до тех пор, пока приоритет более поздних сообщений не выше (в численном отношении не ниже), чем у более ранних сообщений. context передается в function vtable tx().

  **Форма вызова [`canard_publish_16b`](../../docs/core_catalog/bindings/net.lm2#L1645):**

  ```lm2
  net\can\libcanard\canard_publish_16b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Стоимость примерно линейна в зависимости от количества отправленных frame банки плюс индексация queue во время регистрации.
  Использование memory составляет один object передачи TX плюс один общий object frame TX на каждый выпущенный frame банки.

  Возвращает true в случае успеха; false при недопустимых argument, исчерпании queue OOM, TX  или отсутствии доступного интерфейса.
  См. err.oom и err.tx_capacity для OOM/сбоев емкости; падение, поскольку ни один запрошенный интерфейс не доступен, не увеличивает счетчик.

  </details>

  **Реализация C:** [canard.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-881)

  Источник: [canard.h:444](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L444) · [canard.h:457](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_e58831eb81f471a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_publish_16b](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L457)

- [`net\can\canard_refcount_dec`](../../docs/core_catalog/bindings/net.lm2#L1477)

  Выпустите frame TX, сохраненный ранее. self должен владеть базовым ресурсом tx_frame. Это не применимо к представлениям payload RX.

  **Форма вызова [`canard_refcount_dec`](../../docs/core_catalog/bindings/net.lm2#L1477):**

  ```lm2
  net\can\libcanard\canard_refcount_dec(input_self input_obj)
  ```

  <a id="worked-capi_e3ddba7cf40ddc84"></a>
  **Пример на LMX · `canard_refcount_dec`**

  Посчитаем вызовы `canard_refcount_dec` при обработке очередного элемента.

  ```lm2
  if: hasItem
      net\can\libcanard\canard_refcount_dec(self obj)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [canard.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-388)

  Источник: [canard.h:440](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L440) · [canard.h:442](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_e3ddba7cf40ddc84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_refcount_dec](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L442)

- [`net\can\canard_refcount_inc`](../../docs/core_catalog/bindings/net.lm2#L1189)

  Сохраните представление frame TX, полученное из tx(), чтобы оно могло пережить callback и запись в queue TX. Сохраненное представление должно быть освобождено до вызова canard_destroy() на instance-владельце. Это не применимо к представлениям payload RX.

  **Форма вызова [`canard_refcount_inc`](../../docs/core_catalog/bindings/net.lm2#L1189):**

  ```lm2
  net\can\libcanard\canard_refcount_inc(input_obj)
  ```

  **Реализация C:** [canard.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-379)

  Источник: [canard.h:435](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L435) · [canard.h:438](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_e575c723ba17d47c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_refcount_inc](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L438)

- [`net\can\canard_request`](../../docs/core_catalog/bindings/net.lm2#L1528)

  Поставить запрос на обслуживание на всех ifaces; другая семантика, режимы сбоя и модель memory соответствуют canard_publish().

  **Форма вызова [`canard_request`](../../docs/core_catalog/bindings/net.lm2#L1528):**

  ```lm2
  net\can\libcanard\canard_request(input_self input_deadline input_priority input_service_id input_server_node_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-960)

  Источник: [canard.h:474](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L474) · [canard.h:475](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_f80451e2c334d396).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_request](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L475)

- [`net\can\canard_respond`](../../docs/core_catalog/bindings/net.lm2#L1503)

  Поставить в очередь ответ службы на всех ifaces; другая семантика, режимы сбоя и модель memory соответствуют canard_publish().

  **Форма вызова [`canard_respond`](../../docs/core_catalog/bindings/net.lm2#L1503):**

  ```lm2
  net\can\libcanard\canard_respond(input_self input_deadline input_priority input_service_id input_client_node_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-973)

  Источник: [canard.h:484](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L484) · [canard.h:485](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_ad6fb6be0c2e7b5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_respond](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L485)

- [`net\can\canard_subscribe_13b`](../../docs/core_catalog/bindings/net.lm2#L1358)

  **Форма вызова [`canard_subscribe_13b`](../../docs/core_catalog/bindings/net.lm2#L1358):**

  ```lm2
  net\can\libcanard\canard_subscribe_13b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
  ```

  **Реализация C:** [canard.c:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1801)

  Источник: [canard.h:510](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_429562ab10d6ee24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_subscribe_13b](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L510)

- [`net\can\canard_subscribe_16b`](../../docs/core_catalog/bindings/net.lm2#L1371)

  Зарегистрируйте новую подписку на тему с 13-bit или 16-bit ID. На каждую тему может быть не более одной подписки — ID под каждый размер ID; Идентификаторы разных размеров не конфликтуют. instance подписки нельзя перемещать во время использования.

  **Форма вызова [`canard_subscribe_16b`](../../docs/core_catalog/bindings/net.lm2#L1371):**

  ```lm2
  net\can\libcanard\canard_subscribe_16b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экстент определяет максимальный размер сообщения, которое может быть получено от субъекта; более длинные сообщения будут усекаться в соответствии с неявным правилом усечения (см. Спецификацию).
  Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию.

  Возвращает переданную подписку в случае успеха, действующую подписку, если уже существует подписка на тот же предмет, или NULL, если какой-либо из argument недействителен. Забивает пройденную подписку при сбое.

  </details>

  **Реализация C:** [canard.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1790)

  Источник: [canard.h:494](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L494) · [canard.h:504](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_9818ddd012a577a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_subscribe_16b](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L504)

- [`net\can\canard_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1339)

  Одноадресные передачи в Cyphal/can v1.1 должны моделироваться как запросы к сервису-ID 511,  с array элементов 128 счетчиков передачи-ID, по одному на каждый удаленный компьютер. Для удовлетворения требований дедупликации требуется некоторый большой ненулевой timeout передачи-ID. Это выходит за рамки данной библиотеки, поэтому здесь не реализовано. Для каждой услуги может быть не более одной подписки по запросу — ID. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

  **Форма вызова [`canard_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1339):**

  ```lm2
  net\can\libcanard\canard_subscribe_request(input_self input_subscription input_service_id input_extent input_transfer_id_timeout input_vtable)
  ```

  **Реализация C:** [canard.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1819)

  Источник: [canard.h:517](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L517) · [canard.h:523](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_33b0b9606b7943bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_subscribe_request](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L523)

- [`net\can\canard_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1417)

  На каждую услугу может быть не более одной подписки на ответ — ID. Передачи ответов обязательно имеют нулевое timeout передачи — ID: https://github.com/OpenCyphal/libcanard/issues/247. Обновления подписки записываются во время журнала; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

  **Форма вызова [`canard_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1417):**

  ```lm2
  net\can\libcanard\canard_subscribe_response(input_self input_subscription input_service_id input_extent input_vtable)
  ```

  **Реализация C:** [canard.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1832)

  Источник: [canard.h:530](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L530) · [canard.h:534](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_9b821bbc59d88c26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_subscribe_response](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L534)

- [`net\can\canard_unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L1315)

  Это можно использовать для отмены всех видов подписок, в т.ч. v0. Сложность зависит от времени регистрации в наборе подписок плюс линейно от количества принадлежащих ему удаленных сеансов.

  **Форма вызова [`canard_unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L1315):**

  ```lm2
  net\can\libcanard\canard_unsubscribe(input_self input_subscription)
  ```

  **Реализация C:** [canard.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1891)

  Источник: [canard.h:546](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L546) · [canard.h:548](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_273567bd55378b53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_unsubscribe](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L548)

- [`net\can\canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/net.lm2#L1292)

  Вычисляет контрольную сумму CRC-16/CCITT-FALSE  signature datatype в byte order с прямым byte order. Это значение затем используется для заполнения передачи CRC для передач UAVCAN v0 и DroneCAN.

  **Форма вызова [`canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/net.lm2#L1292):**

  ```lm2
  net\can\libcanard\canard_v0_crc_seed_from_data_type_signature(input_data_type_signature)
  ```

  **Реализация C:** [canard.c:2097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-2097)

  Источник: [canard.h:655](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L655) · [canard.h:657](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L657)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_15f79afcd27ddaef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_v0_crc_seed_from_data_type_signature](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L657)

- [`net\can\canard_v0_publish`](../../docs/core_catalog/bindings/net.lm2#L1673)

  --------------------------------- UAVCAN v0 и устаревшая совместимость DroneCAN API ---------------------------------

  **Форма вызова [`canard_v0_publish`](../../docs/core_catalog/bindings/net.lm2#L1673):**

  ```lm2
  net\can\libcanard\canard_v0_publish(input_self input_deadline input_iface_bitmap input_priority input_data_type_id input_crc_seed input_transfer_id input_payload input_user_context)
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

  Источник: [canard.h:550](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L550) · [canard.h:587](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_27e9f985243c6dff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_v0_publish](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L587)

- [`net\can\canard_v0_request`](../../docs/core_catalog/bindings/net.lm2#L1583)

  Поставьте в очередь запрос на обслуживание устаревшей версии 0 на всех интерфейсах. Требуются ненулевой локальный узел ID и ненулевой целевой узел ID; другая семантика TX соответствует canard_v0_publish().

  **Форма вызова [`canard_v0_request`](../../docs/core_catalog/bindings/net.lm2#L1583):**

  ```lm2
  net\can\libcanard\canard_v0_request(input_self input_deadline input_priority input_data_type_id input_crc_seed input_server_node_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1031)

  Источник: [canard.h:597](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L597) · [canard.h:599](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_83b69a62541fde90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_v0_request](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L599)

- [`net\can\canard_v0_respond`](../../docs/core_catalog/bindings/net.lm2#L1556)

  Поставьте в очередь ответ службы устаревшей версии 0 на всех интерфейсах. Требуются ненулевой локальный узел ID и ненулевой целевой узел ID; другая семантика TX соответствует canard_v0_publish().

  **Форма вызова [`canard_v0_respond`](../../docs/core_catalog/bindings/net.lm2#L1556):**

  ```lm2
  net\can\libcanard\canard_v0_respond(input_self input_deadline input_priority input_data_type_id input_crc_seed input_client_node_id input_transfer_id input_payload input_user_context)
  ```

  **Реализация C:** [canard.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1045)

  Источник: [canard.h:609](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L609) · [canard.h:611](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_c407748969543ebf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_v0_respond](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L611)

- [`net\can\canard_v0_subscribe`](../../docs/core_catalog/bindings/net.lm2#L1396)

  Зарегистрируйте подписку на сообщения устаревшей версии 0. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b(). Анонимные сообщения v0 содержат только младшие bit datatype 2 ID, поэтому их может принимать только data_type_id в [0,3] .

  **Форма вызова [`canard_v0_subscribe`](../../docs/core_catalog/bindings/net.lm2#L1396):**

  ```lm2
  net\can\libcanard\canard_v0_subscribe(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
  ```

  **Реализация C:** [canard.c:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1850)

  Источник: [canard.h:621](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L621) · [canard.h:625](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_e5d59546f2ec7acf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_v0_subscribe](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L625)

- [`net\can\canard_v0_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1441)

  Зарегистрируйте подписку на запрос устаревшей версии 0. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

  **Форма вызова [`canard_v0_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1441):**

  ```lm2
  net\can\libcanard\canard_v0_subscribe_request(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
  ```

  **Реализация C:** [canard.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1862)

  Источник: [canard.h:633](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L633) · [canard.h:636](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L636)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_73faa8fb783953bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_v0_subscribe_request](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L636)

- [`net\can\canard_v0_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1464)

  Зарегистрируйте подписку на ответ устаревшей версии 0. Передачи ответов обязательно имеют нулевой timeout передачи — ID. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

  **Форма вызова [`canard_v0_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1464):**

  ```lm2
  net\can\libcanard\canard_v0_subscribe_response(input_self input_subscription input_data_type_id input_crc_seed input_extent input_vtable)
  ```

  **Реализация C:** [canard.c:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=ru#line-1880)

  Источник: [canard.h:644](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L644) · [canard.h:648](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_842d7fafd0c42c74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_v0_subscribe_response](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L648)

<a id="example-capi_15f79afcd27ddaef"></a>
#### Пример на LMX · `canard_v0_crc_seed_from_data_type_signature`

В протоколе v0 начальное значение контрольной суммы зависит от числовой подписи типа данных. Возьмём подпись из 64 нулевых битов.

```lm2
InitialChecksum:
    return: uint16_t
    run:
        const_uint64_t: signature 0
        return: net\can\libcanard\canard_v0_crc_seed_from_data_type_signature(signature)
```

Получим 12606. С этого значения начинают расчёт по байтам сообщения.

[`canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_15f79afcd27ddaef) · [Исходные данные](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2#L60)

**Практические примеры**

- [Собрать короткое сообщение в кадр CAN](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#scenario-more_systems_canard_frame)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`kind` — вид передачи Canard; результат сообщает соответствующую ему версию протокола.

- [`net\can\canard_kind_version`](../../docs/core_catalog/bindings/net.lm2#L1209)

  **Форма вызова [`canard_kind_version`](../../docs/core_catalog/bindings/net.lm2#L1209):**

  ```lm2
  net\can\libcanard\canard_kind_version(input_kind)
  ```

  <a id="worked-capi_0429dec83766e5b5"></a>
  **Пример на LMX · `canard_kind_version`**

  Соберём входные данные для `canard_kind_version` в одном описании метода.

  ```lm2
  ReadCanardKindVersion:
      net\can\libcanard\const_canard_kind_t: kind
      return: uint_least8_t
      run:
          return: net\can\libcanard\canard_kind_version(kind)
  ```

  При вызове `run` получим значение типа `uint_least8_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [canard.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=ru#line-107)

  Источник: [canard.h:107](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_0429dec83766e5b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_kind_version](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L107)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `self`, `vtable`, `memory` | Self — инициализируемый объект; vtable задаёт callbacks Canard, memory — интерфейсы выделения и освобождения памяти. |
| `iface_bitmap`, `tx_queue_capacity`, `filter_count` | Iface_bitmap выбирает интерфейсы; tx_queue_capacity задаёт ёмкость очереди передачи, filter_count — число аппаратных фильтров, доступных для настройки. |
| `prng_seed` | Начальное состояние внутреннего генератора псевдослучайных чисел. |

- [`net\can\canard_new`](../../docs/core_catalog/bindings/net.lm2#L1697)

  queue TX совместно используется всеми резервными интерфейсами с дедупликацией (каждый frame ставится в queue только один раз). Таким образом, установленная здесь мощность представляет собой общую мощность всех интерфейсов.

  **Форма вызова [`canard_new`](../../docs/core_catalog/bindings/net.lm2#L1697):**

  ```lm2
  net\can\libcanard\canard_new(input_self input_vtable input_memory input_iface_bitmap input_tx_queue_capacity input_prng_seed input_filter_count)
  ```

  <a id="worked-capi_076a70152a96d111"></a>
  **Пример на LMX · `canard_new`**

  Сохраним ответ `canard_new` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag net\can\libcanard\canard_new(self vtable memory iface_bitmap tx_queue_capacity prng_seed filter_count)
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

  Источник: [canard.h:363](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L363) · [canard.h:391](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#method-capi_076a70152a96d111).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Cyphal (англ.)](https://en.wikipedia.org/wiki/Cyphal) · [Википедия: Controller Area Network](https://ru.wikipedia.org/wiki/Controller_Area_Network) · [Репозиторий: libcanard: canard_new](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L391)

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
          CanardNative\Bus: bus
          Standard\memset(@bus 0 sizeof(bus))
          CanardNative\Allocator: allocator
          CanardNative\configureAllocator(@allocator)
          CanardNative\Memory: memory
          memory\vtable := @allocator
          memory\context := @bus
          CanardNative\Resources: resources
          resources\tx_transfer := memory
          resources\tx_frame := memory
          resources\rx_session := memory
          resources\rx_payload := memory
          resources\rx_filters := memory
          CanardNative\Callbacks: callbacks
          CanardNative\configureCallbacks(@callbacks)
          CanardNative\Node: node
          Standard\assert(net\can\libcanard\canard_new(@node @callbacks resources 1 8 123 0))
          node\user_context := @bus
          node\tx\fd := 0
          Standard\assert(net\can\libcanard\canard_set_node_id(@node 11))
          []uchar: payload [10 20 30]
          CanardNative\Payload: data
          data\bytes\size := 3
          data\bytes\data := @payload[0]
          data\next := 0
          Standard\assert(net\can\libcanard\canard_publish_13b(@node 2000 1 CanardNative\canard_prio_nominal() 123 7 data 0))
          Standard\assert(net\can\libcanard\canard_pending_ifaces(@node) = 1)
          net\can\libcanard\canard_poll(@node 1)
          Standard\assert(net\can\libcanard\canard_pending_ifaces(@node) = 0 && bus\count = 1 && bus\size = 4)
          Standard\assert(Standard\memcmp(bus\bytes @payload[0] 3) = 0 && bus\bytes[3] = 0xe7)
          net\can\libcanard\canard_destroy(@node)
          Standard\assert(bus\allocations = 0)
          Standard\puts("CAN frame: 0A 14 1E E7; queue drained")
          return: 0
  ```

  После poll очередь пуста: переданы три байта и хвост 0xE7, отмечающий начало, конец и номер передачи 7. Уничтожение узла возвращает всю выделенную память.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_canard_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_canard_frame.lm3&lang=ru&ref=main#line-1)

[Все группы операторов](../operators.ru.md)
