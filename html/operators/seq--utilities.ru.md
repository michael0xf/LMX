# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2522) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5560) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5801) | Типизированные контейнеры, строки, представления и регулярные выражения. |

<a id="purpose-utilities"></a>
## Размеры, память и операции контейнеров

Служебные семейства обслуживают динамические массивы, битовые наборы, потоки BGZF и корутины. Математические функции рядом принимают собственные численные аргументы и не являются операциями изменения контейнера.

### Потоки BGZF

| Аргументы | Назначение и использование |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | Поток BGZF, байты и длина порции; delim выбирает границу строки. Pos/whence задаёт виртуальную позицию в сжатом потоке. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4324)

  Проверьте, присутствует ли маркер конца файла BGZF (EOF).

  **Результат:** 1, если присутствует EOF; 0, если нет или ошибка ввода-вывода

  **Форма вызова [`bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4324):**

  ```lm2
  seq\klib\bgzf_check_EOF(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-460)

  Источник: [bgzf.h:137](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L137) · [bgzf.h:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_87da63c2c0b7a463).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_check_EOF](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)

- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4331)

  Закройте BGZF и освободите все связанные ресурсы.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4331):**

  ```lm2
  seq\klib\bgzf_close(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-433)

  Источник: [bgzf.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L86) · [bgzf.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f50ac6a22fbbccee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_close](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)

- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3307)

  Откройте существующий file descriptor для чтения или записи.

  **Результат:** обработчик файлов BGZF; 0 при ошибке

  **Форма вызова [`bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3307):**

  ```lm2
  seq\klib\bgzf_dopen(input_fd input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-154)

  Источник: [bgzf.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L69) · [bgzf.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_485ef2424e2c4cf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_dopen](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)

- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4337)

  Запишите данные из buffer в файл.

  **Форма вызова [`bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4337):**

  ```lm2
  seq\klib\bgzf_flush(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-391)

  Источник: [bgzf.h:114](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L114) · [bgzf.h:117](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebd7fe240f351982).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_flush](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)

- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3590)

  Сбросить файл, если оставшийся размер buffer меньше _size_.

  **Форма вызова [`bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3590):**

  ```lm2
  seq\klib\bgzf_flush_try(input_fp input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-407)

  Источник: [bgzf.h:165](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L165) · [bgzf.h:168](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_56fe30f9a753d09e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_flush_try](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)

- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4344)

  Прочитайте один byte из файла BGZF. Это быстрее, чем bgzf_read().

  **Результат:** чтение byte; -1 о конце файла или ошибке

  **Форма вызова [`bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4344):**

  ```lm2
  seq\klib\bgzf_getc(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-505)

  Источник: [bgzf.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L170) · [bgzf.h:175](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_81ab0deea6128d3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_getc](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)

- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3577)

  Прочитайте одну строку из файла BGZF. Это быстрее, чем bgzf_getc().

  **Результат:** длина string; 0 в конце файла; отрицательный результат по ошибке

  **Форма вызова [`bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3577):**

  ```lm2
  seq\klib\bgzf_getline(input_fp input_delim input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-525)

  Источник: [bgzf.h:177](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L177) · [bgzf.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_349a1e80170a7bc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_getline](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)

- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2564)

  Проверьте, имеет ли файл format BGZF.

  **Результат:** 1, если _fn_ равен BGZF; 0 , если нет или ошибка ввода-вывода

  **Форма вызова [`bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2564):**

  ```lm2
  seq\klib\bgzf_is_bgzf(input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-493)

  Источник: [bgzf.h:145](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L145) · [bgzf.h:151](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_95c28d4ddeed065c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_is_bgzf](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)

- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2585)

  Откройте указанный файл для чтения или записи.

  **Форма вызова [`bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2585):**

  ```lm2
  seq\klib\bgzf_open(input_path input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-137)

  Источник: [bgzf.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L81) · [bgzf.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8853ded5ecc1cf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_open](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)

- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3606)

  Считайте до _length_ byte из файла, хранящегося в _data_.

  **Результат:** количество фактически прочитанных byte; 0 при конце файла и -1 при ошибке.

  **Форма вызова [`bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3606):**

  ```lm2
  seq\klib\bgzf_read(input_fp input_data input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-363)

  Источник: [bgzf.h:94](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L94) · [bgzf.h:102](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82e5a7ae726769ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_read](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)

- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4350)

  Прочтите следующий блок BGZF.

  **Форма вызова [`bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4350):**

  ```lm2
  seq\klib\bgzf_read_block(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-328)

  Источник: [bgzf.h:187](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L187) · [bgzf.h:190](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_787f4bf5c702b0f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_read_block](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)

- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3561)

  Установите файл для чтения из местоположения, указанного _pos_.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3561):**

  ```lm2
  seq\klib\bgzf_seek(input_fp input_pos input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-472)

  Источник: [bgzf.h:127](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L127) · [bgzf.h:135](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_193863d0615ac20f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_seek](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)

- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3533)

  Запишите _length_ byte из _data_ в файл.

  **Результат:** количество фактически записанных byte; -1 при ошибке

  **Форма вызова [`bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3533):**

  ```lm2
  seq\klib\bgzf_write(input_fp input_data input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bgzf.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-414)

  Источник: [bgzf.h:104](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L104) · [bgzf.h:112](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bbe2962e08dbdaca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_write](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)

### Размеры и память контейнеров

| Аргументы | Назначение и использование |
| --- | --- |
| `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Размер элемента, ключ и его размещение в записи либо строковые диапазоны. Addlen/min_cap задают увеличение и минимальную ёмкость контейнера. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6220)

  получить следующую степень двойки

  **Форма вызова [`c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6220):**

  ```lm2
  seq\stc\c_next_pow2(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-285)

  Источник: [common.h:284](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L284) · [common.h:285](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0053192868758f75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7431)

  Аналогично boost::dynamic_bitset / std::bitset

  **Форма вызова [`c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7431):**

  ```lm2
  seq\stc\c_popcount(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-73) · [cbits.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-75) · [cbits.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-77)

  Источник: [cbits.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L23) · [cbits.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_661e888bfe3d7e20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6311)

  **Форма вызова [`c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6311):**

  ```lm2
  seq\stc\c_strnstrn(input_str input_slen input_needle input_nlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-296)

  Источник: [common.h:296](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1551b2ca9031f033).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5739)

  **Форма вызова [`stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5739):**

  ```lm2
  seq\stb\stbds_arrfreef(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-855)

  Источник: [stb_ds.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L535) · [stb_ds.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5af6aae7126dd558).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5685)

  Реализация stbds_arr

  **Форма вызова [`stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5685):**

  ```lm2
  seq\stb\stbds_arrgrowf(input_a input_elemsize input_addlen input_min_cap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-819)

  Источник: [stb_ds.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L812) · [stb_ds.h:534](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c35c966fdd19f62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5653)

  **Форма вызова [`stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5653):**

  ```lm2
  seq\stb\stbds_hmdel_key(input_a input_elemsize input_key input_keysize input_keyoffset input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1512)

  Источник: [stb_ds.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L541) · [stb_ds.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_54e384ec538dab20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5586)

  **Форма вызова [`stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5586):**

  ```lm2
  seq\stb\stbds_hmfree_func(input_p input_elemsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1273)

  Источник: [stb_ds.h:536](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L536) · [stb_ds.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e05defe3141c41e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5604)

  **Форма вызова [`stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5604):**

  ```lm2
  seq\stb\stbds_hmget_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1362)

  Источник: [stb_ds.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L537) · [stb_ds.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f794267d886a135f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5633)

  **Форма вызова [`stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5633):**

  ```lm2
  seq\stb\stbds_hmget_key_ts(input_a input_elemsize input_key input_keysize input_temp input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1327)

  Источник: [stb_ds.h:538](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L538) · [stb_ds.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5ddb6bd12218d75c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5570)

  **Форма вызова [`stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5570):**

  ```lm2
  seq\stb\stbds_hminit_impl(input_a input_elemsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1349)

  Источник: [stb_ds.h:543](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L543) · [stb_ds.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9d091ee7573457a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5576)

  **Форма вызова [`stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5576):**

  ```lm2
  seq\stb\stbds_hmput_default(input_a input_elemsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1376)

  Источник: [stb_ds.h:539](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L539) · [stb_ds.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1f2a5c9bca062d35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5613)

  **Форма вызова [`stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5613):**

  ```lm2
  seq\stb\stbds_hmput_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1393)

  Источник: [stb_ds.h:540](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L540) · [stb_ds.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_657ae7af41d95dd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5721)

  **Форма вызова [`stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5721):**

  ```lm2
  seq\stb\stbds_shmode_func(input_elemsize input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1501)

  Источник: [stb_ds.h:542](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L542) · [stb_ds.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c0923d7e39681fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5709)

  **Форма вызова [`stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5709):**

  ```lm2
  seq\stb\stbds_stralloc(input_a input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1591)

  Источник: [stb_ds.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L523) · [stb_ds.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c0df1e39f82fde06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5748)

  **Форма вызова [`stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5748):**

  ```lm2
  seq\stb\stbds_strreset(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1639)

  Источник: [stb_ds.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L524) · [stb_ds.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_893096e1f030d522).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5730)

  нужно #define STBDS_UNIT_TESTS, чтобы вызвать это

  **Форма вызова [`stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5730):**

  ```lm2
  seq\stb\stbds_unit_tests()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [stb_ds.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1682)

  Источник: [stb_ds.h:526](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L526) · [stb_ds.h:527](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_361fda3e73429a48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

### Битовые наборы

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `self`, `other`, `size`, `value`, `pattern` | Битовый набор, второй набор для операции, число битов и значение заполнения/битовый шаблон. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5829)

  **Форма вызова [`cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5829):**

  ```lm2
  seq\stc\cbits_clone(input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-169)

  Источник: [cbits.h:169](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b7675553e296f0df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6602)

  **Форма вызова [`cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6602):**

  ```lm2
  seq\stc\cbits_copy(input_self input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-175)

  Источник: [cbits.h:175](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1ae857ae22428f05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L7095)

  **Форма вызова [`cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L7095):**

  ```lm2
  seq\stc\cbits_drop(input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-158)

  Источник: [cbits.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_44a79a73547eb73d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L7087)

  **Форма вызова [`cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L7087):**

  ```lm2
  seq\stc\cbits_move(input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-203)

  Источник: [cbits.h:203](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f95f33144e9950e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6568)

  **Форма вызова [`cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6568):**

  ```lm2
  seq\stc\cbits_resize(input_self input_size input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-184)

  Источник: [cbits.h:184](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_689b62b5f0aafd67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7137)

  **Форма вызова [`cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7137):**

  ```lm2
  seq\stc\cbits_size(input_self)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-159)

  Источник: [cbits.h:159](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_19dd638b323e7de6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6554)

  **Форма вызова [`cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6554):**

  ```lm2
  seq\stc\cbits_take(input_self input_other)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-161)

  Источник: [cbits.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_114a3aa02750057c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6350)

  **Форма вызова [`cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6350):**

  ```lm2
  seq\stc\cbits_with_pattern(input_size input_pattern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-215)

  Источник: [cbits.h:215](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_35d64d94bfc95728).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6338)

  **Форма вызова [`cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6338):**

  ```lm2
  seq\stc\cbits_with_size(input_size input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-209)

  Источник: [cbits.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ea60dd8195a9ff88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

### Корутины, время и ожидание

| Аргументы | Назначение и использование |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Состояние coroutine или таймера и интервал в секундах. В Sleep arg1 задаёт миллисекунды; в GetSystemTimeAsFileTime — место для времени FILETIME. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7336)

  **Форма вызова [`GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7336):**

  ```lm2
  seq\stc\GetSystemTimeAsFileTime(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:375](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9130f56d572409ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7441)

  **Форма вызова [`Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7441):**

  ```lm2
  seq\stc\Sleep(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [coroutine.h:376](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_814d56ceb7aedb7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L7127)

  **Форма вызова [`cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L7127):**

  ```lm2
  seq\stc\cco_restart_timer(input_tm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-415)

  Источник: [coroutine.h:415](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cf8202c195d3cbf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6175)

  **Форма вызова [`cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6175):**

  ```lm2
  seq\stc\cco_sleep_sec(input_sec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-384) · [coroutine.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-395)

  Источник: [coroutine.h:384](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b3d1291644c6a3f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6613)

  **Форма вызова [`cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6613):**

  ```lm2
  seq\stc\cco_start_timer_sec(input_tm input_sec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-410)

  Источник: [coroutine.h:410](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_36502cebfb22ad23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7346)

  **Форма вызова [`cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7346):**

  ```lm2
  seq\stc\cco_taskrunner(input_co)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [coroutine.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-258)

  Источник: [coroutine.h:241](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_74261830af78f0a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L7051)

  64-битовое значение, представляющее 1/10-е использование с января 1 1601, 00:00 UTC

  **Форма вызова [`cco_time`](../../docs/core_catalog/bindings/seq.lm2#L7051):**

  ```lm2
  seq\stc\cco_time()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке — варианты исходников:** [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-378) · [coroutine.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-389)

  Источник: [coroutine.h:378](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5dce750745df44fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L7105)

  **Форма вызова [`cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L7105):**

  ```lm2
  seq\stc\cco_timer_elapsed_sec(input_tm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-423)

  Источник: [coroutine.h:423](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_283d1f997ad006b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L7119)

  **Форма вызова [`cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L7119):**

  ```lm2
  seq\stc\cco_timer_expired(input_tm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-419)

  Источник: [coroutine.h:419](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9849480239cc5025).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L7110)

  **Форма вызова [`cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L7110):**

  ```lm2
  seq\stc\cco_timer_remaining_sec(input_tm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-427)

  Источник: [coroutine.h:427](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c101cba45f4f8ac1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

### Математические и статистические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Численные аргументы, размер данных и требуемая точность. Func/data задают вычисляемую функцию и её состояние; xmin принимает найденную точку минимума. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | Аллокатор/объект данных, файловый источник или аргументы служебного парсера; suffix_array и n_threads задают выходной индекс и число потоков соответствующего алгоритма. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6740)

  **Результат:** ASCII val для короткого опциона; longopt.val для длинного опциона; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова [`coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6740):**

  ```lm2
  seq\stc\coption_get(input_opt input_argc input_argv input_shortopts input_longopts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-108)

  Источник: [coption.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L103) · [coption.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e923c076bc8143ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L7042)

  **Форма вызова [`coption_init`](../../docs/core_catalog/bindings/seq.lm2#L7042):**

  ```lm2
  seq\stc\coption_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-89)

  Источник: [coption.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f228e61d8d6ee2da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6234)

  переместить argv[j] на n элементов влево

  **Форма вызова [`coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6234):**

  ```lm2
  seq\stc\coption_permute_(input_argv input_j input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-95)

  Источник: [coption.h:94](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L94) · [coption.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f805820a4f496ba2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3701)

  Выделить memory из заблокированной arena

  **Результат:** pointer на memory об успехе; NULL при недостаточности memory или когда len превышает длину блока

  **Форма вызова [`kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3701):**

  ```lm2
  seq\klib\kba_alloc(input_kba input_len input_aln)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kbarena.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-62)

  Источник: [kbarena.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L22) · [kbarena.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_2b30ff58570fae00).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2687)

  Получить емкость в byte

  **Форма вызова [`kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2687):**

  ```lm2
  seq\klib\kba_capacity(input_ba_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kbarena.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-52)

  Источник: [kbarena.h:39](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L39) · [kbarena.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f6d2f072a45130d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4267)

  Уничтожить заблокированную arena

  **Форма вызова [`kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4267):**

  ```lm2
  seq\klib\kba_destroy(input_kba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kbarena.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-42)

  Источник: [kbarena.h:19](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L19) · [kbarena.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7618572d6b658ce5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4577)

  Инициализировать заблокированную arena

  **Результат:** pointer на заблокированную arena

  **Форма вызова [`kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4577):**

  ```lm2
  seq\klib\kba_init(input_blen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kbarena.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-29)

  Источник: [kbarena.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L10) · [kbarena.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bd8c66105a13329d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4252)

  Восстановить состояние (эффективно освободить всю memory, выделенную после сохранения сопряжения)

  **Форма вызова [`kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4252):**

  ```lm2
  seq\klib\kba_restore(input_kba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kbarena.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-96)

  Источник: [kbarena.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L36) · [kbarena.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_45db50e4dcaf93f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4258)

  Сохранить состояние

  **Форма вызова [`kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4258):**

  ```lm2
  seq\klib\kba_save(input_kba)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kbarena.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-86)

  Источник: [kbarena.h:33](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L33) · [kbarena.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ef03f2a5b75c09d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3685)

  **Форма вызова [`kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3685):**

  ```lm2
  seq\klib\kcalloc(input_km input_count input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kalloc.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-157)

  Источник: [kalloc.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6bfaf7ab6ec12b22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L4242)

  **Форма вызова [`kclose`](../../docs/core_catalog/bindings/seq.lm2#L4242):**

  ```lm2
  seq\klib\kclose(input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kopen.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-305)

  Источник: [kopen.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7ed11dd71058eaf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3938)

  Анализ параметров и argument командной строки

  **Результат:** ASCII для короткого опциона; ko_longopt_t::val для длинного варианта; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова [`ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3938):**

  ```lm2
  seq\klib\ketopt(input_s input_argc input_argv input_permute input_ostr input_longopts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-56)

  Источник: [ketopt.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L36) · [ketopt.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_267113ae0eade2bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3095)

  **Форма вызова [`ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3095):**

  ```lm2
  seq\klib\ketopt_permute(input_argv input_j input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-27)

  Источник: [ketopt.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_164756a04184d721).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2709)

  **Форма вызова [`kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2709):**

  ```lm2
  seq\klib\kf_betai(input_a input_b input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kmath.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-405)

  Источник: [kmath.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_066063310a7efb8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2737)

  дополнительная function ошибок {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/66

  **Пример LMX:**

  ```lm2
  seq\klib\kf_erfc(0.0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 1.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2737):**

  ```lm2
  seq\klib\kf_erfc(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kmath.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-287)

  Источник: [kmath.c:283](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L283) · [kmath.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1d8797c65cb29796).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2726)

  **Форма вызова [`kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2726):**

  ```lm2
  seq\klib\kf_gammaq(input_s input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kmath.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-369)

  Источник: [kmath.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1292d6a1fe0b9bfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2747)

  ****************** Специальные function * *******************

  **Форма вызова [`kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2747):**

  ```lm2
  seq\klib\kf_lgamma(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kmath.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-268)

  Источник: [kmath.c:264](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L264) · [kmath.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f822c21eb8a00132).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L4277)

  **Форма вызова [`kfree`](../../docs/core_catalog/bindings/seq.lm2#L4277):**

  ```lm2
  seq\klib\kfree(input_km input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kalloc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-80)

  Источник: [kalloc.h:18](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4c0805b572634c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4285)

  **Форма вызова [`km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4285):**

  ```lm2
  seq\klib\km_destroy(input_km)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kalloc.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-50)

  Источник: [kalloc.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6c112a6e25587cc7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L4217)

  **Форма вызова [`km_init`](../../docs/core_catalog/bindings/seq.lm2#L4217):**

  ```lm2
  seq\klib\km_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [kalloc.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-48)

  Источник: [kalloc.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_a7848bf20e3dea50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3660)

  **Форма вызова [`km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3660):**

  ```lm2
  seq\klib\km_init2(input_km_par input_min_core_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kalloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-38)

  Источник: [kalloc.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dbf9d7c0252d5a23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3292)

  **Форма вызова [`km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3292):**

  ```lm2
  seq\klib\km_stat(input__km input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kalloc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-197)

  Источник: [kalloc.h:23](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5690b54fd4babcc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2695)

  **Форма вызова [`km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2695):**

  ```lm2
  seq\klib\km_stat_print(input_km)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kalloc.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-218)

  Источник: [kalloc.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6dd29116e31cbe03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3671)

  **Форма вызова [`kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3671):**

  ```lm2
  seq\klib\kmalloc(input_km input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kalloc.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-128)

  Источник: [kalloc.h:14](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8a4ee7ef195d3fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3483)

  Эту function я скопировал где-то несколько лет назад с некоторыми своими модификациями, но забыл исходник.

  **Форма вызова [`kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3483):**

  ```lm2
  seq\klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kmath.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-88)

  Источник: [kmath.c:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L87) · [kmath.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_457bab0de5be9faa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3505)

  **Форма вызова [`kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3505):**

  ```lm2
  seq\klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kmath.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-46)

  Источник: [kmath.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_733be385083c2ea9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3891)

  **Форма вызова [`kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3891):**

  ```lm2
  seq\klib\kn_format(input_node input_root input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [knhx.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-145)

  Источник: [knhx.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_60b0e8fef4bd3302).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3193)

  **Форма вызова [`kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3193):**

  ```lm2
  seq\klib\kn_parse(input_nhx input__n input__error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [knhx.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-44)

  Источник: [knhx.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_69f6d1e03ed29dc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4492)

  **Форма вызова [`knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4492):**

  ```lm2
  seq\klib\knet_close(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [knetfile.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-572)

  Источник: [knetfile.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebfedf6fb5774ca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3319)

  Это работает только с локальными файлами.

  **Форма вызова [`knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3319):**

  ```lm2
  seq\klib\knet_dopen(input_fd input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [knetfile.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-495)

  Источник: [knetfile.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L53) · [knetfile.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70284ead63756455).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2553)

  ***************** Общие процедуры * *******************

  **Форма вызова [`knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2553):**

  ```lm2
  seq\klib\knet_open(input_fn input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [knetfile.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-451)

  Источник: [knetfile.c:447](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.c#L447) · [knetfile.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_9f83cf5ffdc79db7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L4042)

  Если ->is_ready==0, эта процедура обновляет ->fd; в противном случае он просто читает из ->fd.

  **Форма вызова [`knet_read`](../../docs/core_catalog/bindings/seq.lm2#L4042):**

  ```lm2
  seq\klib\knet_read(input_fp input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [knetfile.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-503)

  Источник: [knetfile.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L58) · [knetfile.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1b4b6a2b89a8d2b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L4027)

  Эта процедура устанавливает только ->offset и ->is_ready=0. . Она не взаимодействует с сервером FTP.

  **Форма вызова [`knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L4027):**

  ```lm2
  seq\klib\knet_seek(input_fp input_off input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [knetfile.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-531)

  Источник: [knetfile.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L64) · [knetfile.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ff18aab6c6890b92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8)

  **Форма вызова `knet_win32_destroy`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [knetfile.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-139)

  Источник: [knetfile.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d2635788711bcae8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8)

  **Форма вызова `knet_win32_init`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [knetfile.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-134)

  Источник: [knetfile.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_55800a160677fdd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L3179)

  **Форма вызова [`kopen`](../../docs/core_catalog/bindings/seq.lm2#L3179):**

  ```lm2
  seq\klib\kopen(input_filename input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kopen.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-236)

  Источник: [kopen.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L7)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8b130bd833d3b248).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4519)

  **Форма вызова [`kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4519):**

  ```lm2
  seq\klib\kr_jump_r(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-27)

  Источник: [krng.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5227200831c24753).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4596)

  **Форма вызова [`kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4596):**

  ```lm2
  seq\klib\kr_splitmix64(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-8)

  Источник: [krng.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_15e106d5859a0bf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3648)

  **Форма вызова [`krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3648):**

  ```lm2
  seq\klib\krealloc(input_km input_ptr input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kalloc.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-168)

  Источник: [kalloc.h:15](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f79ee37bb30d4da2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3635)

  **Форма вызова [`krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3635):**

  ```lm2
  seq\klib\krelocate(input_km input_ap input_n_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kalloc.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-187)

  Источник: [kalloc.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70387ab551504eea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4176)

  **Форма вызова [`ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4176):**

  ```lm2
  seq\klib\ksa_bwt(input_text input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

  Источник: [ksa.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L10)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1ef1fe81deae22a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4162)

  **Форма вызова [`ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4162):**

  ```lm2
  seq\klib\ksa_bwt64(input_text input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

  Источник: [ksa.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6a62bb59ad999d66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3249)

  **Форма вызова [`ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3249):**

  ```lm2
  seq\klib\ksa_sa(input_text input_suffix_array input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

  Источник: [ksa.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ccdc0bc387d82b22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3233)

  **Форма вызова [`ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3233):**

  ```lm2
  seq\klib\ksa_sa64(input_text input_suffix_array input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

  Источник: [ksa.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0a4b483227fbe3ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3361)

  **Форма вызова [`kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3361):**

  ```lm2
  seq\klib\kt_for(input_n_threads input_func input_data input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kthread.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-48)

  Источник: [kthread.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82b9d4ab2138a4b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3376)

  **Форма вызова [`kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3376):**

  ```lm2
  seq\klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kthread.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-228)

  Источник: [kthread.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8efff6fdce9faf4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

<a id="example-capi_1d8797c65cb29796"></a>
#### Пример: `seq\kf_erfc`

Вычисление дополнительной функции ошибок в нуле.

```lm2
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: seq\kf_erfc(x)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_klib\Examples\usage\run()
```

Проверка ожидает нативный результат: `1.0 ± 0.000000000001`.

[Пример LMX](../../docs/core_catalog/bindings/base_klib.help.lm2#L42) · [Проверка LMX](../../docs/core_catalog/bindings/base_klib.help.lm2#L54)

Статус исполнения проверок: `NOT_RUN`.
