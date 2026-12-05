# Ввод и вывод

Ввод и вывод — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io`.

Ввод-вывод связывает программу с потоком данных или устройством. Сначала открывают источник или назначение, затем читают и записывают блоки, учитывая фактически переданное число байтов; после работы ресурс закрывают.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L4874) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L5963) — Начать асинхронное чтение.
- [`io\ReadIO`](../../docs/core_catalog/bindings/io.lm2#L5964) — Прочитать данные из источника.
- [`io\ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L5965)
- [`io\ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L5966)
- [`io\ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L5967)
- [`io\ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L5968)
- [`io\ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L5969)
- [`io\ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L5970)
- [`io\ReadS8`](../../docs/core_catalog/bindings/io.lm2#L5971)
- [`io\ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L5972)
- [`io\ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L5973)
- [`io\ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L5974)
- [`io\ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L5975)
- [`io\ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L5976)
- [`io\ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L5977)
- [`io\ReadU8`](../../docs/core_catalog/bindings/io.lm2#L5978)

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `context`, `asyncio`, `dst` | Открытый поток назначения; FlushIO передаёт накопленные данные нижележащему потоку. |
| `ptr`, `offset`, `size` | Ptr содержит size входных байтов. AsyncIO записывает их по смещению offset в байтах; WriteIO — с текущей позиции, возвращая число записанных байтов. |
| `value` | Записываемое число передаётся значением; U/S, разрядность и BE/LE в имени выбирают его двоичное представление. |
| `queue`, `userdata` | Queue получает результат и userdata. Буфер ptr сохраняют до завершения асинхронной записи. |

- [`io\FlushIO`](../../docs/core_catalog/bindings/io.lm2#L5947)
- [`io\WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L5985) — Начать асинхронную запись.
- [`io\WriteIO`](../../docs/core_catalog/bindings/io.lm2#L5986) — Записать данные в поток `SDL_IOStream`.
- [`io\WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L5987)
- [`io\WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L5988)
- [`io\WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L5989)
- [`io\WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L5990)
- [`io\WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L5991)
- [`io\WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L5992)
- [`io\WriteS8`](../../docs/core_catalog/bindings/io.lm2#L5993)
- [`io\WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L5994)
- [`io\WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L5995)
- [`io\WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L5996)
- [`io\WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L5997)
- [`io\WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L5998)
- [`io\WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L5999)
- [`io\WriteU8`](../../docs/core_catalog/bindings/io.lm2#L6000)

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

Открытие выбирает источник или назначение и создаёт состояние последующих операций.

| Аргументы | Назначение и применение |
| --- | --- |
| `asyncio`, `context` | Открытый поток для закрытия, запроса размера или позиции. Size и Tell возвращают байты. |
| `userdata`, `iface` | OpenIO получает таблицу операций SDL_IOStreamInterface и данные, передаваемые её обработчикам. В CloseAsyncIO userdata возвращается вместе с результатом. |
| `offset`, `whence` | SeekIO перемещает позицию на offset байтов относительно начала, текущей позиции или конца, выбранных whence. |
| `flush`, `queue` | CloseAsyncIO отправляет результат закрытия в queue; flush включает сброс данных на постоянное хранение перед закрытием. |

- [`io\CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L5943) — Закрыть объект асинхронного ввода-вывода и освободить его ресурсы.
- [`io\CloseIO`](../../docs/core_catalog/bindings/io.lm2#L5944) — Закрыть и освободить структуру `SDL_IOStream`.
- [`io\GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L5949) — Получить размер потока данных `SDL_AsyncIO`.
- [`io\GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L5951)
- [`io\OpenIO`](../../docs/core_catalog/bindings/io.lm2#L5962) — Создать пользовательский `SDL_IOStream`.
- [`io\SeekIO`](../../docs/core_catalog/bindings/io.lm2#L5981)
- [`io\TellIO`](../../docs/core_catalog/bindings/io.lm2#L5983)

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

- [`io\AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L5942) — Создать `SDL_AsyncIO` для чтения и/или записи именованного файла.
- [`io\IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L5953) — Подготовить буфер памяти только для чтения к использованию через `SDL_IOStream`.
- [`io\IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L5954) — Создать `SDL_IOStream` на динамически выделенной памяти.
- [`io\IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L5955) — Создать `SDL_IOStream` для чтения и/или записи именованного файла.
- [`io\IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L5956) — Подготовить буфер памяти для чтения и записи к использованию через `SDL_IOStream`.
- [`io\IOprintf`](../../docs/core_catalog/bindings/io.lm2#L5957)
- [`io\IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L5958)
- [`io\LoadFile`](../../docs/core_catalog/bindings/io.lm2#L5959) — Загрузить все данные файла по пути.
- [`io\LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L5960) — Асинхронно загрузить все данные файла по пути.
- [`io\LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L5961)
- [`io\SaveFile`](../../docs/core_catalog/bindings/io.lm2#L5979) — Сохранить все данные в файл по заданному пути.
- [`io\SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L5980)
- [`io\SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5982) — Разбудить потоки, ожидающие в `SDL_WaitAsyncIOResult()`.
- [`io\WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L5984)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Создаёт очередь AsyncIO для отправки операций и получения их результатов.

- [`io\CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5945) — Создать очередь задач для отслеживания нескольких операций ввода-вывода.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Queue — очередь, созданная SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue освобождает её.

- [`io\DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5946) — Удалить ранее созданную очередь асинхронных задач ввода-вывода.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | IOStream, у которого запрашиваются свойства или состояние последней операции. |
| `queue`, `outcome` | GetAsyncIOResult без ожидания извлекает готовый результат из queue и записывает его в outcome; результат bool сообщает, получен ли он. |

- [`io\GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L5948)
- [`io\GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L5950)
- [`io\GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L5952)

<a id="base-output"></a>
## Вывод и диагностика

| Метод | Действие |
| --- | --- |
| `print` | Вывести переданные значения по контракту вывода. |
| `log`, `error` | Записать наблюдение или диагностику по выбранному контракту. |

[Все группы операторов](../operators.ru.md)
