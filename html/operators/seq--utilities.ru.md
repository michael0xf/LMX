# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2513) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5929) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L6253) | Типизированные контейнеры, строки, представления и регулярные выражения. |

<a id="purpose-utilities"></a>
## Размеры, память и операции контейнеров

Служебные семейства обслуживают динамические массивы, битовые наборы, потоки BGZF и корутины. Математические функции рядом принимают собственные численные аргументы и не являются операциями изменения контейнера.

### Потоки BGZF

| Аргументы | Назначение и использование |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | Поток BGZF, байты и длина порции; delim выбирает границу строки. Pos/whence задаёт виртуальную позицию в сжатом потоке. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L3436) — Проверить наличие маркера конца файла BGZF (EOF).
- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L3441) — Закрыть BGZF и освободить все связанные ресурсы.
- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2613) — Открыть существующий файловый дескриптор для чтения или записи.
- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L3446) — Записать данные буфера в файл.
- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L2994) — Сбросить буфер файла, если в нём осталось меньше `size` свободного места.
- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L3451) — Прочитать один байт из файла BGZF.
- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L2873) — Прочитать одну строку из файла BGZF.
- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L3415) — Проверить, имеет ли файл формат BGZF.
- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L3803) — Открыть указанный файл для чтения или записи.
- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3144) — Прочитать из файла не более `length` байтов в `data`.
- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L3456) — Прочитать следующий блок BGZF.
- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L2772) — Установить позицию чтения файла в `pos`.
- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3149) — Записать `length` байтов из `data` в файл.

### Размеры и память контейнеров

| Аргументы | Назначение и использование |
| --- | --- |
| `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Размер элемента, ключ и его размещение в записи либо строковые диапазоны. Addlen/min_cap задают увеличение и минимальную ёмкость контейнера. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6968)
- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L6989)
- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6727)
- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L6075)
- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L6042)
- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L6015)
- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5952)
- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5994)
- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5979)
- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5936)
- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5941)
- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5999)
- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L6054)
- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L6091)
- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L6080)
- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L6064)

### Битовые наборы

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `self`, `other`, `size`, `value`, `pattern` | Битовый набор, второй набор для операции, число битов и значение заполнения/битовый шаблон. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L7000)
- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L7295)
- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L7234)
- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L7239)
- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6700)
- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7244)
- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6739)
- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6979)
- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6300)

### Корутины, время и ожидание

| Аргументы | Назначение и использование |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Состояние coroutine или таймера и интервал в секундах. В Sleep arg1 задаёт миллисекунды; в GetSystemTimeAsFileTime — место для времени FILETIME. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7108)
- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7429)
- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L7325)
- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6264)
- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6621)
- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7118)
- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6942)
- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L7330)
- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L7335)
- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L7340)

### Математические и статистические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Численные аргументы, размер данных и требуемая точность. Func/data задают вычисляемую функцию и её состояние; xmin принимает найденную точку минимума. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | Аллокатор/объект данных, файловый источник или аргументы служебного парсера; suffix_array и n_threads задают выходной индекс и число потоков соответствующего алгоритма. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6648)
- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6947)
- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6313)
- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3271) — Выделить память из арены, разбитой на блоки.
- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L3384) — Получить ёмкость в байтах.
- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3594) — Уничтожить арену, разбитую на блоки.
- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L3925) — Инициализировать арену, разбитую на блоки.
- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L3599) — Восстановить состояние, освободив всю память, выделенную после соответствующего сохранения.
- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L3604)
- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3246)
- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L3471)
- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L2860) — Разобрать параметры и аргументы командной строки.
- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L2747)
- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L3947)
- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L3962)
- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L3956)
- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L3968)
- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L3692)
- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3676)
- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L3305)
- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3222)
- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3363)
- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L3681)
- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3211)
- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L2717)
- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L2734)
- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L2885)
- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3770)
- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L3461)
- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2618)
- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L3426)
- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3132)
- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L2760)
- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3310)
- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/seq.lm2#L3315)
- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L3405)
- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L3818)
- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L3904)
- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3187)
- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3175)
- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L2844)
- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L2784)
- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3074)
- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3060)
- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L2580)
- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L2566)

<a id="example-capi_1d8797c65cb29796"></a>
#### Пример: `seq\kf_erfc`

Вычисление дополнительной функции ошибок в нуле.

```lmx
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: seq\kf_erfc(x := x)
```

В проверке примера ожидается: `1.0`.

[Пример на LMX](../../docs/core_catalog/bindings/base_klib.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/base_klib.help.lmx#L55)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
