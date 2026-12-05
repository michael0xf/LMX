# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_klib.lm3) | [Каталог](../../docs/core_catalog/catalog/base_klib.lmx) |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stc.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stc.lmx) |

<a id="purpose-utilities"></a>
## Размеры, память и операции контейнеров

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/catalog/base_stc.lmx#L131)
- [`seq\Sleep`](../../docs/core_catalog/catalog/base_stc.lmx#L133)
- [`seq\bgzf_check_EOF`](../../docs/core_catalog/catalog/base_klib.lmx#L208) — Проверить наличие маркера конца файла BGZF (EOF).
- [`seq\bgzf_close`](../../docs/core_catalog/catalog/base_klib.lmx#L209) — Закрыть BGZF и освободить все связанные ресурсы.
- [`seq\bgzf_dopen`](../../docs/core_catalog/catalog/base_klib.lmx#L210) — Открыть существующий файловый дескриптор для чтения или записи.
- [`seq\bgzf_flush`](../../docs/core_catalog/catalog/base_klib.lmx#L212) — Записать данные буфера в файл.
- [`seq\bgzf_flush_try`](../../docs/core_catalog/catalog/base_klib.lmx#L213) — Сбросить буфер файла, если в нём осталось меньше `size` свободного места.
- [`seq\bgzf_getc`](../../docs/core_catalog/catalog/base_klib.lmx#L214) — Прочитать один байт из файла BGZF.
- [`seq\bgzf_getline`](../../docs/core_catalog/catalog/base_klib.lmx#L215) — Прочитать одну строку из файла BGZF.
- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/catalog/base_klib.lmx#L216) — Проверить, имеет ли файл формат BGZF.
- [`seq\bgzf_open`](../../docs/core_catalog/catalog/base_klib.lmx#L217) — Открыть указанный файл для чтения или записи.
- [`seq\bgzf_read`](../../docs/core_catalog/catalog/base_klib.lmx#L218) — Прочитать из файла не более `length` байтов в `data`.
- [`seq\bgzf_read_block`](../../docs/core_catalog/catalog/base_klib.lmx#L219) — Прочитать следующий блок BGZF.
- [`seq\bgzf_seek`](../../docs/core_catalog/catalog/base_klib.lmx#L220) — Установить позицию чтения файла в `pos`.
- [`seq\bgzf_write`](../../docs/core_catalog/catalog/base_klib.lmx#L223) — Записать `length` байтов из `data` в файл.
- [`seq\c_next_pow2`](../../docs/core_catalog/catalog/base_stc.lmx#L286)
- [`seq\c_popcount`](../../docs/core_catalog/catalog/base_stc.lmx#L288)
- [`seq\c_strnstrn`](../../docs/core_catalog/catalog/base_stc.lmx#L298)
- [`seq\cbits_clone`](../../docs/core_catalog/catalog/base_stc.lmx#L312)
- [`seq\cbits_copy`](../../docs/core_catalog/catalog/base_stc.lmx#L313)
- [`seq\cbits_drop`](../../docs/core_catalog/catalog/base_stc.lmx#L314)
- [`seq\cbits_move`](../../docs/core_catalog/catalog/base_stc.lmx#L315)
- [`seq\cbits_resize`](../../docs/core_catalog/catalog/base_stc.lmx#L322)
- [`seq\cbits_size`](../../docs/core_catalog/catalog/base_stc.lmx#L325)
- [`seq\cbits_take`](../../docs/core_catalog/catalog/base_stc.lmx#L326)
- [`seq\cbits_with_pattern`](../../docs/core_catalog/catalog/base_stc.lmx#L327)
- [`seq\cbits_with_size`](../../docs/core_catalog/catalog/base_stc.lmx#L328)
- [`seq\cco_restart_timer`](../../docs/core_catalog/catalog/base_stc.lmx#L354)
- [`seq\cco_sleep_sec`](../../docs/core_catalog/catalog/base_stc.lmx#L362)
- [`seq\cco_start_timer_sec`](../../docs/core_catalog/catalog/base_stc.lmx#L363)
- [`seq\cco_taskrunner`](../../docs/core_catalog/catalog/base_stc.lmx#L367)
- [`seq\cco_time`](../../docs/core_catalog/catalog/base_stc.lmx#L369)
- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/catalog/base_stc.lmx#L370)
- [`seq\cco_timer_expired`](../../docs/core_catalog/catalog/base_stc.lmx#L371)
- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/catalog/base_stc.lmx#L372)
- [`seq\coption_get`](../../docs/core_catalog/catalog/base_stc.lmx#L376)
- [`seq\coption_init`](../../docs/core_catalog/catalog/base_stc.lmx#L377)
- [`seq\coption_permute_`](../../docs/core_catalog/catalog/base_stc.lmx#L378)
- [`seq\kba_alloc`](../../docs/core_catalog/catalog/base_klib.lmx#L278) — Выделить память из арены, разбитой на блоки.
- [`seq\kba_capacity`](../../docs/core_catalog/catalog/base_klib.lmx#L279) — Получить ёмкость в байтах.
- [`seq\kba_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L280) — Уничтожить арену, разбитую на блоки.
- [`seq\kba_init`](../../docs/core_catalog/catalog/base_klib.lmx#L281) — Инициализировать арену, разбитую на блоки.
- [`seq\kba_restore`](../../docs/core_catalog/catalog/base_klib.lmx#L282) — Восстановить состояние, освободив всю память, выделенную после соответствующего сохранения.
- [`seq\kba_save`](../../docs/core_catalog/catalog/base_klib.lmx#L283)
- [`seq\kcalloc`](../../docs/core_catalog/catalog/base_klib.lmx#L288)
- [`seq\kclose`](../../docs/core_catalog/catalog/base_klib.lmx#L290)
- [`seq\ketopt`](../../docs/core_catalog/catalog/base_klib.lmx#L321) — Разобрать параметры и аргументы командной строки.
- [`seq\ketopt_permute`](../../docs/core_catalog/catalog/base_klib.lmx#L322)
- [`seq\kf_betai`](../../docs/core_catalog/catalog/base_klib.lmx#L323)
- [`seq\kf_erfc`](../../docs/core_catalog/catalog/base_klib.lmx#L324)
- [`seq\kf_gammaq`](../../docs/core_catalog/catalog/base_klib.lmx#L326)
- [`seq\kf_lgamma`](../../docs/core_catalog/catalog/base_klib.lmx#L327)
- [`seq\kfree`](../../docs/core_catalog/catalog/base_klib.lmx#L328)
- [`seq\km_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L384)
- [`seq\km_init`](../../docs/core_catalog/catalog/base_klib.lmx#L385)
- [`seq\km_init2`](../../docs/core_catalog/catalog/base_klib.lmx#L386)
- [`seq\km_stat`](../../docs/core_catalog/catalog/base_klib.lmx#L387)
- [`seq\km_stat_print`](../../docs/core_catalog/catalog/base_klib.lmx#L388)
- [`seq\kmalloc`](../../docs/core_catalog/catalog/base_klib.lmx#L389)
- [`seq\kmin_brent`](../../docs/core_catalog/catalog/base_klib.lmx#L394)
- [`seq\kmin_hj`](../../docs/core_catalog/catalog/base_klib.lmx#L396)
- [`seq\kn_format`](../../docs/core_catalog/catalog/base_klib.lmx#L405)
- [`seq\kn_parse`](../../docs/core_catalog/catalog/base_klib.lmx#L406)
- [`seq\knet_close`](../../docs/core_catalog/catalog/base_klib.lmx#L407)
- [`seq\knet_dopen`](../../docs/core_catalog/catalog/base_klib.lmx#L409)
- [`seq\knet_open`](../../docs/core_catalog/catalog/base_klib.lmx#L412)
- [`seq\knet_read`](../../docs/core_catalog/catalog/base_klib.lmx#L414)
- [`seq\knet_seek`](../../docs/core_catalog/catalog/base_klib.lmx#L416)
- [`seq\knet_win32_destroy`](../../docs/core_catalog/catalog/base_klib.lmx#L419)
- [`seq\knet_win32_init`](../../docs/core_catalog/catalog/base_klib.lmx#L421)
- [`seq\kopen`](../../docs/core_catalog/catalog/base_klib.lmx#L423)
- [`seq\kr_jump_r`](../../docs/core_catalog/catalog/base_klib.lmx#L433)
- [`seq\kr_splitmix64`](../../docs/core_catalog/catalog/base_klib.lmx#L435)
- [`seq\krealloc`](../../docs/core_catalog/catalog/base_klib.lmx#L437)
- [`seq\krelocate`](../../docs/core_catalog/catalog/base_klib.lmx#L439)
- [`seq\ksa_bwt`](../../docs/core_catalog/catalog/base_klib.lmx#L473)
- [`seq\ksa_bwt64`](../../docs/core_catalog/catalog/base_klib.lmx#L474)
- [`seq\ksa_sa`](../../docs/core_catalog/catalog/base_klib.lmx#L475)
- [`seq\ksa_sa64`](../../docs/core_catalog/catalog/base_klib.lmx#L476)
- [`seq\kt_for`](../../docs/core_catalog/catalog/base_klib.lmx#L491)
- [`seq\kt_pipeline`](../../docs/core_catalog/catalog/base_klib.lmx#L495)
- [`seq\stbds_arrfreef`](../../docs/core_catalog/catalog/base_stb.lmx#L626)
- [`seq\stbds_arrgrowf`](../../docs/core_catalog/catalog/base_stb.lmx#L628)
- [`seq\stbds_hmdel_key`](../../docs/core_catalog/catalog/base_stb.lmx#L649)
- [`seq\stbds_hmfree_func`](../../docs/core_catalog/catalog/base_stb.lmx#L653)
- [`seq\stbds_hmget_key`](../../docs/core_catalog/catalog/base_stb.lmx#L655)
- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/catalog/base_stb.lmx#L656)
- [`seq\stbds_hminit_impl`](../../docs/core_catalog/catalog/base_stb.lmx#L669)
- [`seq\stbds_hmput_default`](../../docs/core_catalog/catalog/base_stb.lmx#L675)
- [`seq\stbds_hmput_key`](../../docs/core_catalog/catalog/base_stb.lmx#L678)
- [`seq\stbds_shmode_func`](../../docs/core_catalog/catalog/base_stb.lmx#L706)
- [`seq\stbds_stralloc`](../../docs/core_catalog/catalog/base_stb.lmx#L713)
- [`seq\stbds_strreset`](../../docs/core_catalog/catalog/base_stb.lmx#L715)
- [`seq\stbds_unit_tests`](../../docs/core_catalog/catalog/base_stb.lmx#L718)

<a id="example-capi_1d8797c65cb29796"></a>
### Пример: `seq\kf_erfc`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/base_klib.help.lmx)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
