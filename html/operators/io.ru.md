# Ввод и вывод

Ввод и вывод — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `io`.

Ввод-вывод связывает программу с потоком данных или устройством. Сначала открывают источник или назначение, затем читают и записывают блоки, учитывая фактически переданное число байтов; после работы ресурс закрывают.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/io.lm2#L4363) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`io\ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4530) — Начать асинхронное чтение.
- [`io\ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4548) — Прочитать данные из источника.
- [`io\ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4744)
- [`io\ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4749)
- [`io\ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4754)
- [`io\ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4759)
- [`io\ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4764)
- [`io\ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4769)
- [`io\ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4774)
- [`io\ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4779)
- [`io\ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4784)
- [`io\ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4789)
- [`io\ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4794)
- [`io\ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4799)
- [`io\ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4804)
- [`io\ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4809)

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

| Аргументы | Назначение и применение |
| --- | --- |
| `context`, `asyncio`, `dst` | Открытый поток назначения; FlushIO передаёт накопленные данные нижележащему потоку. |
| `ptr`, `offset`, `size` | Ptr содержит size входных байтов. AsyncIO записывает их по смещению offset в байтах; WriteIO — с текущей позиции, возвращая число записанных байтов. |
| `value` | Записываемое число передаётся значением; U/S, разрядность и BE/LE в имени выбирают его двоичное представление. |
| `queue`, `userdata` | Queue получает результат и userdata. Буфер ptr сохраняют до завершения асинхронной записи. |

- [`io\FlushIO`](../../docs/core_catalog/bindings/io.lm2#L4637)
- [`io\WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4535) — Начать асинхронную запись.
- [`io\WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4553) — Записать данные в поток `SDL_IOStream`.
- [`io\WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4384)
- [`io\WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4389)
- [`io\WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4394)
- [`io\WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4399)
- [`io\WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4404)
- [`io\WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4409)
- [`io\WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4414)
- [`io\WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4419)
- [`io\WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4424)
- [`io\WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4429)
- [`io\WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4434)
- [`io\WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4439)
- [`io\WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4444)
- [`io\WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4449)

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

Открытие выбирает источник или назначение и создаёт состояние последующих операций.

| Аргументы | Назначение и применение |
| --- | --- |
| `asyncio`, `context` | Открытый поток для закрытия, запроса размера или позиции. Size и Tell возвращают байты. |
| `userdata`, `iface` | OpenIO получает таблицу операций SDL_IOStreamInterface и данные, передаваемые её обработчикам. В CloseAsyncIO userdata возвращается вместе с результатом. |
| `offset`, `whence` | SeekIO перемещает позицию на offset байтов относительно начала, текущей позиции или конца, выбранных whence. |
| `flush`, `queue` | CloseAsyncIO отправляет результат закрытия в queue; flush включает сброс данных на постоянное хранение перед закрытием. |

- [`io\CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4372) — Закрыть объект асинхронного ввода-вывода и освободить его ресурсы.
- [`io\CloseIO`](../../docs/core_catalog/bindings/io.lm2#L4632) — Закрыть и освободить структуру `SDL_IOStream`.
- [`io\GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L4622) — Получить размер потока данных `SDL_AsyncIO`.
- [`io\GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L4647)
- [`io\OpenIO`](../../docs/core_catalog/bindings/io.lm2#L4707) — Создать пользовательский `SDL_IOStream`.
- [`io\SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4462)
- [`io\TellIO`](../../docs/core_catalog/bindings/io.lm2#L4657)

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

- [`io\AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4679) — Создать `SDL_AsyncIO` для чтения и/или записи именованного файла.
- [`io\IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4591) — Подготовить буфер памяти только для чтения к использованию через `SDL_IOStream`.
- [`io\IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L4611) — Создать `SDL_IOStream` на динамически выделенной памяти.
- [`io\IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4684) — Создать `SDL_IOStream` для чтения и/или записи именованного файла.
- [`io\IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4596) — Подготовить буфер памяти для чтения и записи к использованию через `SDL_IOStream`.
- [`io\IOprintf`](../../docs/core_catalog/bindings/io.lm2#L4488)
- [`io\IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4514)
- [`io\LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4668) — Загрузить все данные файла по пути.
- [`io\LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4696) — Асинхронно загрузить все данные файла по пути.
- [`io\LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4475)
- [`io\SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4565) — Сохранить все данные в файл по заданному пути.
- [`io\SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4579)
- [`io\SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4722) — Разбудить потоки, ожидающие в `SDL_WaitAsyncIOResult()`.
- [`io\WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4501)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Без аргументов. Создаёт очередь AsyncIO для отправки операций и получения их результатов.

- [`io\CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4606) — Создать очередь задач для отслеживания нескольких операций ввода-вывода.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

Queue — очередь, созданная SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue освобождает её.

- [`io\DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4717) — Удалить ранее созданную очередь асинхронных задач ввода-вывода.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | IOStream, у которого запрашиваются свойства или состояние последней операции. |
| `queue`, `outcome` | GetAsyncIOResult без ожидания извлекает готовый результат из queue и записывает его в outcome; результат bool сообщает, получен ли он. |

- [`io\GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4733)
- [`io\GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L4642)
- [`io\GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L4652)

<a id="base-output"></a>
## Вывод и диагностика

| Метод | Действие |
| --- | --- |
| `print` | Вывести переданные значения по контракту вывода. |
| `log`, `error` | Записать наблюдение или диагностику по выбранному контракту. |

[Все группы операторов](../operators.ru.md)
