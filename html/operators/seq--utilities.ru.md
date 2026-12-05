# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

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

- `seq\bgzf_check_EOF` — Проверить наличие маркера конца файла BGZF (EOF).
- `seq\bgzf_close` — Закрыть BGZF и освободить все связанные ресурсы.
- `seq\bgzf_dopen` — Открыть существующий файловый дескриптор для чтения или записи.
- `seq\bgzf_flush` — Записать данные буфера в файл.
- `seq\bgzf_flush_try` — Сбросить буфер файла, если в нём осталось меньше `size` свободного места.
- `seq\bgzf_getc` — Прочитать один байт из файла BGZF.
- `seq\bgzf_getline` — Прочитать одну строку из файла BGZF.
- `seq\bgzf_is_bgzf` — Проверить, имеет ли файл формат BGZF.
- `seq\bgzf_open` — Открыть указанный файл для чтения или записи.
- `seq\bgzf_read` — Прочитать из файла не более `length` байтов в `data`.
- `seq\bgzf_read_block` — Прочитать следующий блок BGZF.
- `seq\bgzf_seek` — Установить позицию чтения файла в `pos`.
- `seq\bgzf_write` — Записать `length` байтов из `data` в файл.

### Размеры и память контейнеров

- `seq\c_next_pow2`
- `seq\c_popcount`
- `seq\c_strnstrn`
- `seq\stbds_arrfreef`
- `seq\stbds_arrgrowf`
- `seq\stbds_hmdel_key`
- `seq\stbds_hmfree_func`
- `seq\stbds_hmget_key`
- `seq\stbds_hmget_key_ts`
- `seq\stbds_hminit_impl`
- `seq\stbds_hmput_default`
- `seq\stbds_hmput_key`
- `seq\stbds_shmode_func`
- `seq\stbds_stralloc`
- `seq\stbds_strreset`
- `seq\stbds_unit_tests`

### Битовые наборы

- `seq\cbits_clone`
- `seq\cbits_copy`
- `seq\cbits_drop`
- `seq\cbits_move`
- `seq\cbits_resize`
- `seq\cbits_size`
- `seq\cbits_take`
- `seq\cbits_with_pattern`
- `seq\cbits_with_size`

### Корутины, время и ожидание

- `seq\GetSystemTimeAsFileTime`
- `seq\Sleep`
- `seq\cco_restart_timer`
- `seq\cco_sleep_sec`
- `seq\cco_start_timer_sec`
- `seq\cco_taskrunner`
- `seq\cco_time`
- `seq\cco_timer_elapsed_sec`
- `seq\cco_timer_expired`
- `seq\cco_timer_remaining_sec`

### Математические и статистические помощники

- `seq\coption_get`
- `seq\coption_init`
- `seq\coption_permute_`
- `seq\kba_alloc` — Выделить память из арены, разбитой на блоки.
- `seq\kba_capacity` — Получить ёмкость в байтах.
- `seq\kba_destroy` — Уничтожить арену, разбитую на блоки.
- `seq\kba_init` — Инициализировать арену, разбитую на блоки.
- `seq\kba_restore` — Восстановить состояние, освободив всю память, выделенную после соответствующего сохранения.
- `seq\kba_save`
- `seq\kcalloc`
- `seq\kclose`
- `seq\ketopt` — Разобрать параметры и аргументы командной строки.
- `seq\ketopt_permute`
- `seq\kf_betai`
- `seq\kf_erfc`
- `seq\kf_gammaq`
- `seq\kf_lgamma`
- `seq\kfree`
- `seq\km_destroy`
- `seq\km_init`
- `seq\km_init2`
- `seq\km_stat`
- `seq\km_stat_print`
- `seq\kmalloc`
- `seq\kmin_brent`
- `seq\kmin_hj`
- `seq\kn_format`
- `seq\kn_parse`
- `seq\knet_close`
- `seq\knet_dopen`
- `seq\knet_open`
- `seq\knet_read`
- `seq\knet_seek`
- `seq\knet_win32_destroy`
- `seq\knet_win32_init`
- `seq\kopen`
- `seq\kr_jump_r`
- `seq\kr_splitmix64`
- `seq\krealloc`
- `seq\krelocate`
- `seq\ksa_bwt`
- `seq\ksa_bwt64`
- `seq\ksa_sa`
- `seq\ksa_sa64`
- `seq\kt_for`
- `seq\kt_pipeline`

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
