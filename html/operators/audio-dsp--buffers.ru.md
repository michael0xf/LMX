# Буферы и задержки

Буферы и задержки — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Кольцевой буфер разделяет запись и чтение потока. Скользящее окно сохраняет последние отсчёты, а линия задержки возвращает их с заданным смещением. Размер объекта определяет доступную историю.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23678) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23690) — Создать кольцевой буфер с заданной максимальной длиной хранилища.
- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23702) — Создать кольцевой буфер с заданной ёмкостью и пределом числа одновременно читаемых элементов.
- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23715) — Удалить кольцевой буфер и освободить всю внутреннюю память.
- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23727)
- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23739)
- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23751) — Получить максимальное число элементов для одного чтения.
- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23763) — Получить максимальное число элементов буфера.
- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23775) — Удалить один элемент из буфера и записать его значение по указателю `_v`.
- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23788) — Вывести свойства кольцевого буфера в `stdout`.
- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23800) — Записать один отсчёт в буфер.
- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23813) — Получить указатель на линеаризованный массив буфера; он действителен до следующей операции с кольцевым буфером.
- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23828) — Освободить `_n` отсчётов в буфере.
- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23841)
- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23853) — Получить текущее число элементов буфера.
- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23865) — Получить число свободных мест: `max_size - size`.
- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23877) — Записать блок отсчётов в буфер.
- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23891) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23903) — Создать кольцевой буфер с заданной максимальной длиной хранилища.
- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23915) — Создать кольцевой буфер с заданной ёмкостью и пределом числа одновременно читаемых элементов.
- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23928) — Удалить кольцевой буфер и освободить всю внутреннюю память.
- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23940)
- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23952)
- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23964) — Получить максимальное число элементов для одного чтения.
- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23976) — Получить максимальное число элементов буфера.
- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L23988) — Удалить один элемент из буфера и записать его значение по указателю `_v`.
- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24001) — Вывести свойства кольцевого буфера в `stdout`.
- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24013) — Записать один отсчёт в буфер.
- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24026) — Получить указатель на линеаризованный массив буфера; он действителен до следующей операции с кольцевым буфером.
- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24041) — Освободить `_n` отсчётов в буфере.
- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24054)
- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24066) — Получить текущее число элементов буфера.
- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24078) — Получить число свободных мест: `max_size - size`.
- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L24090) — Записать блок отсчётов в буфер.


<a id="family-dsp-fdelay"></a>
### Дробная задержка

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `_q_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_nmax`, `_delay`, `_delta` | Максимальная задержка, установленная задержка и её изменение в отсчётах. |
| `_m`, `_npfb` | Полудлина фильтра и число фаз, используемых для дробной задержки. |

- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27321) — Изменить абсолютную задержку на `_delta` отсчётов без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27334) — Скопировать объект задержки со всеми внутренними объектами и состоянием.
- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27346) — Создать объект задержки с максимальным смещением и заданным фильтром.
- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27360) — Создать объект задержки с максимальным смещением и параметрами фильтра `_m = 8`, `_npfb = 64`.
- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27372) — Удалить объект задержки и освободить всю внутреннюю память.
- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27384) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27397) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27412) — Получить текущую задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27424) — Получить номинальную задержку фильтра в отсчётах.
- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27436) — Получить максимальную допустимую задержку в отсчётах.
- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27448) — Получить число фильтров в полифазном банке.
- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27460) — Вывести внутренние данные объекта задержки.
- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27472) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27485) — Сбросить внутреннее состояние объекта задержки.
- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27497) — Задать абсолютную задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27510) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27524) — Изменить абсолютную задержку на `_delta` отсчётов без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27537) — Скопировать объект задержки со всеми внутренними объектами и состоянием.
- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27549) — Создать объект задержки с максимальным смещением и заданным фильтром.
- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27563) — Создать объект задержки с максимальным смещением и параметрами фильтра `_m = 8`, `_npfb = 64`.
- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27575) — Удалить объект задержки и освободить всю внутреннюю память.
- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27587) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27600) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27615) — Получить текущую задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27627) — Получить номинальную задержку фильтра в отсчётах.
- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27639) — Получить максимальную допустимую задержку в отсчётах.
- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27651) — Получить число фильтров в полифазном банке.
- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27663) — Вывести внутренние данные объекта задержки.
- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27675) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27688) — Сбросить внутреннее состояние объекта задержки.
- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27700) — Задать абсолютную задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L27713) — Записать блок отсчётов во внутренний буфер фильтра.


<a id="family-dsp-wdelay"></a>
### Линии задержки

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_delay` | Задержка в числе отсчётов. |
| `_v` | Добавляемый отсчёт либо место для отсчёта, прочитанного после задержки. |

- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52618) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52630) — Создать буфер задержки на заданное число отсчётов.
- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52642) — Удалить буфер задержки и освободить внутреннюю память.
- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52654) — Вывести состояние буфера задержки в `stdout`.
- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52666) — Добавить новый отсчёт в буфер задержки.
- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52679) — Прочитать задержанный отсчёт в начале буфера и записать его по выходному указателю.
- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52692) — Пересоздать буфер с другой задержкой, сохранив его внутреннее состояние.
- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52705) — Сбросить внутреннее состояние объекта.
- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52717) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52729) — Создать буфер задержки на заданное число отсчётов.
- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52741) — Удалить буфер задержки и освободить внутреннюю память.
- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52753) — Вывести состояние буфера задержки в `stdout`.
- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52765) — Добавить новый отсчёт в буфер задержки.
- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52778) — Прочитать задержанный отсчёт в начале буфера и записать его по выходному указателю.
- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52791) — Пересоздать буфер с другой задержкой, сохранив его внутреннее состояние.
- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3#L52804) — Сбросить внутреннее состояние объекта.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
