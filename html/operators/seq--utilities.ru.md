# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2782) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L6557) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L6913) | Типизированные контейнеры, строки, представления и регулярные выражения. |

<a id="purpose-utilities"></a>
## Размеры, память и операции контейнеров

Служебные семейства обслуживают динамические массивы, битовые наборы, потоки BGZF и корутины. Математические функции рядом принимают собственные численные аргументы и не являются операциями изменения контейнера.

### Потоки BGZF

| Аргументы | Назначение и использование |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | Поток BGZF, байты и длина порции; delim выбирает границу строки. Pos/whence задаёт виртуальную позицию в сжатом потоке. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L9598) — Проверить наличие маркера конца файла BGZF (EOF).
- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L9599) — Закрыть BGZF и освободить все связанные ресурсы.
- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L9600) — Открыть существующий файловый дескриптор для чтения или записи.
- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L9601) — Записать данные буфера в файл.
- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L9602) — Сбросить буфер файла, если в нём осталось меньше `size` свободного места.
- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L9603) — Прочитать один байт из файла BGZF.
- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L9604) — Прочитать одну строку из файла BGZF.
- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L9605) — Проверить, имеет ли файл формат BGZF.
- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L9606) — Открыть указанный файл для чтения или записи.
- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L9607) — Прочитать из файла не более `length` байтов в `data`.
- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L9608) — Прочитать следующий блок BGZF.
- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L9609) — Установить позицию чтения файла в `pos`.
- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L9611) — Записать `length` байтов из `data` в файл.

### Размеры и память контейнеров

| Аргументы | Назначение и использование |
| --- | --- |
| `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Размер элемента, ключ и его размещение в записи либо строковые диапазоны. Addlen/min_cap задают увеличение и минимальную ёмкость контейнера. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L9676)
- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L9677)
- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L9678)
- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L9972)
- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L9973)
- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L9976)
- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L9977)
- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L9978)
- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L9979)
- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L9980)
- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L9981)
- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L9982)
- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L9984)
- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L9985)
- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L9986)
- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L9987)

### Битовые наборы

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `self`, `other`, `size`, `value`, `pattern` | Битовый набор, второй набор для операции, число битов и значение заполнения/битовый шаблон. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L9680)
- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L9681)
- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L9682)
- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L9683)
- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L9684)
- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L9687)
- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L9688)
- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L9689)
- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L9690)

### Корутины, время и ожидание

| Аргументы | Назначение и использование |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Состояние coroutine или таймера и интервал в секундах. В Sleep arg1 задаёт миллисекунды; в GetSystemTimeAsFileTime — место для времени FILETIME. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L9578)
- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L9587)
- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L9692)
- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L9693)
- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L9694)
- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L9695)
- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L9696)
- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L9697)
- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L9698)
- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L9699)

### Математические и статистические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Численные аргументы, размер данных и требуемая точность. Func/data задают вычисляемую функцию и её состояние; xmin принимает найденную точку минимума. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | Аллокатор/объект данных, файловый источник или аргументы служебного парсера; suffix_array и n_threads задают выходной индекс и число потоков соответствующего алгоритма. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L9700)
- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L9701)
- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L9702)
- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L9818) — Выделить память из арены, разбитой на блоки.
- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L9819) — Получить ёмкость в байтах.
- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L9820) — Уничтожить арену, разбитую на блоки.
- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L9821) — Инициализировать арену, разбитую на блоки.
- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L9822) — Восстановить состояние, освободив всю память, выделенную после соответствующего сохранения.
- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L9823)
- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L9826)
- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L9827)
- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L9844) — Разобрать параметры и аргументы командной строки.
- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L9845)
- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L9846)
- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L9847)
- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L9849)
- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L9850)
- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L9851)
- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L9857)
- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L9858)
- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L9859)
- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L9860)
- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L9861)
- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L9862)
- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L9864)
- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L9865)
- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L9870)
- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L9871)
- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L9872)
- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L9873)
- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L9874)
- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L9875)
- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L9876)
- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/seq.lm2#L9877)
- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/seq.lm2#L9878)
- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L9879)
- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L9889)
- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L9891)
- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L9893)
- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L9894)
- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L9899)
- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L9900)
- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L9901)
- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L9902)
- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L9915)
- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L9919)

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
