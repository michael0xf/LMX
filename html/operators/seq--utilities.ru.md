# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_klib.lm3) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stc.lm3) | Типизированные контейнеры, строки, представления и регулярные выражения. |

<a id="purpose-utilities"></a>
## Размеры, память и операции контейнеров

Служебные семейства обслуживают динамические массивы, битовые наборы, потоки BGZF и корутины. Математические функции рядом принимают собственные численные аргументы и не являются операциями изменения контейнера.

### Потоки BGZF

| Аргументы | Назначение и использование |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | Поток BGZF, байты и длина порции; delim выбирает границу строки. Pos/whence задаёт виртуальную позицию в сжатом потоке. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/base_klib.lm3#L1346) — Проверить наличие маркера конца файла BGZF (EOF).
- [`seq\bgzf_close`](../../docs/core_catalog/bindings/base_klib.lm3#L1358) — Закрыть BGZF и освободить все связанные ресурсы.
- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/base_klib.lm3#L1370) — Открыть существующий файловый дескриптор для чтения или записи.
- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/base_klib.lm3#L1383) — Записать данные буфера в файл.
- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/base_klib.lm3#L1395) — Сбросить буфер файла, если в нём осталось меньше `size` свободного места.
- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/base_klib.lm3#L1408) — Прочитать один байт из файла BGZF.
- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/base_klib.lm3#L1420) — Прочитать одну строку из файла BGZF.
- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/base_klib.lm3#L1434) — Проверить, имеет ли файл формат BGZF.
- [`seq\bgzf_open`](../../docs/core_catalog/bindings/base_klib.lm3#L1446) — Открыть указанный файл для чтения или записи.
- [`seq\bgzf_read`](../../docs/core_catalog/bindings/base_klib.lm3#L1459) — Прочитать из файла не более `length` байтов в `data`.
- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/base_klib.lm3#L1473) — Прочитать следующий блок BGZF.
- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/base_klib.lm3#L1485) — Установить позицию чтения файла в `pos`.
- [`seq\bgzf_write`](../../docs/core_catalog/bindings/base_klib.lm3#L1512) — Записать `length` байтов из `data` в файл.

### Размеры и память контейнеров

| Аргументы | Назначение и использование |
| --- | --- |
| `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Размер элемента, ключ и его размещение в записи либо строковые диапазоны. Addlen/min_cap задают увеличение и минимальную ёмкость контейнера. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/base_stc.lm3#L1328)
- [`seq\c_popcount`](../../docs/core_catalog/bindings/base_stc.lm3#L1340)
- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/base_stc.lm3#L1352)
- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/base_stb.lm3#L3064)
- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/base_stb.lm3#L3076)
- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/base_stb.lm3#L3118)
- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/base_stb.lm3#L3135)
- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/base_stb.lm3#L3148)
- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/base_stb.lm3#L3164)
- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/base_stb.lm3#L3181)
- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/base_stb.lm3#L3194)
- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/base_stb.lm3#L3207)
- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/base_stb.lm3#L3235)
- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/base_stb.lm3#L3248)
- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/base_stb.lm3#L3261)
- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/base_stb.lm3#L3273)

### Битовые наборы

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `self`, `other`, `size`, `value`, `pattern` | Битовый набор, второй набор для операции, число битов и значение заполнения/битовый шаблон. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/base_stc.lm3#L1367)
- [`seq\cbits_copy`](../../docs/core_catalog/bindings/base_stc.lm3#L1379)
- [`seq\cbits_drop`](../../docs/core_catalog/bindings/base_stc.lm3#L1392)
- [`seq\cbits_move`](../../docs/core_catalog/bindings/base_stc.lm3#L1404)
- [`seq\cbits_resize`](../../docs/core_catalog/bindings/base_stc.lm3#L1416)
- [`seq\cbits_size`](../../docs/core_catalog/bindings/base_stc.lm3#L1456)
- [`seq\cbits_take`](../../docs/core_catalog/bindings/base_stc.lm3#L1468)
- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/base_stc.lm3#L1481)
- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/base_stc.lm3#L1494)

### Корутины, время и ожидание

| Аргументы | Назначение и использование |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Состояние coroutine или таймера и интервал в секундах. В Sleep arg1 задаёт миллисекунды; в GetSystemTimeAsFileTime — место для времени FILETIME. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/base_stc.lm3#L1266)
- [`seq\Sleep`](../../docs/core_catalog/bindings/base_stc.lm3#L1278)
- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/base_stc.lm3#L1519)
- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/base_stc.lm3#L1531)
- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/base_stc.lm3#L1543)
- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/base_stc.lm3#L1556)
- [`seq\cco_time`](../../docs/core_catalog/bindings/base_stc.lm3#L1568)
- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/base_stc.lm3#L1579)
- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/base_stc.lm3#L1591)
- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/base_stc.lm3#L1603)

### Математические и статистические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Численные аргументы, размер данных и требуемая точность. Func/data задают вычисляемую функцию и её состояние; xmin принимает найденную точку минимума. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | Аллокатор/объект данных, файловый источник или аргументы служебного парсера; suffix_array и n_threads задают выходной индекс и число потоков соответствующего алгоритма. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/base_stc.lm3#L1615)
- [`seq\coption_init`](../../docs/core_catalog/bindings/base_stc.lm3#L1631)
- [`seq\coption_permute_`](../../docs/core_catalog/bindings/base_stc.lm3#L1642)
- [`seq\kba_alloc`](../../docs/core_catalog/bindings/base_klib.lm3#L1771) — Выделить память из арены, разбитой на блоки.
- [`seq\kba_capacity`](../../docs/core_catalog/bindings/base_klib.lm3#L1785) — Получить ёмкость в байтах.
- [`seq\kba_destroy`](../../docs/core_catalog/bindings/base_klib.lm3#L1797) — Уничтожить арену, разбитую на блоки.
- [`seq\kba_init`](../../docs/core_catalog/bindings/base_klib.lm3#L1809) — Инициализировать арену, разбитую на блоки.
- [`seq\kba_restore`](../../docs/core_catalog/bindings/base_klib.lm3#L1821) — Восстановить состояние, освободив всю память, выделенную после соответствующего сохранения.
- [`seq\kba_save`](../../docs/core_catalog/bindings/base_klib.lm3#L1833)
- [`seq\kcalloc`](../../docs/core_catalog/bindings/base_klib.lm3#L1870)
- [`seq\kclose`](../../docs/core_catalog/bindings/base_klib.lm3#L1884)
- [`seq\ketopt`](../../docs/core_catalog/bindings/base_klib.lm3#L2119) — Разобрать параметры и аргументы командной строки.
- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/base_klib.lm3#L2136)
- [`seq\kf_betai`](../../docs/core_catalog/bindings/base_klib.lm3#L1289)
- [`seq\kf_erfc`](../../docs/core_catalog/bindings/base_klib.lm3#L1299)
- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/base_klib.lm3#L1316)
- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/base_klib.lm3#L1325)
- [`seq\kfree`](../../docs/core_catalog/bindings/base_klib.lm3#L2150)
- [`seq\km_destroy`](../../docs/core_catalog/bindings/base_klib.lm3#L2226)
- [`seq\km_init`](../../docs/core_catalog/bindings/base_klib.lm3#L2238)
- [`seq\km_init2`](../../docs/core_catalog/bindings/base_klib.lm3#L2249)
- [`seq\km_stat`](../../docs/core_catalog/bindings/base_klib.lm3#L2262)
- [`seq\km_stat_print`](../../docs/core_catalog/bindings/base_klib.lm3#L2275)
- [`seq\kmalloc`](../../docs/core_catalog/bindings/base_klib.lm3#L2287)
- [`seq\kmin_brent`](../../docs/core_catalog/bindings/base_klib.lm3#L2316)
- [`seq\kmin_hj`](../../docs/core_catalog/bindings/base_klib.lm3#L2333)
- [`seq\kn_format`](../../docs/core_catalog/bindings/base_klib.lm3#L2400)
- [`seq\kn_parse`](../../docs/core_catalog/bindings/base_klib.lm3#L2414)
- [`seq\knet_close`](../../docs/core_catalog/bindings/base_klib.lm3#L2428)
- [`seq\knet_dopen`](../../docs/core_catalog/bindings/base_klib.lm3#L2440)
- [`seq\knet_open`](../../docs/core_catalog/bindings/base_klib.lm3#L2453)
- [`seq\knet_read`](../../docs/core_catalog/bindings/base_klib.lm3#L2466)
- [`seq\knet_seek`](../../docs/core_catalog/bindings/base_klib.lm3#L2480)
- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/base_klib.lm3#L2494)
- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/base_klib.lm3#L2505)
- [`seq\kopen`](../../docs/core_catalog/bindings/base_klib.lm3#L2516)
- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/base_klib.lm3#L2647)
- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/base_klib.lm3#L2671)
- [`seq\krealloc`](../../docs/core_catalog/bindings/base_klib.lm3#L2696)
- [`seq\krelocate`](../../docs/core_catalog/bindings/base_klib.lm3#L2710)
- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/base_klib.lm3#L2773)
- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/base_klib.lm3#L2787)
- [`seq\ksa_sa`](../../docs/core_catalog/bindings/base_klib.lm3#L2801)
- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/base_klib.lm3#L2816)
- [`seq\kt_for`](../../docs/core_catalog/bindings/base_klib.lm3#L2993)
- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/base_klib.lm3#L3047)

<a id="example-capi_1d8797c65cb29796"></a>
#### Пример: `seq\kf_erfc`

Вычисление дополнительной функции ошибок в нуле.

```lmx
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: C99Direct_capi_1d8797c65cb29796\invoke(x := x)
```

В проверке примера ожидается: `1.0`.

[Пример на LMX](../../docs/core_catalog/bindings/base_klib.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/base_klib.help.lmx#L53)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
