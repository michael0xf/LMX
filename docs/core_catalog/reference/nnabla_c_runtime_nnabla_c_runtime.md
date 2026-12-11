# nnabla_c_runtime:nnabla_c_runtime — NNabla C Runtime

[Исходная опись](../bindings/source/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx) ·
[LMX-тела](../bindings/ml.lm2#L2000) ·
[Нативные объявления](../bindings/native/nnabla_c_runtime_nnabla_c_runtime.lmx) ·
[Справка методов](../bindings/help/nnabla_c_runtime_nnabla_c_runtime.md) ·
[Планы генерации](../bindings/source/plans/nnabla_c_runtime_nnabla_c_runtime.lmx)

Закреплён release tag **v1.38.0**, commit
[`8ca090d0ca3e1bf36beec897bde83872ff8f438d`](https://github.com/sony/nnabla-c-runtime/tree/8ca090d0ca3e1bf36beec897bde83872ff8f438d).
Номер C runtime — **1.2.0.dev1_c1**; его нельзя подменять номером release tag.
Есть upstream-расхождение: `VERSION.txt` сообщает NNabla **1.38.0.dev1** и API
level **45**, а включённые в тот же commit generated headers определяют
`NN_NNABLA_VERSION` **1.34.0.dev1** и `NN_API_LEVEL` **44**. Коллекция собирает
именно эти сохранённые generated outputs; фактически скомпилированный профиль —
**API level 44**, **NNB версии 2–3**. Номер в заголовке не повышается без
регенерации и проверки соответствующего native API. Лицензия — Apache-2.0;
upstream LICENSE и NOTICE сохранены рядом с исходниками.

CMake-target **`LMX::nnabla_c_runtime`**, смысловой пакет **`ml\nnabla`**.
Публичные заголовки — `nnablart/runtime.h`, `nnablart/functions.h`,
`nnablart/network.h`, `nnablart/config.h` и `lmx_nnabla_nnb.h`.
Исходные заголовки сохраняют upstream-декларации; generated build view
подключает явный namespace `lmx_nnabla_*` для внешних символов.
Типы `nn_*` и `rt_*` сохраняют собственный ABI компонента.

## Что входит в опись

Исходный публичный API содержит **706 объявлений функций** и **6 callback-контрактов**.
Из функций **211 имеют реализацию**, а **495 являются явными upstream-заглушками**,
возвращающими `RT_FUNCTION_ERROR_UNIMPLEMENTED`. Наличие такой функции в `.a`
не превращает её в поддерживаемую операцию.

Разбивка реальных функций — **25 функций runtime + 62 семейства × 3 операции
жизненного цикла**. Заглушки — **165 семейств × 3 операции**, а не 495 отдельных
операторов. У каждого семейства учитываются `allocate_*_local_context`,
`free_*_local_context` и `exec_*`.

Дополнение коллекции содержит две функции: `lmx_nnabla_validate_nnb` и
`lmx_nnabla_initialize_nnb`. Итого каталог описывает **714 записей**,
а конкретные LMX `c.*` черновики создаются для **213 функций**.
Все 495 заглушек остаются доступными для поиска как метаданные с исходной
сигнатурой, без вызываемого LMX-тела. Callback-поля тоже не считаются
самостоятельными callable entry. Точный список исходных реализаций и заглушек:
[api_profile.json](../../../third_party/lmx_c99_compact/extensions/nnabla_c_runtime/api_profile.json).

Эти числа считают функции C, а не число нейросетевых операторов:
одному оператору обычно соответствуют отдельные allocate/free/exec entry.
Выбранная библиотека выполняет inference; обучение и чтение ONNX здесь
не заявляются. Модель для runtime должна быть экспортирована в его NNB-формат.

## LMX-адаптеры и границы проверки

Для каждого допущенного API сохраняются точная C-сигнатура, все аргументы,
возвращаемый тип, исходная позиция и выбранное ABI-имя. Группированные методы
в `ml\nnabla\nnabla_c_runtime` используют общий DATA одинаковых полных
объявлений. Их CODE передаёт нативные значения непосредственно конкретным
`c.*`. Например, `rt_nnb_version` вызывает `c.lmx_nnabla_rt_nnb_version`;
у этой операции нет аргументов. В CODE её вызов записывается так:

```lm2
ml\nnabla\nnabla_c_runtime\rt_nnb_version()
```

Нативные объявления и необходимые заголовки находятся в `bindings/native/`.
Указатели, callbacks и значения C-структур сохраняют свои точные типы.
Опись и планы в `bindings/source/` используются генератором и проверками
происхождения. Для вызова подключаются выбранные определения `bindings/`
и соответствующий нативный профиль NNabla.

Формальные аргументы находятся в DATA-родителе CODE и подчиняются обычному
правилу повторного использования активного DATA. Вызывающий передаёт свои
значения к отдельному DATA явными actuals; методы одного активного
лексического DATA используют его общие места. Нативный ресурс сохраняет
собственное владение и время жизни. [Пример компонента и исходники проверок](../bindings/nnabla_c_runtime_nnabla_c_runtime.help.lm2)
содержат конкретный сценарий; его исполнение имеет отдельный статус.

[Квитанция импорта 30 ноября 2026](../validation/nnabla_catalog_20261130.json) зафиксировала
lossless roundtrip каталога и typed plans, ограниченную статическую проверку
LMX и сохранность прежних компонентных файлов. [Проверка C-прототипов того снимка](../validation/nnabla_native_gates_20261130.json)
скомпилировала типизированные адреса допущенных функций и связала их с
выбранным native-архивом. Она не запускала каждый оператор.
**Production LMX runtime: `NOT_RUN`.**

Нативные функциональные проверки и исправления build view описаны отдельно в
[документации расширения](../../../third_party/lmx_c99_compact/extensions/nnabla_c_runtime/README.ru.md).
Историческая проверка общей композиции 180 компонентов не распространяется
автоматически на коллекцию из 181 компонента. Старую БД каталога новая опись
не обновляет: её прежний snapshot остаётся отдельным историческим результатом.

## Владение, данные и ошибки

- **Context.** `rt_context_pointer` — owner-bound native-ресурс. Объявление
  `typedef void*` не разрешает превращать произвольный LMX-адрес в context.
  `rt_allocate_context` и `rt_free_context` образуют жизненный цикл ресурса;
  освобождение инвалидирует все связанные заимствованные views.
- **NNB.** Context удерживает ссылки в исходный образ модели. Весь writable
  image должен оставаться выровненным, живым и неизменным до освобождения
  context. NNB использует native layout, bitfield/float ABI и ограничения
  выбранной версии; обычная LMX Structure не является `nn_network_t`.
- **Входы и выходы.** Dtype, shape, размер буфера и fixed-point position берутся
  из конкретного native descriptor. `void*` не означает, что любые данные
  разрешено трактовать как `float[]`. Индексы и произведения размеров проверяются
  до входа в native API; возвращённые buffer/variable pointers заимствованы.
- **Операторы.** Low-level allocate/free/exec-функции требуют согласованного
  `rt_function_t`, точного параметрического record и проверенных tensor
  descriptors. Проверки контейнера не доказывают правильность всех shapes и
  параметров каждого реализованного оператора.
- **Callbacks.** Allocator и callback локального function context исполняются
  синхронно и возвращают значение по своей C-сигнатуре. Асинхронный `Message`
  не может подставляться вместо этого результата. Код callback и связанный
  контекст живут весь срок возможных вызовов.
- **Allocator hooks.** `rt_set_malloc/free` и variable-варианты меняют
  process-global состояние. Согласованная пара устанавливается до создания
  context и сохраняется до освобождения всех её allocations. Прикладной LMX
  owner-сервис должен поддерживать это правило; namespace символов его не заменяет.
- **Ошибки.** Native status возвращается согласно точной C-сигнатуре;
  вызывающий проверяет его и состояние ресурса. Отказ
  initialization не означает готовый context: вызывающий по-прежнему владеет
  уже выделенным context и обязан завершить его жизненный цикл.

`lmx_nnabla_validate_nnb` проверяет границы NNB-контейнера, records, storage,
индексы и поддержку реализаций. `lmx_nnabla_initialize_nnb` выполняет эти
проверки до native initialization. Это ограниченная проверка контейнера;
она не обещает изоляцию исполнения произвольной недоверенной модели.
Операторные shapes и параметры остаются обязанностью производителя модели
и конкретного адаптера. Договор находится в самом
[lmx_nnabla_nnb.h](../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnnabla_c_runtime%2Finclude%2Flmx_nnabla_nnb.h&lang=ru&ref=main#line-26) ([Адаптер LMX: ml.lm2:2093](../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru&ref=main#line-2093)).

Прикладные обёртки могут использовать общие модели `Buffer`, `Tensor`,
`Resource` и `Callback`. [NNablaData](../types/nnabla_models.lmx) содержит
такие составные модели. Прямой адаптер принимает нативные значения;
прикладная модель не подменяет C-раскладку. Native enum, параметры
fixed-point и C typedef сохраняются в объявлениях выбранного профиля.

## Воспроизведение

Порядок генерации адаптеров, справки и выбранных нативных объявлений
приведён в [общем руководстве](../GROUPED_ADAPTERS.ru.md#справка-и-воспроизведение).
Проверка C-прототипов после сборки выбранного native-профиля, из корня LMX:

```sh
python3 docs/core_catalog/tools/check_nnabla_native.py --project . \
  --archive /path/to/build/liblmx_nnabla_c_runtime.a \
  --include /path/to/build/c99_view/include \
  --include third_party/lmx_c99_compact/extensions/nnabla_c_runtime/include \
  --work build/nnabla-native-check \
  --report build/nnabla-native-check.json
```

Пути к native `.a` и generated include берутся из фактической CMake-сборки.
Генерация пересчитывает производные индексы и статистику по сохранённым
исходным декларациям. Поиск по заглушкам сохраняется в карточках методов;
неподдерживаемые entry получают источник и причину отсутствия вызываемого тела.
