# Ввод и вывод

Ввод и вывод — библиотека SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `io`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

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

- [`io\SDL_ReadAsyncIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5710) — Начать асинхронное чтение.
- [`io\SDL_ReadIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5714) — Прочитать данные из источника.
- [`io\SDL_ReadS16BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5719)
- [`io\SDL_ReadS16LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5720)
- [`io\SDL_ReadS32BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5721)
- [`io\SDL_ReadS32LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5722)
- [`io\SDL_ReadS64BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5723)
- [`io\SDL_ReadS64LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5724)
- [`io\SDL_ReadS8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5725)
- [`io\SDL_ReadU16BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5729)
- [`io\SDL_ReadU16LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5730)
- [`io\SDL_ReadU32BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5731)
- [`io\SDL_ReadU32LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5732)
- [`io\SDL_ReadU64BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5733)
- [`io\SDL_ReadU64LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5734)
- [`io\SDL_ReadU8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5735)

<a id="purpose-writing"></a>
## Запись

- [`io\SDL_FlushIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4931)
- [`io\SDL_WriteAsyncIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6162) — Начать асинхронную запись.
- [`io\SDL_WriteIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6166) — Записать данные в поток `SDL_IOStream`.
- [`io\SDL_WriteS16BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6170)
- [`io\SDL_WriteS16LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6171)
- [`io\SDL_WriteS32BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6172)
- [`io\SDL_WriteS32LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6173)
- [`io\SDL_WriteS64BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6174)
- [`io\SDL_WriteS64LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6175)
- [`io\SDL_WriteS8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6176)
- [`io\SDL_WriteU16BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6180)
- [`io\SDL_WriteU16LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6181)
- [`io\SDL_WriteU32BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6182)
- [`io\SDL_WriteU32LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6183)
- [`io\SDL_WriteU64BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6184)
- [`io\SDL_WriteU64LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6185)
- [`io\SDL_WriteU8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6186)

<a id="purpose-devices"></a>
## Открытие, устройства и параметры

- [`io\SDL_CloseAsyncIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4748) — Закрыть объект асинхронного ввода-вывода и освободить его ресурсы.
- [`io\SDL_CloseIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4753) — Закрыть и освободить структуру `SDL_IOStream`.
- [`io\SDL_GetAsyncIOSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5031) — Получить размер потока данных `SDL_AsyncIO`.
- [`io\SDL_GetIOSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5180)
- [`io\SDL_OpenIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5653) — Создать пользовательский `SDL_IOStream`.
- [`io\SDL_SeekIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5861)
- [`io\SDL_TellIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6076)

<a id="purpose-async"></a>
## Асинхронные операции и результаты

- [`io\SDL_AsyncIOFromFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4667) — Создать `SDL_AsyncIO` для чтения и/или записи именованного файла.
- [`io\SDL_CreateAsyncIOQueue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4782) — Создать очередь задач для отслеживания нескольких операций ввода-вывода.
- [`io\SDL_DestroyAsyncIOQueue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4857) — Удалить ранее созданную очередь асинхронных задач ввода-вывода.
- [`io\SDL_GetAsyncIOResult`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5030)
- [`io\SDL_GetIOProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5179)
- [`io\SDL_GetIOStatus`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5181)
- [`io\SDL_IOFromConstMem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5472) — Подготовить буфер памяти только для чтения к использованию через `SDL_IOStream`.
- [`io\SDL_IOFromDynamicMem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5473) — Создать `SDL_IOStream` на динамически выделенной памяти.
- [`io\SDL_IOFromFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5474) — Создать `SDL_IOStream` для чтения и/или записи именованного файла.
- [`io\SDL_IOFromMem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5475) — Подготовить буфер памяти для чтения и записи к использованию через `SDL_IOStream`.
- [`io\SDL_IOprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5476)
- [`io\SDL_IOvprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5477)
- [`io\SDL_LoadFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5563) — Загрузить все данные файла по пути.
- [`io\SDL_LoadFileAsync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5564) — Асинхронно загрузить все данные файла по пути.
- [`io\SDL_LoadFile_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5565)
- [`io\SDL_SaveFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5854) — Сохранить все данные в файл по заданному пути.
- [`io\SDL_SaveFile_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5855)
- [`io\SDL_SignalAsyncIOQueue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6033) — Разбудить потоки, ожидающие в `SDL_WaitAsyncIOResult()`.
- [`io\SDL_WaitAsyncIOResult`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6143)

<a id="base-output"></a>
## Вывод и диагностика

| Метод | Действие |
| --- | --- |
| `print` | Вывести переданные значения по контракту вывода. |
| `log`, `error` | Записать наблюдение или диагностику по выбранному контракту. |

[Все группы операторов](../operators.ru.md)
