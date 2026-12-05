# Кадры и анимация

Кадры и анимация — библиотеки gifdec, jo_gif, LibNSGIF, libwebp, msf_gif и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | У WebPDemuxInternal: описание байтов WebP, разрешение частичного входа, выходное состояние разбора и версия ABI — в порядке arg1…arg4. |
| `gif`, `dmux`, `state` | Действующее состояние анимации, декодера или контейнера. |
| `data`, `size`, `buffer` | Входные/выходные данные контейнера либо пиксели кадра; pitchInBytes задаёт шаг строки пикселей. |
| `frame`, `frame_new`, `frame_number`, `iter`, `chunk_number`, `fourcc` | Номер кадра/части, идентификатор части и место для её описания или количества. |
| `delay_cs`, `delay_default`, `delay_min`, `disposal` | Длительность кадра в сотых долях секунды, повторение анимации и способ замены предыдущего кадра. |
| `table`, `entries`, `color`, `bitmap_fmt`, `bitmap_vt`, `feature` | Палитра, формат пикселей, настройки качества/контейнера и способ владения копируемыми данными. |
| `gif_out`, `area`, `err` | Приёмник записи или места для результата, области изменения и кода ошибки. |

- [`image\WebPDemux`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2040)
- [`image\WebPDemuxDelete`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2052)
- [`image\WebPDemuxGetChunk`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2064)
- [`image\WebPDemuxGetFrame`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2079)
- [`image\WebPDemuxGetI`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2093)
- [`image\WebPDemuxInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2106)
- [`image\WebPDemuxNextChunk`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2121)
- [`image\WebPDemuxNextFrame`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2133)
- [`image\WebPDemuxPartial`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2145)
- [`image\WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2158)
- [`image\WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2170)
- [`image\WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2182)
- [`image\WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2194)
- [`image\WebPGetDemuxVersion`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1313)
- [`image\gd_close_gif`](../../docs/core_catalog/bindings/graphics_gifdec.lm3#L63)
- [`image\gd_get_frame`](../../docs/core_catalog/bindings/graphics_gifdec.lm3#L75)
- [`image\gd_is_bgcolor`](../../docs/core_catalog/bindings/graphics_gifdec.lm3#L87)
- [`image\gd_render_frame`](../../docs/core_catalog/bindings/graphics_gifdec.lm3#L112)
- [`image\gd_rewind`](../../docs/core_catalog/bindings/graphics_gifdec.lm3#L125)
- [`image\nsgif_create`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L135) — Создать объект NSGIF.
- [`image\nsgif_data_complete`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L149) — Сообщить libnsgif, что все данные GIF переданы.
- [`image\nsgif_data_scan`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L161) — Просканировать исходные данные изображения.
- [`image\nsgif_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L175) — Освободить объект NSGIF.
- [`image\nsgif_frame_prepare`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L201) — Подготовить показ кадра.
- [`image\nsgif_get_frame_info`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L216) — Получить сведения о GIF из объекта nsgif_t.
- [`image\nsgif_get_info`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L229) — Получить сведения о GIF из объекта nsgif_t.
- [`image\nsgif_global_palette`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L241) — Получить глобальную цветовую палитру.
- [`image\nsgif_local_palette`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L255) — Получить локальную цветовую палитру кадра.
- [`image\nsgif_reset`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L270) — Сбросить анимацию GIF.
- [`image\nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L282) — Настроить обработку небольших задержек кадров.
- [`image\nsgif_str_disposal`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L296) — Преобразовать способ удаления кадра в строку.
- [`image\nsgif_strerror`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L308) — Преобразовать код ошибки в строку.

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `gif`, `handle` | Действующее состояние анимации, декодера или контейнера. |
| `width`, `height` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `rgba`, `pixelData`, `pitchInBytes` | Входные/выходные данные контейнера либо пиксели кадра; pitchInBytes задаёт шаг строки пикселей. |
| `centiSecondsPerFrame`, `delayCsec`, `repeat` | Длительность кадра в сотых долях секунды, повторение анимации и способ замены предыдущего кадра. |
| `quality`, `localPalette`, `palSize` | Палитра, формат пикселей, настройки качества/контейнера и способ владения копируемыми данными. |
| `filePointer`, `filename`, `func`, `result` | Приёмник записи или места для результата, области изменения и кода ошибки. |

- [`image\jo_gif_end`](../../docs/core_catalog/bindings/media_jo_gif.lm3#L36)
- [`image\jo_gif_frame`](../../docs/core_catalog/bindings/media_jo_gif.lm3#L48)
- [`image\jo_gif_start`](../../docs/core_catalog/bindings/media_jo_gif.lm3#L63)
- [`image\msf_gif_begin`](../../docs/core_catalog/bindings/graphics_msf_gif.lm3#L72)
- [`image\msf_gif_begin_to_file`](../../docs/core_catalog/bindings/graphics_msf_gif.lm3#L86)
- [`image\msf_gif_end`](../../docs/core_catalog/bindings/graphics_msf_gif.lm3#L102)
- [`image\msf_gif_end_to_file`](../../docs/core_catalog/bindings/graphics_msf_gif.lm3#L114)
- [`image\msf_gif_frame`](../../docs/core_catalog/bindings/graphics_msf_gif.lm3#L126)
- [`image\msf_gif_frame_to_file`](../../docs/core_catalog/bindings/graphics_msf_gif.lm3#L142)
- [`image\msf_gif_free`](../../docs/core_catalog/bindings/graphics_msf_gif.lm3#L158)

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `webp_data`, `src`, `dst` | Описание массива байтов WebP; src читается при копировании, dst получает собственную копию. Clear освобождает данные выбранного описания. |

- [`image\WebPDataClear`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1793)
- [`image\WebPDataCopy`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1805)
- [`image\WebPDataInit`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1818)

<a id="family-animation-container"></a>
### Кадры и части контейнера WebP

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | WebPMuxCreateInternal получает входной bitstream, флаг копирования данных и версию ABI. У WebPNewInternal единственный arg1 — версия ABI. |
| `mux` | Действующее состояние анимации, декодера или контейнера. |
| `width`, `height` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `bitstream`, `chunk_data`, `assembled_data` | Входные/выходные данные контейнера либо пиксели кадра; pitchInBytes задаёт шаг строки пикселей. |
| `frame`, `nth`, `fourcc`, `id`, `num_elements` | Номер кадра/части, идентификатор части и место для её описания или количества. |
| `params`, `flags`, `copy_data` | Палитра, формат пикселей, настройки качества/контейнера и способ владения копируемыми данными. |

- [`image\WebPGetMuxVersion`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1325)
- [`image\WebPMuxAssemble`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2751)
- [`image\WebPMuxCreate`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2764)
- [`image\WebPMuxCreateInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2777)
- [`image\WebPMuxDelete`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2791)
- [`image\WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2803)
- [`image\WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2816)
- [`image\WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2829)
- [`image\WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2842)
- [`image\WebPMuxGetChunk`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2856)
- [`image\WebPMuxGetFeatures`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2870)
- [`image\WebPMuxGetFrame`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2883)
- [`image\WebPMuxNew`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2897)
- [`image\WebPMuxNumChunks`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2908)
- [`image\WebPMuxPushFrame`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2922)
- [`image\WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2936)
- [`image\WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2949)
- [`image\WebPMuxSetChunk`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2963)
- [`image\WebPMuxSetImage`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2978)
- [`image\WebPNewInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2992)

<a id="family-animation-frame"></a>
### Рисование прямоугольной рамки

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `oc` | Холст назначения. |
| `x`, `y`, `w`, `h` | Левый верхний угол рамки, её ширина и высота в пикселях. |
| `color` | Упакованный цвет рамки. |
| `thiccness` | Толщина рамки в пикселях. |

- [`image\olivec_frame`](../../docs/core_catalog/bindings/graphics_olive.lm3#L312)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
