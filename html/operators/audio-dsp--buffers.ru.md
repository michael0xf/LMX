# Буферы и задержки

Буферы и задержки — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Группа: `audio\dsp`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) | [Каталог](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx) |

<a id="purpose-buffers"></a>
## Буферы и задержки

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L607) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L608) — Создать кольцевой буфер с заданной максимальной длиной хранилища.
- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L609) — Создать кольцевой буфер с заданной ёмкостью и пределом числа одновременно читаемых элементов.
- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L610) — Удалить кольцевой буфер и освободить всю внутреннюю память.
- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L611)
- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L612)
- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L613) — Получить максимальное число элементов для одного чтения.
- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L614) — Получить максимальное число элементов буфера.
- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L615) — Удалить один элемент из буфера и записать его значение по указателю `_v`.
- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L616) — Вывести свойства кольцевого буфера в `stdout`.
- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L617) — Записать один отсчёт в буфер.
- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L618) — Получить указатель на линеаризованный массив буфера; он действителен до следующей операции с кольцевым буфером.
- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L619) — Освободить `_n` отсчётов в буфере.
- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L620)
- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L621) — Получить текущее число элементов буфера.
- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L622) — Получить число свободных мест: `max_size - size`.
- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L623) — Записать блок отсчётов в буфер.
- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L624) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L625) — Создать кольцевой буфер с заданной максимальной длиной хранилища.
- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L626) — Создать кольцевой буфер с заданной ёмкостью и пределом числа одновременно читаемых элементов.
- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L627) — Удалить кольцевой буфер и освободить всю внутреннюю память.
- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L628)
- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L629)
- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L630) — Получить максимальное число элементов для одного чтения.
- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L631) — Получить максимальное число элементов буфера.
- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L632) — Удалить один элемент из буфера и записать его значение по указателю `_v`.
- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L633) — Вывести свойства кольцевого буфера в `stdout`.
- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L634) — Записать один отсчёт в буфер.
- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L635) — Получить указатель на линеаризованный массив буфера; он действителен до следующей операции с кольцевым буфером.
- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L636) — Освободить `_n` отсчётов в буфере.
- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L637)
- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L638) — Получить текущее число элементов буфера.
- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L639) — Получить число свободных мест: `max_size - size`.
- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L640) — Записать блок отсчётов в буфер.
- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L888) — Изменить абсолютную задержку на `_delta` отсчётов без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L889) — Скопировать объект задержки со всеми внутренними объектами и состоянием.
- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L890) — Создать объект задержки с максимальным смещением и заданным фильтром.
- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L891) — Создать объект задержки с максимальным смещением и параметрами фильтра `_m = 8`, `_npfb = 64`.
- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L892) — Удалить объект задержки и освободить всю внутреннюю память.
- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L893) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L894) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L895) — Получить текущую задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L896) — Получить номинальную задержку фильтра в отсчётах.
- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L897) — Получить максимальную допустимую задержку в отсчётах.
- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L898) — Получить число фильтров в полифазном банке.
- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L899) — Вывести внутренние данные объекта задержки.
- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L900) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L901) — Сбросить внутреннее состояние объекта задержки.
- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L902) — Задать абсолютную задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L903) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L904) — Изменить абсолютную задержку на `_delta` отсчётов без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L905) — Скопировать объект задержки со всеми внутренними объектами и состоянием.
- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L906) — Создать объект задержки с максимальным смещением и заданным фильтром.
- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L907) — Создать объект задержки с максимальным смещением и параметрами фильтра `_m = 8`, `_npfb = 64`.
- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L908) — Удалить объект задержки и освободить всю внутреннюю память.
- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L909) — Вычислить скалярное произведение внутреннего буфера и коэффициентов фильтра.
- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L910) — Обработать блок отсчётов; допускается совпадение входного и выходного массивов `_x` и `_y`.
- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L911) — Получить текущую задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L912) — Получить номинальную задержку фильтра в отсчётах.
- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L913) — Получить максимальную допустимую задержку в отсчётах.
- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L914) — Получить число фильтров в полифазном банке.
- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L915) — Вывести внутренние данные объекта задержки.
- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L916) — Добавить отсчёт во внутренний буфер фильтра.
- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L917) — Сбросить внутреннее состояние объекта задержки.
- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L918) — Задать абсолютную задержку в отсчётах без учёта номинальной задержки фильтра.
- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L919) — Записать блок отсчётов во внутренний буфер фильтра.
- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2817) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2818) — Создать буфер задержки на заданное число отсчётов.
- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2819) — Удалить буфер задержки и освободить внутреннюю память.
- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2820) — Вывести состояние буфера задержки в `stdout`.
- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2821) — Добавить новый отсчёт в буфер задержки.
- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2822) — Прочитать задержанный отсчёт в начале буфера и записать его по выходному указателю.
- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2823) — Пересоздать буфер с другой задержкой, сохранив его внутреннее состояние.
- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2824) — Сбросить внутреннее состояние объекта.
- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2825) — Скопировать объект со всеми внутренними объектами и состоянием.
- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2826) — Создать буфер задержки на заданное число отсчётов.
- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2827) — Удалить буфер задержки и освободить внутреннюю память.
- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2828) — Вывести состояние буфера задержки в `stdout`.
- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2829) — Добавить новый отсчёт в буфер задержки.
- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2830) — Прочитать задержанный отсчёт в начале буфера и записать его по выходному указателю.
- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2831) — Пересоздать буфер с другой задержкой, сохранив его внутреннее состояние.
- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx#L2832) — Сбросить внутреннее состояние объекта.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
