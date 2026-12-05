# Буферы и задержки

Буферы и задержки — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Кольцевой буфер разделяет запись и чтение потока. Скользящее окно сохраняет последние отсчёты, а линия задержки возвращает их с заданным смещением. Размер объекта определяет доступную историю.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L5157) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-buffers"></a>
## Буферы и задержки


<a id="family-dsp-cbuffer"></a>
### Кольцевые буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_max_size`, `_max_read` | Вместимость кольца и максимальная длина непрерывного участка чтения в элементах. |
| `_v`, `_n` | Данные и число элементов: write копирует их в кольцо, read возвращает указатель на доступные элементы. |
| `_num_requested`, `_num_read` | Запрошенное число элементов и выходное фактически доступное число. |

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46219) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L46220) — Создать кольцевой буфер с заданной максимальной длиной хранилища.
- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L46221) — Создать кольцевой буфер с заданной ёмкостью и пределом числа одновременно читаемых элементов.
- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46222) — Удалить кольцевой буфер и освободить всю внутреннюю память.
- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L46223)
- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L46224)
- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L46225) — Получить максимальное число элементов для одного чтения.
- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L46226) — Получить максимальное число элементов буфера.
- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L46227) — Удалить один элемент из буфера и записать его значение по указателю `_v`.
- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L46228) — Вывести свойства кольцевого буфера в `stdout`.
- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L46229) — Записать один отсчёт в буфер.
- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L46230) — Получить указатель на линеаризованный массив буфера; он действителен до следующей операции с кольцевым буфером.
- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L46231) — Освободить `_n` отсчётов в буфере.
- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46232)
- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L46233) — Получить текущее число элементов буфера.
- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L46234) — Получить число свободных мест: `max_size - size`.
- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L46235) — Записать блок отсчётов в буфер.
- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46236) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L46237) — Создать кольцевой буфер с заданной максимальной длиной хранилища.
- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L46238) — Создать кольцевой буфер с заданной ёмкостью и пределом числа одновременно читаемых элементов.
- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46239) — Удалить кольцевой буфер и освободить всю внутреннюю память.
- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L46240)
- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L46241)
- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L46242) — Получить максимальное число элементов для одного чтения.
- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L46243) — Получить максимальное число элементов буфера.
- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L46244) — Удалить один элемент из буфера и записать его значение по указателю `_v`.
- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L46245) — Вывести свойства кольцевого буфера в `stdout`.
- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L46246) — Записать один отсчёт в буфер.
- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L46247) — Получить указатель на линеаризованный массив буфера; он действителен до следующей операции с кольцевым буфером.
- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L46248) — Освободить `_n` отсчётов в буфере.
- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46249)
- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L46250) — Получить текущее число элементов буфера.
- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L46251) — Получить число свободных мест: `max_size - size`.
- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L46252) — Записать блок отсчётов в буфер.


<a id="family-dsp-fdelay"></a>
### Дробная задержка

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `_q_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_nmax`, `_delay`, `_delta` | Максимальная задержка, установленная задержка и её изменение в отсчётах. |
| `_m`, `_npfb` | Полудлина фильтра и число фаз, используемых для дробной задержки. |

- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L46500) — Изменить абсолютную задержку на `_delta` отсчётов без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46501) — Скопировать объект задержки со всеми внутренними объектами и состоянием.
- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L46502) — Создать объект задержки с максимальным смещением и заданным фильтром.
- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46503) — Создать объект задержки с максимальным смещением и параметрами фильтра `_m = 8`, `_npfb = 64`.
- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46504) — Удалить объект задержки и освободить всю внутреннюю память.
- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46505) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46506) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L46507) — Получить текущую задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L46508) — Получить номинальную задержку фильтра в отсчётах.
- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L46509) — Получить максимальную допустимую задержку в отсчётах.
- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L46510) — Получить число фильтров в полифазном банке.
- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L46511) — Вывести внутренние данные объекта задержки.
- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L46512) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46513) — Сбросить внутреннее состояние объекта задержки.
- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L46514) — Задать абсолютную задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L46515) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L46516) — Изменить абсолютную задержку на `_delta` отсчётов без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L46517) — Скопировать объект задержки со всеми внутренними объектами и состоянием.
- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L46518) — Создать объект задержки с максимальным смещением и заданным фильтром.
- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L46519) — Создать объект задержки с максимальным смещением и параметрами фильтра `_m = 8`, `_npfb = 64`.
- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L46520) — Удалить объект задержки и освободить всю внутреннюю память.
- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L46521) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L46522) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L46523) — Получить текущую задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L46524) — Получить номинальную задержку фильтра в отсчётах.
- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L46525) — Получить максимальную допустимую задержку в отсчётах.
- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L46526) — Получить число фильтров в полифазном банке.
- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L46527) — Вывести внутренние данные объекта задержки.
- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L46528) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L46529) — Сбросить внутреннее состояние объекта задержки.
- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L46530) — Задать абсолютную задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L46531) — Записать блок отсчётов во внутренний буфер фильтра.


<a id="family-dsp-wdelay"></a>
### Линии задержки

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_delay` | Задержка в числе отсчётов. |
| `_v` | Добавляемый отсчёт либо место для отсчёта, прочитанного после задержки. |

- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48403) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L48404) — Создать буфер задержки на заданное число отсчётов.
- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48405) — Удалить буфер задержки и освободить внутреннюю память.
- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L48406) — Вывести состояние буфера задержки в `stdout`.
- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L48407) — Добавить новый отсчёт в буфер задержки.
- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L48408) — Прочитать задержанный отсчёт в начале буфера и записать его по выходному указателю.
- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L48409) — Пересоздать буфер с другой задержкой, сохранив его внутреннее состояние.
- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48410) — Сбросить внутреннее состояние объекта.
- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L48411) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L48412) — Создать буфер задержки на заданное число отсчётов.
- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L48413) — Удалить буфер задержки и освободить внутреннюю память.
- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L48414) — Вывести состояние буфера задержки в `stdout`.
- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L48415) — Добавить новый отсчёт в буфер задержки.
- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L48416) — Прочитать задержанный отсчёт в начале буфера и записать его по выходному указателю.
- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L48417) — Пересоздать буфер с другой задержкой, сохранив его внутреннее состояние.
- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L48418) — Сбросить внутреннее состояние объекта.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
