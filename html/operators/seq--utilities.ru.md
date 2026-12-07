# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2101) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4679) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L4910) | Типизированные контейнеры, строки, представления и регулярные выражения. |

<a id="purpose-utilities"></a>
## Размеры, память и операции контейнеров

Служебные семейства обслуживают динамические массивы, битовые наборы, потоки BGZF и корутины. Математические функции рядом принимают собственные численные аргументы и не являются операциями изменения контейнера.

### Потоки BGZF

| Аргументы | Назначение и использование |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | Поток BGZF, байты и длина порции; delim выбирает границу строки. Pos/whence задаёт виртуальную позицию в сжатом потоке. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L3632)

  Проверьте, присутствует ли маркер конца файла BGZF (EOF).

  **Результат:** 1, если присутствует EOF; 0, если нет или ошибка ввода-вывода

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_check_EOF(fp := input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:137](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L137) · [bgzf.h:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_87da63c2c0b7a463).

- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L3639)

  Закройте BGZF и освободите все связанные ресурсы.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_close(fp := input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L86) · [bgzf.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f50ac6a22fbbccee).

- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2907)

  Откройте существующий file descriptor для чтения или записи.

  **Результат:** обработчик файлов BGZF; 0 при ошибке

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_dopen(fd := input_fd; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L69) · [bgzf.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_485ef2424e2c4cf8).

- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L3645)

  Запишите данные из buffer в файл.

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_flush(fp := input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:114](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L114) · [bgzf.h:117](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebd7fe240f351982).

- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3202)

  Сбросить файл, если оставшийся размер buffer меньше _size_.

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_flush_try(fp := input_fp; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:165](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L165) · [bgzf.h:168](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_56fe30f9a753d09e).

- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L3652)

  Прочитайте один byte из файла BGZF. Это быстрее, чем bgzf_read().

  **Результат:** чтение byte; -1 о конце файла или ошибке

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_getc(fp := input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L170) · [bgzf.h:175](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_81ab0deea6128d3d).

- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3230)

  Прочитайте одну строку из файла BGZF. Это быстрее, чем bgzf_getc().

  **Результат:** длина string; 0 в конце файла; отрицательный результат по ошибке

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_getline(fp := input_fp; delim := input_delim; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:177](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L177) · [bgzf.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_349a1e80170a7bc3).

- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2154)

  Проверьте, имеет ли файл format BGZF.

  **Результат:** 1, если _fn_ равен BGZF; 0 , если нет или ошибка ввода-вывода

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_is_bgzf(fn := input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:145](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L145) · [bgzf.h:151](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_95c28d4ddeed065c).

- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2175)

  Откройте указанный файл для чтения или записи.

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_open(path := input_path; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L81) · [bgzf.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8853ded5ecc1cf0).

- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3246)

  Считайте до _length_ byte из файла, хранящегося в _data_.

  **Результат:** количество фактически прочитанных byte; 0 при конце файла и -1 при ошибке.

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_read(fp := input_fp; data := input_data; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:94](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L94) · [bgzf.h:102](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82e5a7ae726769ca).

- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L3658)

  Прочтите следующий блок BGZF.

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_read_block(fp := input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:187](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L187) · [bgzf.h:190](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_787f4bf5c702b0f4).

- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3173)

  Установите файл для чтения из местоположения, указанного _pos_.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_seek(fp := input_fp; pos := input_pos; whence := input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:127](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L127) · [bgzf.h:135](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_193863d0615ac20f).

- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3189)

  Запишите _length_ byte из _data_ в файл.

  **Результат:** количество фактически записанных byte; -1 при ошибке

  **Форма вызова:**

  ```lm2
  seq\klib\bgzf_write(fp := input_fp; data := input_data; length := input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bgzf.h:104](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L104) · [bgzf.h:112](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bbe2962e08dbdaca).

### Размеры и память контейнеров

| Аргументы | Назначение и использование |
| --- | --- |
| `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Размер элемента, ключ и его размещение в записи либо строковые диапазоны. Addlen/min_cap задают увеличение и минимальную ёмкость контейнера. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L5030)

  получить следующую степень двойки

  **Форма вызова:**

  ```lm2
  seq\stc\c_next_pow2(n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [common.h:284](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L284) · [common.h:285](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0053192868758f75).

- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L5299)

  Аналогично boost::dynamic_bitset / std::bitset

  **Форма вызова:**

  ```lm2
  seq\stc\c_popcount(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L23) · [cbits.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_661e888bfe3d7e20).

- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L5606)

  **Форма вызова:**

  ```lm2
  seq\stc\c_strnstrn(str := input_str; slen := input_slen; needle := input_needle; nlen := input_nlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [common.h:296](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1551b2ca9031f033).

- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L4858)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_arrfreef(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5af6aae7126dd558).

- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L4804)

  Реализация stbds_arr

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_arrgrowf(a := input_a; elemsize := input_elemsize; addlen := input_addlen; min_cap := input_min_cap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L812) · [stb_ds.h:534](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c35c966fdd19f62).

- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L4772)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_hmdel_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; keyoffset := input_keyoffset; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_54e384ec538dab20).

- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L4705)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_hmfree_func(p := input_p; elemsize := input_elemsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:536](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e05defe3141c41e9).

- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L4723)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_hmget_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f794267d886a135f).

- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L4752)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_hmget_key_ts(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; temp := input_temp; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:538](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5ddb6bd12218d75c).

- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L4689)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_hminit_impl(a := input_a; elemsize := input_elemsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:543](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9d091ee7573457a6).

- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L4695)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_hmput_default(a := input_a; elemsize := input_elemsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:539](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1f2a5c9bca062d35).

- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L4732)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_hmput_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:540](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_657ae7af41d95dd2).

- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L4840)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_shmode_func(elemsize := input_elemsize; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:542](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c0923d7e39681fe).

- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L4816)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_stralloc(a := input_a; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c0df1e39f82fde06).

- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L4867)

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_strreset(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_ds.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_893096e1f030d522).

- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L4849)

  нужно #define STBDS_UNIT_TESTS, чтобы вызвать это

  **Форма вызова:**

  ```lm2
  seq\stb\stbds_unit_tests()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [stb_ds.h:526](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L526) · [stb_ds.h:527](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_361fda3e73429a48).

### Битовые наборы

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `self`, `other`, `size`, `value`, `pattern` | Битовый набор, второй набор для операции, число битов и значение заполнения/битовый шаблон. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L4918)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_clone(other := input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:169](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b7675553e296f0df).

- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L5975)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_copy(self := input_self; other := input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:175](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1ae857ae22428f05).

- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L6230)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_drop(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_44a79a73547eb73d).

- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L6222)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_move(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:203](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f95f33144e9950e9).

- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L5989)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_resize(self := input_self; size := input_size; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:184](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_689b62b5f0aafd67).

- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L5040)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_size(self := input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:159](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_19dd638b323e7de6).

- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L5952)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_take(self := input_self; other := input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_114a3aa02750057c).

- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L5753)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_with_pattern(size := input_size; pattern := input_pattern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:215](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_35d64d94bfc95728).

- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L5765)

  **Форма вызова:**

  ```lm2
  seq\stc\cbits_with_size(size := input_size; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cbits.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ea60dd8195a9ff88).

### Корутины, время и ожидание

| Аргументы | Назначение и использование |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Состояние coroutine или таймера и интервал в секундах. В Sleep arg1 задаёт миллисекунды; в GetSystemTimeAsFileTime — место для времени FILETIME. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L5232)

  **Форма вызова:**

  ```lm2
  seq\stc\GetSystemTimeAsFileTime(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:375](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9130f56d572409ce).

- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L5252)

  **Форма вызова:**

  ```lm2
  seq\stc\Sleep(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:376](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_814d56ceb7aedb7d).

- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L6262)

  **Форма вызова:**

  ```lm2
  seq\stc\cco_restart_timer(tm := input_tm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:415](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cf8202c195d3cbf8).

- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L5355)

  **Форма вызова:**

  ```lm2
  seq\stc\cco_sleep_sec(sec := input_sec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:384](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b3d1291644c6a3f8).

- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6011)

  **Форма вызова:**

  ```lm2
  seq\stc\cco_start_timer_sec(tm := input_tm; sec := input_sec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:410](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_36502cebfb22ad23).

- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L5242)

  **Форма вызова:**

  ```lm2
  seq\stc\cco_taskrunner(co := input_co)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:241](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_74261830af78f0a6).

- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6202)

  64-битовое значение, представляющее 1/10-е использование с января 1 1601, 00:00 UTC

  **Форма вызова:**

  ```lm2
  seq\stc\cco_time()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [coroutine.h:378](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L378) · [coroutine.h:378](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5dce750745df44fd).

- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L6249)

  **Форма вызова:**

  ```lm2
  seq\stc\cco_timer_elapsed_sec(tm := input_tm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:423](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_283d1f997ad006b6).

- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L6240)

  **Форма вызова:**

  ```lm2
  seq\stc\cco_timer_expired(tm := input_tm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:419](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9849480239cc5025).

- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L6254)

  **Форма вызова:**

  ```lm2
  seq\stc\cco_timer_remaining_sec(tm := input_tm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:427](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c101cba45f4f8ac1).

### Математические и статистические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Численные аргументы, размер данных и требуемая точность. Func/data задают вычисляемую функцию и её состояние; xmin принимает найденную точку минимума. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | Аллокатор/объект данных, файловый источник или аргументы служебного парсера; suffix_array и n_threads задают выходной индекс и число потоков соответствующего алгоритма. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6031)

  **Результат:** ASCII val для короткого опциона; longopt.val для длинного опциона; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова:**

  ```lm2
  seq\stc\coption_get(opt := input_opt; argc := input_argc; argv := input_argv; shortopts := input_shortopts; longopts := input_longopts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coption.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L103) · [coption.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e923c076bc8143ea).

- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6177)

  **Форма вызова:**

  ```lm2
  seq\stc\coption_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [coption.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f228e61d8d6ee2da).

- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L5542)

  переместить argv[j] на n элементов влево

  **Форма вызова:**

  ```lm2
  seq\stc\coption_permute_(argv := input_argv; j := input_j; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coption.h:94](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L94) · [coption.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f805820a4f496ba2).

- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3157)

  Выделить memory из заблокированной arena

  **Результат:** pointer на memory об успехе; NULL при недостаточности memory или когда len превышает длину блока

  **Форма вызова:**

  ```lm2
  seq\klib\kba_alloc(kba := input_kba; len := input_len; aln := input_aln)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kbarena.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L22) · [kbarena.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_2b30ff58570fae00).

- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2267)

  Получить емкость в byte

  **Форма вызова:**

  ```lm2
  seq\klib\kba_capacity(ba_ := input_ba_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kbarena.h:39](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L39) · [kbarena.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f6d2f072a45130d1).

- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3575)

  Уничтожить заблокированную arena

  **Форма вызова:**

  ```lm2
  seq\klib\kba_destroy(kba := input_kba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kbarena.h:19](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L19) · [kbarena.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7618572d6b658ce5).

- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L3815)

  Инициализировать заблокированную arena

  **Результат:** pointer на заблокированную arena

  **Форма вызова:**

  ```lm2
  seq\klib\kba_init(blen := input_blen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kbarena.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L10) · [kbarena.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bd8c66105a13329d).

- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L3560)

  Восстановить состояние (эффективно освободить всю memory, выделенную после сохранения сопряжения)

  **Форма вызова:**

  ```lm2
  seq\klib\kba_restore(kba := input_kba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kbarena.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L36) · [kbarena.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_45db50e4dcaf93f8).

- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L3566)

  Сохранить состояние

  **Форма вызова:**

  ```lm2
  seq\klib\kba_save(kba := input_kba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kbarena.h:33](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L33) · [kbarena.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ef03f2a5b75c09d2).

- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3141)

  **Форма вызова:**

  ```lm2
  seq\klib\kcalloc(km := input_km; count := input_count; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kalloc.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6bfaf7ab6ec12b22).

- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L3550)

  **Форма вызова:**

  ```lm2
  seq\klib\kclose(handle := input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kopen.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7ed11dd71058eaf8).

- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3269)

  Анализ параметров и argument командной строки

  **Результат:** ASCII для короткого опциона; ko_longopt_t::val для длинного варианта; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова:**

  ```lm2
  seq\klib\ketopt(s := input_s; argc := input_argc; argv := input_argv; permute := input_permute; ostr := input_ostr; longopts := input_longopts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ketopt.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L36) · [ketopt.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_267113ae0eade2bf).

- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L2446)

  **Форма вызова:**

  ```lm2
  seq\klib\ketopt_permute(argv := input_argv; j := input_j; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ketopt.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_164756a04184d721).

- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2308)

  **Форма вызова:**

  ```lm2
  seq\klib\kf_betai(a := input_a; b := input_b; x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kmath.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_066063310a7efb8e).

- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2336)

  дополнительная function ошибок {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/66

  **Пример LMX:**

  ```lm2
  seq\klib\kf_erfc(0.0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 1.0. Пример не запускался (NOT_RUN).

  Источник: [kmath.c:283](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L283) · [kmath.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1d8797c65cb29796).

- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2325)

  **Форма вызова:**

  ```lm2
  seq\klib\kf_gammaq(s := input_s; z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kmath.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1292d6a1fe0b9bfc).

- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2346)

  ****************** Специальные function * *******************

  **Форма вызова:**

  ```lm2
  seq\klib\kf_lgamma(z := input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kmath.c:264](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L264) · [kmath.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f822c21eb8a00132).

- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L3585)

  **Форма вызова:**

  ```lm2
  seq\klib\kfree(km := input_km; ptr := input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kalloc.h:18](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4c0805b572634c48).

- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3593)

  **Форма вызова:**

  ```lm2
  seq\klib\km_destroy(km := input_km)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kalloc.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6c112a6e25587cc7).

- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L3525)

  **Форма вызова:**

  ```lm2
  seq\klib\km_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [kalloc.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_a7848bf20e3dea50).

- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3116)

  **Форма вызова:**

  ```lm2
  seq\klib\km_init2(km_par := input_km_par; min_core_size := input_min_core_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kalloc.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dbf9d7c0252d5a23).

- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L2840)

  **Форма вызова:**

  ```lm2
  seq\klib\km_stat(_km := input__km; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kalloc.h:23](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5690b54fd4babcc9).

- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2275)

  **Форма вызова:**

  ```lm2
  seq\klib\km_stat_print(km := input_km)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kalloc.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6dd29116e31cbe03).

- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3127)

  **Форма вызова:**

  ```lm2
  seq\klib\kmalloc(km := input_km; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kalloc.h:14](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8a4ee7ef195d3fc).

- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L2411)

  Эту function я скопировал где-то несколько лет назад с некоторыми своими модификациями, но забыл исходник.

  **Форма вызова:**

  ```lm2
  seq\klib\kmin_brent(func := input_func; a := input_a; b := input_b; data := input_data; tol := input_tol; xmin := input_xmin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kmath.c:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L87) · [kmath.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_457bab0de5be9faa).

- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L2433)

  **Форма вызова:**

  ```lm2
  seq\klib\kmin_hj(func := input_func; n := input_n; x := input_x; data := input_data; r := input_r; eps := input_eps; max_calls := input_max_calls)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kmath.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_733be385083c2ea9).

- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L2741)

  **Форма вызова:**

  ```lm2
  seq\klib\kn_format(node := input_node; root := input_root; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [knhx.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_60b0e8fef4bd3302).

- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L2568)

  **Форма вызова:**

  ```lm2
  seq\klib\kn_parse(nhx := input_nhx; _n := input__n; _error := input__error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [knhx.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_69f6d1e03ed29dc4).

- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L3730)

  **Форма вызова:**

  ```lm2
  seq\klib\knet_close(fp := input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [knetfile.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebfedf6fb5774ca8).

- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2919)

  Это работает только с локальными файлами.

  **Форма вызова:**

  ```lm2
  seq\klib\knet_dopen(fd := input_fd; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [knetfile.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L53) · [knetfile.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70284ead63756455).

- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2143)

  ***************** Общие процедуры * *******************

  **Форма вызова:**

  ```lm2
  seq\klib\knet_open(fn := input_fn; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [knetfile.c:447](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.c#L447) · [knetfile.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_9f83cf5ffdc79db7).

- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3373)

  Если ->is_ready==0, эта процедура обновляет ->fd; в противном случае он просто читает из ->fd.

  **Форма вызова:**

  ```lm2
  seq\klib\knet_read(fp := input_fp; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [knetfile.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L58) · [knetfile.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1b4b6a2b89a8d2b4).

- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L3358)

  Эта процедура устанавливает только ->offset и ->is_ready=0. . Она не взаимодействует с сервером FTP.

  **Форма вызова:**

  ```lm2
  seq\klib\knet_seek(fp := input_fp; off := input_off; whence := input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [knetfile.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L64) · [knetfile.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ff18aab6c6890b92).

- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8)

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [knetfile.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d2635788711bcae8).

- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8)

  **Форма вызова:** Объявление f() в C99 не задаёт требования к argument

  Источник: [knetfile.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_55800a160677fdd8).

- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L2554)

  **Форма вызова:**

  ```lm2
  seq\klib\kopen(filename := input_filename; fd := input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kopen.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L7)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8b130bd833d3b248).

- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L3757)

  **Форма вызова:**

  ```lm2
  seq\klib\kr_jump_r(r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [krng.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5227200831c24753).

- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L2285)

  **Форма вызова:**

  ```lm2
  seq\klib\kr_splitmix64(x := input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [krng.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_15e106d5859a0bf6).

- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3104)

  **Форма вызова:**

  ```lm2
  seq\klib\krealloc(km := input_km; ptr := input_ptr; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kalloc.h:15](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f79ee37bb30d4da2).

- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3091)

  **Форма вызова:**

  ```lm2
  seq\klib\krelocate(km := input_km; ap := input_ap; n_bytes := input_n_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kalloc.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70387ab551504eea).

- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L2868)

  **Форма вызова:**

  ```lm2
  seq\klib\ksa_bwt(text := input_text; n := input_n; k := input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ksa.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L10)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1ef1fe81deae22a0).

- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L2854)

  **Форма вызова:**

  ```lm2
  seq\klib\ksa_bwt64(text := input_text; n := input_n; k := input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ksa.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6a62bb59ad999d66).

- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L2797)

  **Форма вызова:**

  ```lm2
  seq\klib\ksa_sa(text := input_text; suffix_array := input_suffix_array; n := input_n; k := input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ksa.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ccdc0bc387d82b22).

- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L2781)

  **Форма вызова:**

  ```lm2
  seq\klib\ksa_sa64(text := input_text; suffix_array := input_suffix_array; n := input_n; k := input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ksa.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0a4b483227fbe3ae).

- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L2976)

  **Форма вызова:**

  ```lm2
  seq\klib\kt_for(n_threads := input_n_threads; func := input_func; data := input_data; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kthread.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82b9d4ab2138a4b3).

- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L2961)

  **Форма вызова:**

  ```lm2
  seq\klib\kt_pipeline(n_threads := input_n_threads; func := input_func; shared_data := input_shared_data; n_steps := input_n_steps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [kthread.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8efff6fdce9faf4f).

<a id="example-capi_1d8797c65cb29796"></a>
#### Пример: `seq\kf_erfc`

Вычисление дополнительной функции ошибок в нуле.

```lm2
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: seq\kf_erfc(x := x)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_klib\Examples\usage\run()
```

Проверка ожидает нативный результат: `1.0 ± 0.000000000001`.

[Пример LMX](../../docs/core_catalog/bindings/base_klib.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/base_klib.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.
