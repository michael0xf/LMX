# Кадры и анимация

Кадры и анимация — библиотеки gifdec, jo_gif, LibNSGIF, libwebp, msf_gif и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gifdec | [Справка](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_gifdec.lm3) | Декодирование кадров GIF и композиция RGB-изображений с использованием действующего декодера и его текущей палитры. |
| msf_gif | [Справка](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_msf_gif.lm3) | Кодирование кадров анимированного GIF в буферы с явным освобождением кодера и результата. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_olive.lm3) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| jo_gif | [Справка](../../docs/core_catalog/bindings/media_jo_gif.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_jo_gif.lm3) | Запись изображений и анимации в GIF. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_libwebp.lm3) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSGIF | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3) | Сканирование и декодирование анимированного GIF с различением общей палитры и палитр отдельных кадров. |

<a id="purpose-animation"></a>
## Кадры и анимация

Анимация объединяет кадры, их длительность и правила обновления общего изображения. При чтении переходите по кадрам и учитывайте палитру; при записи сначала создайте последовательность, добавьте кадры и завершите поток.

<a id="family-animation-read"></a>
### Разбор кадров и частей анимации

- `image\WebPDemux`
- `image\WebPDemuxDelete`
- `image\WebPDemuxGetChunk`
- `image\WebPDemuxGetFrame`
- `image\WebPDemuxGetI`
- `image\WebPDemuxInternal`
- `image\WebPDemuxNextChunk`
- `image\WebPDemuxNextFrame`
- `image\WebPDemuxPartial`
- `image\WebPDemuxPrevChunk`
- `image\WebPDemuxPrevFrame`
- `image\WebPDemuxReleaseChunkIterator`
- `image\WebPDemuxReleaseIterator`
- `image\WebPGetDemuxVersion`
- `image\gd_close_gif`
- `image\gd_get_frame`
- `image\gd_is_bgcolor`
- `image\gd_render_frame`
- `image\gd_rewind`
- `image\nsgif_create` — Создать объект NSGIF.
- `image\nsgif_data_complete` — Сообщить libnsgif, что все данные GIF переданы.
- `image\nsgif_data_scan` — Просканировать исходные данные изображения.
- `image\nsgif_destroy` — Освободить объект NSGIF.
- `image\nsgif_frame_prepare` — Подготовить показ кадра.
- `image\nsgif_get_frame_info` — Получить сведения о GIF из объекта nsgif_t.
- `image\nsgif_get_info` — Получить сведения о GIF из объекта nsgif_t.
- `image\nsgif_global_palette` — Получить глобальную цветовую палитру.
- `image\nsgif_local_palette` — Получить локальную цветовую палитру кадра.
- `image\nsgif_reset` — Сбросить анимацию GIF.
- `image\nsgif_set_frame_delay_behaviour` — Настроить обработку небольших задержек кадров.
- `image\nsgif_str_disposal` — Преобразовать способ удаления кадра в строку.
- `image\nsgif_strerror` — Преобразовать код ошибки в строку.

<a id="example-capi_f3edcc8f2606fd75"></a>
#### Пример: `image\gd_is_bgcolor`

Распознавание фонового цвета палитры [10, 20, 30].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_gifdec\capi_f3edcc8f2606fd75(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `gif` | Живой `gd_GIF`, в активной палитре которого запись `bgindex` содержит RGB-байты `[10,20,30]`. |
| `color` | Три доступных для чтения байта `uint8_t`: `[10,20,30]`. |

Условия примера:

- Декодер и активная палитра должны оставаться живыми. Не подставляйте цвет из другой палитры.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx#L64)

<a id="example-capi_7824027916fd19fc"></a>
#### Пример: `image\nsgif_local_palette`

Корректный кадр с одной общей палитрой сообщает об отсутствии локальной.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libnsgif\capi_7824027916fd19fc(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `gif` | Живой `nsgif_t` после успешного сканирования полного однокадрового GIF с глобальной таблицей цветов и без локальной таблицы. |
| `frame` | `0` — Существующий первый кадр. |
| `table` | Доступный для записи массив из `NSGIF_MAX_COLOURS` нативных `uint32_t`, даже при ожидаемом отсутствии палитры в результате. |
| `entries` | Доступный для записи нативный `size_t`, установленный в контрольное значение 123. |

Условия примера:

- Входные байты разобранного GIF должны оставаться живыми во время обращения к палитре. Выберите существующий кадр, а не проверку выхода за границы.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx#L59) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx#L81)

<a id="family-animation-write"></a>
### Создание анимации

- `image\jo_gif_end`
- `image\jo_gif_frame`
- `image\jo_gif_start`
- `image\msf_gif_begin`
- `image\msf_gif_begin_to_file`
- `image\msf_gif_end`
- `image\msf_gif_end_to_file`
- `image\msf_gif_frame`
- `image\msf_gif_frame_to_file`
- `image\msf_gif_free`

<a id="example-capi_004a3b6330597532"></a>
#### Пример: `image\jo_gif_start`

Создание GIF 16 × 16, добавление кадра, завершение и проверка размеров заголовка GIF89a и конечного маркера.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_jo_gif\capi_004a3b6330597532(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `filename` | Путь с завершающим NUL к новому изолированному выходному файлу проверки, не к существующему пользовательскому документу. |
| `width` | `16` — Ширина кадра. |
| `height` | `16` — Высота кадра. |
| `repeat` | `0` — Бесконечное повторение по правилам используемого GIF API. |
| `palSize` | `32` — В объявлении параметр называется `palSize`, но реализация принимает число цветов; используйте 32 цвета. |

Условия примера:

- Требуется точное размещение полей возвращаемого по значению `jo_gif_t`; сохранённый план использует `NativeValue`.
- Проверка примера должна убедиться, что `fp` ненулевой, добавить один живой RGBA-кадр 16×16, ровно один раз завершить запись через `jo_gif_end` и затем прочитать закрытый выходной файл.
- Используемый кодировщик напрямую записывает байты размеров из нативных `short`, поэтому пример использует поддерживаемый профиль little-endian.
- После проверок пример удаляет только принадлежащий ему временный выходной файл.

В проверке примера ожидается: `16`.

[Пример на LMX](../../docs/core_catalog/bindings/media_jo_gif.help.lmx#L71) · [Тест на LMX](../../docs/core_catalog/bindings/media_jo_gif.help.lmx#L108)

<a id="example-capi_a98b7ab22c3a203c"></a>
#### Пример: `image\msf_gif_begin`

Начало GIF 16 × 16 и проверка сформированного заголовка логического экрана GIF89a.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_msf_gif\capi_a98b7ab22c3a203c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `handle` | Доступный для записи `MsfGifState`, заполненный нулями и ещё не владеющий активным кодированием. |
| `width` | `16` — Ширина логического экрана. |
| `height` | `16` — Высота логического экрана. |

Условия примера:

- Пример владеет кодировщиком и завершает его через `msf_gif_end`, затем освобождает возвращённый буфер через `msf_gif_free`.
- Используемый заголовок записывает байты ширины и высоты из нативных целых, поэтому эта побайтовая проверка требует поддерживаемого нативного профиля little-endian.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx#L60) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_msf_gif.help.lmx#L92)

<a id="family-animation-data"></a>
### Память анимационных данных

- `image\WebPDataClear`
- `image\WebPDataCopy`
- `image\WebPDataInit`

<a id="family-animation-container"></a>
### Кадры и части контейнера WebP

- `image\WebPGetMuxVersion`
- `image\WebPMuxAssemble`
- `image\WebPMuxCreate`
- `image\WebPMuxCreateInternal`
- `image\WebPMuxDelete`
- `image\WebPMuxDeleteChunk`
- `image\WebPMuxDeleteFrame`
- `image\WebPMuxGetAnimationParams`
- `image\WebPMuxGetCanvasSize`
- `image\WebPMuxGetChunk`
- `image\WebPMuxGetFeatures`
- `image\WebPMuxGetFrame`
- `image\WebPMuxNew`
- `image\WebPMuxNumChunks`
- `image\WebPMuxPushFrame`
- `image\WebPMuxSetAnimationParams`
- `image\WebPMuxSetCanvasSize`
- `image\WebPMuxSetChunk`
- `image\WebPMuxSetImage`
- `image\WebPNewInternal`

<a id="family-animation-frame"></a>
### Вывод кадра

- `image\olivec_frame`

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
