# Буферы и задержки

Буферы и задержки — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

Кольцевой буфер разделяет запись и чтение потока. Скользящее окно сохраняет последние отсчёты, а линия задержки возвращает их с заданным смещением. Размер объекта определяет доступную историю.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-buffers"></a>
## Буферы и задержки


<a id="family-dsp-cbuffer"></a>
### Кольцевые буферы

- `audio\dsp\cbuffercf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\cbuffercf_create` — Создать кольцевой буфер с заданной максимальной длиной хранилища.
- `audio\dsp\cbuffercf_create_max` — Создать кольцевой буфер с заданной ёмкостью и пределом числа одновременно читаемых элементов.
- `audio\dsp\cbuffercf_destroy` — Удалить кольцевой буфер и освободить всю внутреннюю память.
- `audio\dsp\cbuffercf_is_empty`
- `audio\dsp\cbuffercf_is_full`
- `audio\dsp\cbuffercf_max_read` — Получить максимальное число элементов для одного чтения.
- `audio\dsp\cbuffercf_max_size` — Получить максимальное число элементов буфера.
- `audio\dsp\cbuffercf_pop` — Удалить один элемент из буфера и записать его значение по указателю `_v`.
- `audio\dsp\cbuffercf_print` — Вывести свойства кольцевого буфера в `stdout`.
- `audio\dsp\cbuffercf_push` — Записать один отсчёт в буфер.
- `audio\dsp\cbuffercf_read` — Получить указатель на линеаризованный массив буфера; он действителен до следующей операции с кольцевым буфером.
- `audio\dsp\cbuffercf_release` — Освободить `_n` отсчётов в буфере.
- `audio\dsp\cbuffercf_reset`
- `audio\dsp\cbuffercf_size` — Получить текущее число элементов буфера.
- `audio\dsp\cbuffercf_space_available` — Получить число свободных мест: `max_size - size`.
- `audio\dsp\cbuffercf_write` — Записать блок отсчётов в буфер.
- `audio\dsp\cbufferf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\cbufferf_create` — Создать кольцевой буфер с заданной максимальной длиной хранилища.
- `audio\dsp\cbufferf_create_max` — Создать кольцевой буфер с заданной ёмкостью и пределом числа одновременно читаемых элементов.
- `audio\dsp\cbufferf_destroy` — Удалить кольцевой буфер и освободить всю внутреннюю память.
- `audio\dsp\cbufferf_is_empty`
- `audio\dsp\cbufferf_is_full`
- `audio\dsp\cbufferf_max_read` — Получить максимальное число элементов для одного чтения.
- `audio\dsp\cbufferf_max_size` — Получить максимальное число элементов буфера.
- `audio\dsp\cbufferf_pop` — Удалить один элемент из буфера и записать его значение по указателю `_v`.
- `audio\dsp\cbufferf_print` — Вывести свойства кольцевого буфера в `stdout`.
- `audio\dsp\cbufferf_push` — Записать один отсчёт в буфер.
- `audio\dsp\cbufferf_read` — Получить указатель на линеаризованный массив буфера; он действителен до следующей операции с кольцевым буфером.
- `audio\dsp\cbufferf_release` — Освободить `_n` отсчётов в буфере.
- `audio\dsp\cbufferf_reset`
- `audio\dsp\cbufferf_size` — Получить текущее число элементов буфера.
- `audio\dsp\cbufferf_space_available` — Получить число свободных мест: `max_size - size`.
- `audio\dsp\cbufferf_write` — Записать блок отсчётов в буфер.


<a id="family-dsp-fdelay"></a>
### Дробная задержка

- `audio\dsp\fdelay_crcf_adjust_delay` — Изменить абсолютную задержку на `_delta` отсчётов без учёта номинальной задержки фильтра.
- `audio\dsp\fdelay_crcf_copy` — Скопировать объект задержки со всеми внутренними объектами и состоянием.
- `audio\dsp\fdelay_crcf_create` — Создать объект задержки с максимальным смещением и заданным фильтром.
- `audio\dsp\fdelay_crcf_create_default` — Создать объект задержки с максимальным смещением и параметрами фильтра `_m = 8`, `_npfb = 64`.
- `audio\dsp\fdelay_crcf_destroy` — Удалить объект задержки и освободить всю внутреннюю память.
- `audio\dsp\fdelay_crcf_execute` — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- `audio\dsp\fdelay_crcf_execute_block` — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- `audio\dsp\fdelay_crcf_get_delay` — Получить текущую задержку в отсчётах без учёта номинальной задержки фильтра.
- `audio\dsp\fdelay_crcf_get_m` — Получить номинальную задержку фильтра в отсчётах.
- `audio\dsp\fdelay_crcf_get_nmax` — Получить максимальную допустимую задержку в отсчётах.
- `audio\dsp\fdelay_crcf_get_npfb` — Получить число фильтров в полифазном банке.
- `audio\dsp\fdelay_crcf_print` — Вывести внутренние данные объекта задержки.
- `audio\dsp\fdelay_crcf_push` — Добавить отсчёт во внутренний буфер фильтра.
- `audio\dsp\fdelay_crcf_reset` — Сбросить внутреннее состояние объекта задержки.
- `audio\dsp\fdelay_crcf_set_delay` — Задать абсолютную задержку в отсчётах без учёта номинальной задержки фильтра.
- `audio\dsp\fdelay_crcf_write` — Записать блок отсчётов во внутренний буфер фильтра.
- `audio\dsp\fdelay_rrrf_adjust_delay` — Изменить абсолютную задержку на `_delta` отсчётов без учёта номинальной задержки фильтра.
- `audio\dsp\fdelay_rrrf_copy` — Скопировать объект задержки со всеми внутренними объектами и состоянием.
- `audio\dsp\fdelay_rrrf_create` — Создать объект задержки с максимальным смещением и заданным фильтром.
- `audio\dsp\fdelay_rrrf_create_default` — Создать объект задержки с максимальным смещением и параметрами фильтра `_m = 8`, `_npfb = 64`.
- `audio\dsp\fdelay_rrrf_destroy` — Удалить объект задержки и освободить всю внутреннюю память.
- `audio\dsp\fdelay_rrrf_execute` — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- `audio\dsp\fdelay_rrrf_execute_block` — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- `audio\dsp\fdelay_rrrf_get_delay` — Получить текущую задержку в отсчётах без учёта номинальной задержки фильтра.
- `audio\dsp\fdelay_rrrf_get_m` — Получить номинальную задержку фильтра в отсчётах.
- `audio\dsp\fdelay_rrrf_get_nmax` — Получить максимальную допустимую задержку в отсчётах.
- `audio\dsp\fdelay_rrrf_get_npfb` — Получить число фильтров в полифазном банке.
- `audio\dsp\fdelay_rrrf_print` — Вывести внутренние данные объекта задержки.
- `audio\dsp\fdelay_rrrf_push` — Добавить отсчёт во внутренний буфер фильтра.
- `audio\dsp\fdelay_rrrf_reset` — Сбросить внутреннее состояние объекта задержки.
- `audio\dsp\fdelay_rrrf_set_delay` — Задать абсолютную задержку в отсчётах без учёта номинальной задержки фильтра.
- `audio\dsp\fdelay_rrrf_write` — Записать блок отсчётов во внутренний буфер фильтра.


<a id="family-dsp-wdelay"></a>
### Линии задержки

- `audio\dsp\wdelaycf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\wdelaycf_create` — Создать буфер задержки на заданное число отсчётов.
- `audio\dsp\wdelaycf_destroy` — Удалить буфер задержки и освободить внутреннюю память.
- `audio\dsp\wdelaycf_print` — Вывести состояние буфера задержки в `stdout`.
- `audio\dsp\wdelaycf_push` — Добавить новый отсчёт в буфер задержки.
- `audio\dsp\wdelaycf_read` — Прочитать задержанный отсчёт в начале буфера и записать его по выходному указателю.
- `audio\dsp\wdelaycf_recreate` — Пересоздать буфер с другой задержкой, сохранив его внутреннее состояние.
- `audio\dsp\wdelaycf_reset` — Сбросить внутреннее состояние объекта.
- `audio\dsp\wdelayf_copy` — Скопировать объект со всеми внутренними объектами и состоянием.
- `audio\dsp\wdelayf_create` — Создать буфер задержки на заданное число отсчётов.
- `audio\dsp\wdelayf_destroy` — Удалить буфер задержки и освободить внутреннюю память.
- `audio\dsp\wdelayf_print` — Вывести состояние буфера задержки в `stdout`.
- `audio\dsp\wdelayf_push` — Добавить новый отсчёт в буфер задержки.
- `audio\dsp\wdelayf_read` — Прочитать задержанный отсчёт в начале буфера и записать его по выходному указателю.
- `audio\dsp\wdelayf_recreate` — Пересоздать буфер с другой задержкой, сохранив его внутреннее состояние.
- `audio\dsp\wdelayf_reset` — Сбросить внутреннее состояние объекта.


[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
