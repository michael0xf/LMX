# Ввод и вывод

Ввод и вывод — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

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

- `io\SDL_ReadAsyncIO` — Начать асинхронное чтение.
- `io\SDL_ReadIO` — Прочитать данные из источника.
- `io\SDL_ReadS16BE`
- `io\SDL_ReadS16LE`
- `io\SDL_ReadS32BE`
- `io\SDL_ReadS32LE`
- `io\SDL_ReadS64BE`
- `io\SDL_ReadS64LE`
- `io\SDL_ReadS8`
- `io\SDL_ReadU16BE`
- `io\SDL_ReadU16LE`
- `io\SDL_ReadU32BE`
- `io\SDL_ReadU32LE`
- `io\SDL_ReadU64BE`
- `io\SDL_ReadU64LE`
- `io\SDL_ReadU8`

<a id="purpose-writing"></a>
## Запись

Запись передаёт подготовленные данные и сообщает о выполненной части операции.

- `io\SDL_FlushIO`
- `io\SDL_WriteAsyncIO` — Начать асинхронную запись.
- `io\SDL_WriteIO` — Записать данные в поток `SDL_IOStream`.
- `io\SDL_WriteS16BE`
- `io\SDL_WriteS16LE`
- `io\SDL_WriteS32BE`
- `io\SDL_WriteS32LE`
- `io\SDL_WriteS64BE`
- `io\SDL_WriteS64LE`
- `io\SDL_WriteS8`
- `io\SDL_WriteU16BE`
- `io\SDL_WriteU16LE`
- `io\SDL_WriteU32BE`
- `io\SDL_WriteU32LE`
- `io\SDL_WriteU64BE`
- `io\SDL_WriteU64LE`
- `io\SDL_WriteU8`

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

Открытие выбирает источник или назначение и создаёт состояние последующих операций.

- `io\SDL_CloseAsyncIO` — Закрыть объект асинхронного ввода-вывода и освободить его ресурсы.
- `io\SDL_CloseIO` — Закрыть и освободить структуру `SDL_IOStream`.
- `io\SDL_GetAsyncIOSize` — Получить размер потока данных `SDL_AsyncIO`.
- `io\SDL_GetIOSize`
- `io\SDL_OpenIO` — Создать пользовательский `SDL_IOStream`.
- `io\SDL_SeekIO`
- `io\SDL_TellIO`

<a id="purpose-async"></a>
## Асинхронные операции и результаты

Отправленная операция завершается позже; её результат получают через очередь или предусмотренное уведомление.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `io\SDL_AsyncIOFromFile` — Создать `SDL_AsyncIO` для чтения и/или записи именованного файла.
- `io\SDL_IOFromConstMem` — Подготовить буфер памяти только для чтения к использованию через `SDL_IOStream`.
- `io\SDL_IOFromDynamicMem` — Создать `SDL_IOStream` на динамически выделенной памяти.
- `io\SDL_IOFromFile` — Создать `SDL_IOStream` для чтения и/или записи именованного файла.
- `io\SDL_IOFromMem` — Подготовить буфер памяти для чтения и записи к использованию через `SDL_IOStream`.
- `io\SDL_IOprintf`
- `io\SDL_IOvprintf`
- `io\SDL_LoadFile` — Загрузить все данные файла по пути.
- `io\SDL_LoadFileAsync` — Асинхронно загрузить все данные файла по пути.
- `io\SDL_LoadFile_IO`
- `io\SDL_SaveFile` — Сохранить все данные в файл по заданному пути.
- `io\SDL_SaveFile_IO`
- `io\SDL_SignalAsyncIOQueue` — Разбудить потоки, ожидающие в `SDL_WaitAsyncIOResult()`.
- `io\SDL_WaitAsyncIOResult`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `io\SDL_CreateAsyncIOQueue` — Создать очередь задач для отслеживания нескольких операций ввода-вывода.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `io\SDL_DestroyAsyncIOQueue` — Удалить ранее созданную очередь асинхронных задач ввода-вывода.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `io\SDL_GetAsyncIOResult`
- `io\SDL_GetIOProperties`
- `io\SDL_GetIOStatus`

<a id="base-output"></a>
## Вывод и диагностика

| Метод | Действие |
| --- | --- |
| `print` | Вывести переданные значения по контракту вывода. |
| `log`, `error` | Записать наблюдение или диагностику по выбранному контракту. |

[Все группы операторов](../operators.ru.md)
