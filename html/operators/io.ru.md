# Ввод и вывод

Ввод и вывод — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io`.

Ввод-вывод связывает программу с потоком данных или устройством. Сначала открывают источник или назначение, затем читают и записывают блоки, учитывая фактически переданное число байтов; после работы ресурс закрывают.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Устройства](io-device.ru.md) — `io\device`.
- [Устройства ввода](io-input.ru.md) — `io\input`.

## Содержание

- [Чтение](#purpose-reading)
- [Запись](#purpose-writing)
- [Открытие, устройства и параметры](#purpose-devices)
- [Асинхронные операции и результаты](#purpose-async)

<a id="purpose-reading"></a>
## Чтение

Чтение возвращает данные и фактически полученную длину; конец входа и ошибка обрабатываются по результату метода.

| Аргументы | Назначение и применение |
| --- | --- |
| `asyncio`, `context`, `src` | Открытый поток для чтения; AsyncIO выполняет операцию через очередь, IOStream — непосредственно. |
| `ptr`, `offset`, `size` | Ptr — выходной буфер на size байтов. Offset задаёт позицию AsyncIO в байтах; ReadIO читает с текущей позиции и возвращает число прочитанных байтов. |
| `value` | Выход для одного числа. Суффикс U/S задаёт знак, число — разрядность, BE/LE — порядок байтов входа. |
| `queue`, `userdata` | Queue получает результат асинхронной операции вместе с userdata; выходной буфер сохраняют до завершения операции. |

- [`io\SDL_ReadAsyncIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52552) — Начать асинхронное чтение.
- [`io\SDL_ReadIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52569) — Прочитать данные из источника.
- [`io\SDL_ReadS16BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52597)
- [`io\SDL_ReadS16LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52610)
- [`io\SDL_ReadS32BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52623)
- [`io\SDL_ReadS32LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52636)
- [`io\SDL_ReadS64BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52649)
- [`io\SDL_ReadS64LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52662)
- [`io\SDL_ReadS8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52675)
- [`io\SDL_ReadU16BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52739)
- [`io\SDL_ReadU16LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52752)
- [`io\SDL_ReadU32BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52765)
- [`io\SDL_ReadU32LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52778)
- [`io\SDL_ReadU64BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52791)
- [`io\SDL_ReadU64LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52804)
- [`io\SDL_ReadU8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52817)

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `context`, `asyncio`, `dst` | Открытый поток назначения; FlushIO передаёт накопленные данные нижележащему потоку. |
| `ptr`, `offset`, `size` | Ptr содержит size входных байтов. AsyncIO записывает их по смещению offset в байтах; WriteIO — с текущей позиции, возвращая число записанных байтов. |
| `value` | Записываемое число передаётся значением; U/S, разрядность и BE/LE в имени выбирают его двоичное представление. |
| `queue`, `userdata` | Queue получает результат и userdata. Буфер ptr сохраняют до завершения асинхронной записи. |

- [`io\SDL_FlushIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45915)
- [`io\SDL_WriteAsyncIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56982) — Начать асинхронную запись.
- [`io\SDL_WriteIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56999) — Записать данные в поток `SDL_IOStream`.
- [`io\SDL_WriteS16BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57013)
- [`io\SDL_WriteS16LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57026)
- [`io\SDL_WriteS32BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57039)
- [`io\SDL_WriteS32LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57052)
- [`io\SDL_WriteS64BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57065)
- [`io\SDL_WriteS64LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57078)
- [`io\SDL_WriteS8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57091)
- [`io\SDL_WriteU16BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57155)
- [`io\SDL_WriteU16LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57168)
- [`io\SDL_WriteU32BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57181)
- [`io\SDL_WriteU32LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57194)
- [`io\SDL_WriteU64BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57207)
- [`io\SDL_WriteU64LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57220)
- [`io\SDL_WriteU8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57233)

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

Открытие выбирает источник или назначение и создаёт состояние последующих операций.

| Аргументы | Назначение и применение |
| --- | --- |
| `asyncio`, `context` | Открытый поток для закрытия, запроса размера или позиции. Size и Tell возвращают байты. |
| `userdata`, `iface` | OpenIO получает таблицу операций SDL_IOStreamInterface и данные, передаваемые её обработчикам. В CloseAsyncIO userdata возвращается вместе с результатом. |
| `offset`, `whence` | SeekIO перемещает позицию на offset байтов относительно начала, текущей позиции или конца, выбранных whence. |
| `flush`, `queue` | CloseAsyncIO отправляет результат закрытия в queue; flush включает сброс данных на постоянное хранение перед закрытием. |

- [`io\SDL_CloseAsyncIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44174) — Закрыть объект асинхронного ввода-вывода и освободить его ресурсы.
- [`io\SDL_CloseIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44237) — Закрыть и освободить структуру `SDL_IOStream`.
- [`io\SDL_GetAsyncIOSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46402) — Получить размер потока данных `SDL_AsyncIO`.
- [`io\SDL_GetIOSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48123)
- [`io\SDL_OpenIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52151) — Создать пользовательский `SDL_IOStream`.
- [`io\SDL_SeekIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53898)
- [`io\SDL_TellIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56245)

<a id="purpose-async"></a>
## Асинхронные операции и результаты

Отправленная операция завершается позже; её результат получают через очередь или предусмотренное уведомление.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `file`, `mode` | File — путь; mode выбирает чтение/запись при открытии. LoadFile возвращает новый буфер, SaveFile записывает предоставленные данные. |
| `mem`, `size` | IOFromMem использует переданный буфер на size байтов для чтения и записи; IOFromConstMem открывает его для чтения. Внешняя память остаётся доступной до закрытия потока. |
| `context`, `fmt`, `varargs`, `ap` | IOprintf/IOvprintf записывают форматированный текст в context. Fmt — формат, varargs или ap — соответствующие значения. |
| `src`, `closeio` | Поток для LoadFile_IO/SaveFile_IO; closeio выбирает его закрытие после операции. |
| `datasize`, `data` | В SaveFile data и datasize задают входные байты и их число. В LoadFile datasize — выходной указатель, получающий длину нового буфера. |
| `queue`, `userdata`, `outcome`, `timeoutMS` | Очередь получает асинхронные операции; outcome принимает результат ожидания, включая userdata. TimeoutMS задаёт миллисекунды; -1 — ожидание без предела. SignalAsyncIOQueue прерывает ожидание. |

- [`io\SDL_AsyncIOFromFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43586) — Создать `SDL_AsyncIO` для чтения и/или записи именованного файла.
- [`io\SDL_IOFromConstMem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51155) — Подготовить буфер памяти только для чтения к использованию через `SDL_IOStream`.
- [`io\SDL_IOFromDynamicMem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51168) — Создать `SDL_IOStream` на динамически выделенной памяти.
- [`io\SDL_IOFromFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51179) — Создать `SDL_IOStream` для чтения и/или записи именованного файла.
- [`io\SDL_IOFromMem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51192) — Подготовить буфер памяти для чтения и записи к использованию через `SDL_IOStream`.
- [`io\SDL_IOprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51205)
- [`io\SDL_IOvprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51219)
- [`io\SDL_LoadFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51484) — Загрузить все данные файла по пути.
- [`io\SDL_LoadFileAsync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51497) — Асинхронно загрузить все данные файла по пути.
- [`io\SDL_LoadFile_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51511)
- [`io\SDL_SaveFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53804) — Сохранить все данные в файл по заданному пути.
- [`io\SDL_SaveFile_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53818)
- [`io\SDL_SignalAsyncIOQueue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55961) — Разбудить потоки, ожидающие в `SDL_WaitAsyncIOResult()`.
- [`io\SDL_WaitAsyncIOResult`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56745)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Создаёт очередь AsyncIO для отправки операций и получения их результатов.

- [`io\SDL_CreateAsyncIOQueue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44534) — Создать очередь задач для отслеживания нескольких операций ввода-вывода.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Queue — очередь, созданная SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue освобождает её.

- [`io\SDL_DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45222) — Удалить ранее созданную очередь асинхронных задач ввода-вывода.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | IOStream, у которого запрашиваются свойства или состояние последней операции. |
| `queue`, `outcome` | GetAsyncIOResult без ожидания извлекает готовый результат из queue и записывает его в outcome; результат bool сообщает, получен ли он. |

- [`io\SDL_GetAsyncIOResult`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46389)
- [`io\SDL_GetIOProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48111)
- [`io\SDL_GetIOStatus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48135)

<a id="base-output"></a>
## Вывод и диагностика

| Метод | Действие |
| --- | --- |
| `print` | Вывести переданные значения по контракту вывода. |
| `log`, `error` | Записать наблюдение или диагностику по выбранному контракту. |

[Все группы операторов](../operators.ru.md)
