# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_klib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2548) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5585) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5825) | Типизированные контейнеры, строки, представления и регулярные выражения. |

<a id="purpose-utilities"></a>
## Размеры, память и операции контейнеров

Служебные семейства обслуживают динамические массивы, битовые наборы, потоки BGZF и корутины. Математические функции рядом принимают собственные численные аргументы и не являются операциями изменения контейнера.

### Потоки BGZF

| Аргументы | Назначение и использование |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | Поток BGZF, байты и длина порции; delim выбирает границу строки. Pos/whence задаёт виртуальную позицию в сжатом потоке. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4343)

  Проверьте, присутствует ли маркер конца файла BGZF (EOF).

  **Результат:** 1, если присутствует EOF; 0, если нет или ошибка ввода-вывода

  **Форма вызова [`bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4343):**

  ```lm2
  seq\klib\bgzf_check_EOF(input_fp)
  ```

  **Реализация C:** [bgzf.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-460)

  Источник: [bgzf.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-137) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336) · [bgzf.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_87da63c2c0b7a463).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:143 (klib: bgzf_check_EOF)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4350)

  Закройте BGZF и освободите все связанные ресурсы.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4350):**

  ```lm2
  seq\klib\bgzf_close(input_fp)
  ```

  **Реализация C:** [bgzf.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-433)

  Источник: [bgzf.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-86) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336) · [bgzf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f50ac6a22fbbccee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:92 (klib: bgzf_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3320)

  Откройте существующий file descriptor для чтения или записи.

  **Результат:** обработчик файлов BGZF; 0 при ошибке

  **Форма вызова [`bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3320):**

  ```lm2
  seq\klib\bgzf_dopen(input_fd input_mode)
  ```

  **Реализация C:** [bgzf.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-154)

  Источник: [bgzf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3310) · [bgzf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_485ef2424e2c4cf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:77 (klib: bgzf_dopen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3310)

- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4356)

  Запишите данные из buffer в файл.

  **Форма вызова [`bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4356):**

  ```lm2
  seq\klib\bgzf_flush(input_fp)
  ```

  **Реализация C:** [bgzf.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-391)

  Источник: [bgzf.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-114) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336) · [bgzf.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebd7fe240f351982).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:117 (klib: bgzf_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3599)

  Сбросить файл, если оставшийся размер buffer меньше _size_.

  **Форма вызова [`bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3599):**

  ```lm2
  seq\klib\bgzf_flush_try(input_fp input_size)
  ```

  **Реализация C:** [bgzf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-407)

  Источник: [bgzf.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-165) · [Адаптер LMX: seq.lm2:3591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3591) · [bgzf.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-168) · [Адаптер LMX: seq.lm2:3591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_56fe30f9a753d09e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:168 (klib: bgzf_flush_try)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-168) · [Адаптер LMX: seq.lm2:3591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3591)

- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4363)

  Прочитайте один byte из файла BGZF. Это быстрее, чем bgzf_read().

  **Результат:** чтение byte; -1 о конце файла или ошибке

  **Форма вызова [`bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4363):**

  ```lm2
  seq\klib\bgzf_getc(input_fp)
  ```

  **Реализация C:** [bgzf.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-505)

  Источник: [bgzf.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-170) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336) · [bgzf.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_81ab0deea6128d3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:175 (klib: bgzf_getc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3586)

  Прочитайте одну строку из файла BGZF. Это быстрее, чем bgzf_getc().

  **Результат:** длина string; 0 в конце файла; отрицательный результат по ошибке

  **Форма вызова [`bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3586):**

  ```lm2
  seq\klib\bgzf_getline(input_fp input_delim input_str)
  ```

  **Реализация C:** [bgzf.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-525)

  Источник: [bgzf.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-177) · [Адаптер LMX: seq.lm2:3575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3575) · [bgzf.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:3575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_349a1e80170a7bc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:185 (klib: bgzf_getline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:3575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3575)

- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2593)

  Проверьте, имеет ли файл format BGZF.

  **Результат:** 1, если _fn_ равен BGZF; 0 , если нет или ошибка ввода-вывода

  **Форма вызова [`bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2593):**

  ```lm2
  seq\klib\bgzf_is_bgzf(input_fn)
  ```

  <a id="worked-capi_95c28d4ddeed065c"></a>
  **Пример на LMX · `bgzf_is_bgzf`**

  Сохраним ответ `bgzf_is_bgzf` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0, flag := seq\klib\bgzf_is_bgzf(fn)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bgzf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-493)

  Источник: [bgzf.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-145) · [Адаптер LMX: seq.lm2:2586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2586) · [bgzf.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-151) · [Адаптер LMX: seq.lm2:2586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2586)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_95c28d4ddeed065c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:151 (klib: bgzf_is_bgzf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-151) · [Адаптер LMX: seq.lm2:2586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2586)

- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2613)

  Откройте указанный файл для чтения или записи.

  **Форма вызова [`bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2613):**

  ```lm2
  seq\klib\bgzf_open(input_path input_mode)
  ```

  **Реализация C:** [bgzf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-137)

  Источник: [bgzf.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-81) · [Адаптер LMX: seq.lm2:2606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2606) · [bgzf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-84) · [Адаптер LMX: seq.lm2:2606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2606)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8853ded5ecc1cf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:84 (klib: bgzf_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-84) · [Адаптер LMX: seq.lm2:2606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2606)

- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3615)

  Считайте до _length_ byte из файла, хранящегося в _data_.

  **Результат:** количество фактически прочитанных byte; 0 при конце файла и -1 при ошибке.

  **Форма вызова [`bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3615):**

  ```lm2
  seq\klib\bgzf_read(input_fp input_data input_length)
  ```

  **Реализация C:** [bgzf.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-363)

  Источник: [bgzf.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-94) · [Адаптер LMX: seq.lm2:3604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3604) · [bgzf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:3604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82e5a7ae726769ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:102 (klib: bgzf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:3604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3604)

- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4369)

  Прочтите следующий блок BGZF.

  **Форма вызова [`bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4369):**

  ```lm2
  seq\klib\bgzf_read_block(input_fp)
  ```

  **Реализация C:** [bgzf.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-328)

  Источник: [bgzf.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-187) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336) · [bgzf.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-190) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_787f4bf5c702b0f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:190 (klib: bgzf_read_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-190) · [Адаптер LMX: seq.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4336)

- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3570)

  Установите файл для чтения из местоположения, указанного _pos_.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3570):**

  ```lm2
  seq\klib\bgzf_seek(input_fp input_pos input_whence)
  ```

  **Реализация C:** [bgzf.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-472)

  Источник: [bgzf.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-127) · [Адаптер LMX: seq.lm2:3559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3559) · [bgzf.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-135) · [Адаптер LMX: seq.lm2:3559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3559)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_193863d0615ac20f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:135 (klib: bgzf_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-135) · [Адаптер LMX: seq.lm2:3559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3559)

- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3542)

  Запишите _length_ byte из _data_ в файл.

  **Результат:** количество фактически записанных byte; -1 при ошибке

  **Форма вызова [`bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3542):**

  ```lm2
  seq\klib\bgzf_write(input_fp input_data input_length)
  ```

  **Реализация C:** [bgzf.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-414)

  Источник: [bgzf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-104) · [Адаптер LMX: seq.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3531) · [bgzf.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-112) · [Адаптер LMX: seq.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bbe2962e08dbdaca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:112 (klib: bgzf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-112) · [Адаптер LMX: seq.lm2:3531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3531)

### Размеры и память контейнеров

| Аргументы | Назначение и использование |
| --- | --- |
| `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Размер элемента, ключ и его размещение в записи либо строковые диапазоны. Addlen/min_cap задают увеличение и минимальную ёмкость контейнера. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6212)

  получить следующую степень двойки

  **Форма вызова [`c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6212):**

  ```lm2
  seq\stc\c_next_pow2(input_n)
  ```

  **Реализация в заголовке:** [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-285) · [Адаптер LMX: seq.lm2:6206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6206)

  Источник: [common.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-284) · [Адаптер LMX: seq.lm2:6206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6206) · [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-285) · [Адаптер LMX: seq.lm2:6206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0053192868758f75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7424)

  Аналогично boost::dynamic_bitset / std::bitset

  **Форма вызова [`c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7424):**

  ```lm2
  seq\stc\c_popcount(input_x)
  ```

  <a id="worked-capi_661e888bfe3d7e20"></a>
  **Пример на LMX · `c_popcount`**

  Сравним результат `c_popcount` с порогом 16, включая саму границу.

  ```lm2
  int: measured := seq\stc\c_popcount(x), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  #include <stdio.h>
  #include "cbits.h"

  int main(void) { cbits bset = cbits_with_size(23, true); cbits_reset(&bset, 9);
  cbits_resize(&bset, 43, ложь);

  printf("%4d: ", (int)cbits_size(&bset)); c_forrange (i, cbits_size(&bset)) printf("%d", cbits_at(&bset, i)); puts("");
  cbits_set(&bset, 28);
  cbits_resize(&bset, 77, правда); cbits_resize(&bset, 93, ложь); cbits_resize(&bset, 102, правда); cbits_set_value(&bset, 99, ложь);

  printf("%4d: ", (int)cbits_size(&bset)); c_forrange (i, cbits_size(&bset)) printf("%d", cbits_at(&bset, i)); ставит("");

  cbits_drop(&bset); }

  </details>

  **Реализация в заголовке — варианты исходников:** [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:7418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7418) · [cbits.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-75) · [Адаптер LMX: seq.lm2:7418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7418) · [cbits.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:7418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7418)

  Источник: [cbits.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-23) · [Адаптер LMX: seq.lm2:7418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7418) · [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:7418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_661e888bfe3d7e20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6303)

  **Форма вызова [`c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6303):**

  ```lm2
  seq\stc\c_strnstrn(input_str input_slen input_needle input_nlen)
  ```

  **Реализация в заголовке:** [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-296) · [Адаптер LMX: seq.lm2:6292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6292)

  Источник: [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-296) · [Адаптер LMX: seq.lm2:6292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1551b2ca9031f033).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5760)

  **Форма вызова [`stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5760):**

  ```lm2
  seq\stb\stbds_arrfreef(input_a)
  ```

  **Реализация в заголовке:** [stb_ds.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-855) · [Адаптер LMX: seq.lm2:5756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5756)

  Источник: [stb_ds.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-535) · [Адаптер LMX: seq.lm2:5756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5756) · [stb_ds.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-535) · [Адаптер LMX: seq.lm2:5756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5af6aae7126dd558).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5706)

  Реализация stbds_arr

  **Форма вызова [`stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5706):**

  ```lm2
  seq\stb\stbds_arrgrowf(input_a input_elemsize input_addlen input_min_cap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  int *prev_allocs[65536];
  int num_prev;

  </details>

  **Реализация в заголовке:** [stb_ds.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-819) · [Адаптер LMX: seq.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5696)

  Источник: [stb_ds.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-812) · [Адаптер LMX: seq.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5696) · [stb_ds.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-534) · [Адаптер LMX: seq.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5696)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c35c966fdd19f62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5677)

  **Форма вызова [`stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5677):**

  ```lm2
  seq\stb\stbds_hmdel_key(input_a input_elemsize input_key input_keysize input_keyoffset input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1512) · [Адаптер LMX: seq.lm2:5663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5663)

  Источник: [stb_ds.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-541) · [Адаптер LMX: seq.lm2:5663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5663) · [stb_ds.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-541) · [Адаптер LMX: seq.lm2:5663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5663)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_54e384ec538dab20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5611)

  **Форма вызова [`stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5611):**

  ```lm2
  seq\stb\stbds_hmfree_func(input_p input_elemsize)
  ```

  **Реализация в заголовке:** [stb_ds.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1273) · [Адаптер LMX: seq.lm2:5605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5605)

  Источник: [stb_ds.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-536) · [Адаптер LMX: seq.lm2:5605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5605) · [stb_ds.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-536) · [Адаптер LMX: seq.lm2:5605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5605)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e05defe3141c41e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5629)

  **Форма вызова [`stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5629):**

  ```lm2
  seq\stb\stbds_hmget_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1362) · [Адаптер LMX: seq.lm2:5616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616)

  Источник: [stb_ds.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-537) · [Адаптер LMX: seq.lm2:5616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616) · [stb_ds.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-537) · [Адаптер LMX: seq.lm2:5616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f794267d886a135f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5658)

  **Форма вызова [`stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5658):**

  ```lm2
  seq\stb\stbds_hmget_key_ts(input_a input_elemsize input_key input_keysize input_temp input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1327) · [Адаптер LMX: seq.lm2:5643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5643)

  Источник: [stb_ds.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-538) · [Адаптер LMX: seq.lm2:5643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5643) · [stb_ds.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-538) · [Адаптер LMX: seq.lm2:5643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5643)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5ddb6bd12218d75c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5595)

  **Форма вызова [`stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5595):**

  ```lm2
  seq\stb\stbds_hminit_impl(input_a input_elemsize)
  ```

  **Реализация в заголовке:** [stb_ds.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1349) · [Адаптер LMX: seq.lm2:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588)

  Источник: [stb_ds.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-543) · [Адаптер LMX: seq.lm2:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588) · [stb_ds.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-543) · [Адаптер LMX: seq.lm2:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9d091ee7573457a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5601)

  **Форма вызова [`stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5601):**

  ```lm2
  seq\stb\stbds_hmput_default(input_a input_elemsize)
  ```

  **Реализация в заголовке:** [stb_ds.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1376) · [Адаптер LMX: seq.lm2:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588)

  Источник: [stb_ds.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-539) · [Адаптер LMX: seq.lm2:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588) · [stb_ds.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-539) · [Адаптер LMX: seq.lm2:5588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5588)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1f2a5c9bca062d35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5638)

  **Форма вызова [`stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5638):**

  ```lm2
  seq\stb\stbds_hmput_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1393) · [Адаптер LMX: seq.lm2:5616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616)

  Источник: [stb_ds.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-540) · [Адаптер LMX: seq.lm2:5616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616) · [stb_ds.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-540) · [Адаптер LMX: seq.lm2:5616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5616)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_657ae7af41d95dd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5742)

  **Форма вызова [`stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5742):**

  ```lm2
  seq\stb\stbds_shmode_func(input_elemsize input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1501) · [Адаптер LMX: seq.lm2:5735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5735)

  Источник: [stb_ds.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-542) · [Адаптер LMX: seq.lm2:5735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5735) · [stb_ds.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-542) · [Адаптер LMX: seq.lm2:5735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c0923d7e39681fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5730)

  **Форма вызова [`stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5730):**

  ```lm2
  seq\stb\stbds_stralloc(input_a input_str)
  ```

  **Реализация в заголовке:** [stb_ds.h:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1591) · [Адаптер LMX: seq.lm2:5723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5723)

  Источник: [stb_ds.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-523) · [Адаптер LMX: seq.lm2:5723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5723) · [stb_ds.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-523) · [Адаптер LMX: seq.lm2:5723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5723)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c0df1e39f82fde06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5769)

  **Форма вызова [`stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5769):**

  ```lm2
  seq\stb\stbds_strreset(input_a)
  ```

  **Реализация в заголовке:** [stb_ds.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1639) · [Адаптер LMX: seq.lm2:5765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5765)

  Источник: [stb_ds.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-524) · [Адаптер LMX: seq.lm2:5765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5765) · [stb_ds.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-524) · [Адаптер LMX: seq.lm2:5765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_893096e1f030d522).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5751)

  нужно #define STBDS_UNIT_TESTS, чтобы вызвать это

  **Форма вызова [`stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5751):**

  ```lm2
  seq\stb\stbds_unit_tests()
  ```

  **Реализация в заголовке:** [stb_ds.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1682) · [Адаптер LMX: seq.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5746)

  Источник: [stb_ds.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-526) · [Адаптер LMX: seq.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5746) · [stb_ds.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-527) · [Адаптер LMX: seq.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5746)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_361fda3e73429a48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

### Битовые наборы

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `self`, `other`, `size`, `value`, `pattern` | Битовый набор, второй набор для операции, число битов и значение заполнения/битовый шаблон. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5857)

  **Форма вызова [`cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5857):**

  ```lm2
  seq\stc\cbits_clone(input_other)
  ```

  **Реализация в заголовке:** [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-169) · [Адаптер LMX: seq.lm2:5852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5852)

  Источник: [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-169) · [Адаптер LMX: seq.lm2:5852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5852)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b7675553e296f0df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6589)

  **Форма вызова [`cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6589):**

  ```lm2
  seq\stc\cbits_copy(input_self input_other)
  ```

  **Реализация в заголовке:** [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:6582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6582)

  Источник: [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:6582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1ae857ae22428f05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L7086)

  **Форма вызова [`cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L7086):**

  ```lm2
  seq\stc\cbits_drop(input_self)
  ```

  **Реализация в заголовке:** [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:7082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7082)

  Источник: [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:7082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7082)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_44a79a73547eb73d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L7078)

  **Форма вызова [`cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L7078):**

  ```lm2
  seq\stc\cbits_move(input_self)
  ```

  **Реализация в заголовке:** [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-203) · [Адаптер LMX: seq.lm2:7073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7073)

  Источник: [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-203) · [Адаптер LMX: seq.lm2:7073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f95f33144e9950e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6555)

  **Форма вызова [`cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6555):**

  ```lm2
  seq\stc\cbits_resize(input_self input_size input_value)
  ```

  **Реализация в заголовке:** [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-184) · [Адаптер LMX: seq.lm2:6546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6546)

  Источник: [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-184) · [Адаптер LMX: seq.lm2:6546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_689b62b5f0aafd67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7128)

  **Форма вызова [`cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7128):**

  ```lm2
  seq\stc\cbits_size(input_self)
  ```

  <a id="worked-capi_19dd638b323e7de6"></a>
  **Пример на LMX · `cbits_size`**

  Соберём входные данные для `cbits_size` в одном описании метода.

  ```lm2
  ReadCbitsSize:
      const: @seq\stc\cbits: self
      return: seq\stc\isize
      run:
          return: seq\stc\cbits_size(self)
  ```

  При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-159) · [Адаптер LMX: seq.lm2:7123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7123)

  Источник: [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-159) · [Адаптер LMX: seq.lm2:7123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_19dd638b323e7de6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6541)

  **Форма вызова [`cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6541):**

  ```lm2
  seq\stc\cbits_take(input_self input_other)
  ```

  **Реализация в заголовке:** [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6534)

  Источник: [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_114a3aa02750057c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6341)

  **Форма вызова [`cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6341):**

  ```lm2
  seq\stc\cbits_with_pattern(input_size input_pattern)
  ```

  **Реализация в заголовке:** [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-215) · [Адаптер LMX: seq.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6334)

  Источник: [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-215) · [Адаптер LMX: seq.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_35d64d94bfc95728).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6329)

  **Форма вызова [`cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6329):**

  ```lm2
  seq\stc\cbits_with_size(input_size input_value)
  ```

  **Реализация в заголовке:** [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6322)

  Источник: [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ea60dd8195a9ff88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

### Корутины, время и ожидание

| Аргументы | Назначение и использование |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Состояние coroutine или таймера и интервал в секундах. В Sleep arg1 задаёт миллисекунды; в GetSystemTimeAsFileTime — место для времени FILETIME. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7325)

  **Форма вызова [`GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7325):**

  ```lm2
  seq\stc\GetSystemTimeAsFileTime(input_arg1)
  ```

  Источник: [coroutine.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-375) · [Адаптер LMX: seq.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7320)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9130f56d572409ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7434)

  **Форма вызова [`Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7434):**

  ```lm2
  seq\stc\Sleep(input_arg1)
  ```

  Источник: [coroutine.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-376) · [Адаптер LMX: seq.lm2:7429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_814d56ceb7aedb7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L7118)

  **Форма вызова [`cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L7118):**

  ```lm2
  seq\stc\cco_restart_timer(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-415) · [Адаптер LMX: seq.lm2:7114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7114)

  Источник: [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-415) · [Адаптер LMX: seq.lm2:7114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cf8202c195d3cbf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6167)

  **Форма вызова [`cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6167):**

  ```lm2
  seq\stc\cco_sleep_sec(input_sec)
  ```

  **Реализация в заголовке — варианты исходников:** [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-384) · [Адаптер LMX: seq.lm2:6163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6163) · [coroutine.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-395) · [Адаптер LMX: seq.lm2:6163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6163)

  Источник: [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-384) · [Адаптер LMX: seq.lm2:6163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b3d1291644c6a3f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6600)

  **Форма вызова [`cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6600):**

  ```lm2
  seq\stc\cco_start_timer_sec(input_tm input_sec)
  ```

  **Реализация в заголовке:** [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-410) · [Адаптер LMX: seq.lm2:6594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6594)

  Источник: [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-410) · [Адаптер LMX: seq.lm2:6594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_36502cebfb22ad23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7335)

  **Форма вызова [`cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7335):**

  ```lm2
  seq\stc\cco_taskrunner(input_co)
  ```

  **Реализация в заголовке:** [coroutine.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-258) · [Адаптер LMX: seq.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7330)

  Источник: [coroutine.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-241) · [Адаптер LMX: seq.lm2:7330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_74261830af78f0a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L7042)

  64-битовое значение, представляющее 1/10-е использование с января 1 1601, 00:00 UTC

  **Форма вызова [`cco_time`](../../docs/core_catalog/bindings/seq.lm2#L7042):**

  ```lm2
  seq\stc\cco_time()
  ```

  <a id="worked-capi_5dce750745df44fd"></a>
  **Пример на LMX · `cco_time`**

  Измерим отклонение результата `cco_time` от опорного значения `reference`.

  ```lm2
  double: observed := seq\stc\cco_time(), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке — варианты исходников:** [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-378) · [Адаптер LMX: seq.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7036) · [coroutine.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-389) · [Адаптер LMX: seq.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7036)

  Источник: [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-378) · [Адаптер LMX: seq.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7036)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5dce750745df44fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L7096)

  **Форма вызова [`cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L7096):**

  ```lm2
  seq\stc\cco_timer_elapsed_sec(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-423) · [Адаптер LMX: seq.lm2:7091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7091)

  Источник: [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-423) · [Адаптер LMX: seq.lm2:7091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7091)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_283d1f997ad006b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L7110)

  **Форма вызова [`cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L7110):**

  ```lm2
  seq\stc\cco_timer_expired(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-419) · [Адаптер LMX: seq.lm2:7105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7105)

  Источник: [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-419) · [Адаптер LMX: seq.lm2:7105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9849480239cc5025).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L7101)

  **Форма вызова [`cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L7101):**

  ```lm2
  seq\stc\cco_timer_remaining_sec(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-427) · [Адаптер LMX: seq.lm2:7091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7091)

  Источник: [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-427) · [Адаптер LMX: seq.lm2:7091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7091)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c101cba45f4f8ac1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

### Математические и статистические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Численные аргументы, размер данных и требуемая точность. Func/data задают вычисляемую функцию и её состояние; xmin принимает найденную точку минимума. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | Аллокатор/объект данных, файловый источник или аргументы служебного парсера; suffix_array и n_threads задают выходной индекс и число потоков соответствующего алгоритма. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6731)

  **Результат:** ASCII val для короткого опциона; longopt.val для длинного опциона; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова [`coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6731):**

  ```lm2
  seq\stc\coption_get(input_opt input_argc input_argv input_shortopts input_longopts)
  ```

  **Реализация в заголовке:** [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:6714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6714)

  Источник: [coption.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:6714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6714) · [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:6714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6714)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e923c076bc8143ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L7033)

  **Форма вызова [`coption_init`](../../docs/core_catalog/bindings/seq.lm2#L7033):**

  ```lm2
  seq\stc\coption_init()
  ```

  **Реализация в заголовке:** [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7028)

  Источник: [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7028)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f228e61d8d6ee2da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6226)

  переместить argv[j] на n элементов влево

  **Форма вызова [`coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6226):**

  ```lm2
  seq\stc\coption_permute_(input_argv input_j input_n)
  ```

  **Реализация в заголовке:** [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6217)

  Источник: [coption.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-94) · [Адаптер LMX: seq.lm2:6217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6217) · [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6217)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f805820a4f496ba2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3707)

  Выделить memory из заблокированной arena

  **Результат:** pointer на memory об успехе; NULL при недостаточности memory или когда len превышает длину блока

  **Форма вызова [`kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3707):**

  ```lm2
  seq\klib\kba_alloc(input_kba input_len input_aln)
  ```

  **Реализация C:** [kbarena.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-62)

  Источник: [kbarena.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-22) · [Адаптер LMX: seq.lm2:3697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3697) · [kbarena.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-31) · [Адаптер LMX: seq.lm2:3697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3697)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_2b30ff58570fae00).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2636)

  Получить емкость в byte

  **Форма вызова [`kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2636):**

  ```lm2
  seq\klib\kba_capacity(input_ba_)
  ```

  **Реализация C:** [kbarena.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-52)

  Источник: [kbarena.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-39) · [Адаптер LMX: seq.lm2:2629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2629) · [kbarena.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:2629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f6d2f072a45130d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4288)

  Уничтожить заблокированную arena

  **Форма вызова [`kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4288):**

  ```lm2
  seq\klib\kba_destroy(input_kba)
  ```

  **Реализация C:** [kbarena.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-42)

  Источник: [kbarena.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-19) · [Адаптер LMX: seq.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4283) · [kbarena.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-20) · [Адаптер LMX: seq.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7618572d6b658ce5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4601)

  Инициализировать заблокированную arena

  **Результат:** pointer на заблокированную arena

  **Форма вызова [`kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4601):**

  ```lm2
  seq\klib\kba_init(input_blen)
  ```

  **Реализация C:** [kbarena.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-29)

  Источник: [kbarena.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-10) · [Адаптер LMX: seq.lm2:4594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4594) · [kbarena.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-17) · [Адаптер LMX: seq.lm2:4594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bd8c66105a13329d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4273)

  Восстановить состояние (эффективно освободить всю memory, выделенную после сохранения сопряжения)

  **Форма вызова [`kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4273):**

  ```lm2
  seq\klib\kba_restore(input_kba)
  ```

  **Реализация C:** [kbarena.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-96)

  Источник: [kbarena.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:4267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4267) · [kbarena.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-37) · [Адаптер LMX: seq.lm2:4267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_45db50e4dcaf93f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4279)

  Сохранить состояние

  **Форма вызова [`kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4279):**

  ```lm2
  seq\klib\kba_save(input_kba)
  ```

  **Реализация C:** [kbarena.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-86)

  Источник: [kbarena.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-33) · [Адаптер LMX: seq.lm2:4267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4267) · [kbarena.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-34) · [Адаптер LMX: seq.lm2:4267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ef03f2a5b75c09d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3692)

  **Форма вызова [`kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3692):**

  ```lm2
  seq\klib\kcalloc(input_km input_count input_size)
  ```

  **Реализация C:** [kalloc.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-157)

  Источник: [kalloc.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-17) · [Адаптер LMX: seq.lm2:3684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6bfaf7ab6ec12b22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L4263)

  **Форма вызова [`kclose`](../../docs/core_catalog/bindings/seq.lm2#L4263):**

  ```lm2
  seq\klib\kclose(input_handle)
  ```

  **Реализация C:** [kopen.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-305)

  Источник: [kopen.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=ru#line-8) · [Адаптер LMX: seq.lm2:4258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4258)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7ed11dd71058eaf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3961)

  Анализ параметров и argument командной строки

  **Результат:** ASCII для короткого опциона; ko_longopt_t::val для длинного варианта; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова [`ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3961):**

  ```lm2
  seq\klib\ketopt(input_s input_argc input_argv input_permute input_ostr input_longopts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function имеет интерфейс, аналогичный GNU() getopt_long(). Каждый вызов анализирует одну опцию и возвращает имя опции.  s->arg указывает на argument опции, если он присутствует. function возвращает -1 при анализе всех argument командной строки. В этом случае s->ind — это index первого argument, не являющегося опцией.

  </details>

  **Реализация в заголовке:** [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:3943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3943)

  Источник: [ketopt.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:3943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3943) · [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:3943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3943)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_267113ae0eade2bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3113)

  **Форма вызова [`ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3113):**

  ```lm2
  seq\klib\ketopt_permute(input_argv input_j input_n)
  ```

  **Реализация в заголовке:** [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-27) · [Адаптер LMX: seq.lm2:3106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3106)

  Источник: [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-27) · [Адаптер LMX: seq.lm2:3106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_164756a04184d721).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2656)

  **Форма вызова [`kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2656):**

  ```lm2
  seq\klib\kf_betai(input_a input_b input_x)
  ```

  **Реализация C:** [kmath.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-405)

  Источник: [kmath.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-32) · [Адаптер LMX: seq.lm2:2649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2649)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_066063310a7efb8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2683)

  дополнительная function ошибок {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/66

  **Пример LMX:**

  ```lm2
  seq\klib\kf_erfc(0.0)
  ```

  Ожидаемый результат — `1.0`.

  **Форма вызова [`kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2683):**

  ```lm2
  seq\klib\kf_erfc(input_x)
  ```

  **Реализация C:** [kmath.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-287)

  Источник: [kmath.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-283) · [kmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-29) · [Адаптер LMX: seq.lm2:2676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2676)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1d8797c65cb29796).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2672)

  **Форма вызова [`kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2672):**

  ```lm2
  seq\klib\kf_gammaq(input_s input_z)
  ```

  **Реализация C:** [kmath.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-369)

  Источник: [kmath.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-31) · [Адаптер LMX: seq.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1292d6a1fe0b9bfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2693)

  ****************** Специальные function * *******************

  **Форма вызова [`kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2693):**

  ```lm2
  seq\klib\kf_lgamma(input_z)
  ```

  <a id="worked-capi_f822c21eb8a00132"></a>
  **Пример на LMX · `kf_lgamma`**

  Измерим отклонение результата `kf_lgamma` от опорного значения `reference`.

  ```lm2
  double: observed := seq\klib\kf_lgamma(z), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Логарифм гамма-function {\Gamma(z)} AS245, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/245

  </details>

  **Реализация C:** [kmath.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-268)

  Источник: [kmath.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-264) · [kmath.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-24) · [Адаптер LMX: seq.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2687)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f822c21eb8a00132).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L4297)

  **Форма вызова [`kfree`](../../docs/core_catalog/bindings/seq.lm2#L4297):**

  ```lm2
  seq\klib\kfree(input_km input_ptr)
  ```

  **Реализация C:** [kalloc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-80)

  Источник: [kalloc.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-18) · [Адаптер LMX: seq.lm2:4292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4c0805b572634c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4305)

  **Форма вызова [`km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4305):**

  ```lm2
  seq\klib\km_destroy(input_km)
  ```

  **Реализация C:** [kalloc.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-50)

  Источник: [kalloc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-22) · [Адаптер LMX: seq.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6c112a6e25587cc7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L4238)

  **Форма вызова [`km_init`](../../docs/core_catalog/bindings/seq.lm2#L4238):**

  ```lm2
  seq\klib\km_init()
  ```

  **Реализация C:** [kalloc.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-48)

  Источник: [kalloc.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-20) · [Адаптер LMX: seq.lm2:4233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_a7848bf20e3dea50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3668)

  **Форма вызова [`km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3668):**

  ```lm2
  seq\klib\km_init2(input_km_par input_min_core_size)
  ```

  **Реализация C:** [kalloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-38)

  Источник: [kalloc.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-21) · [Адаптер LMX: seq.lm2:3661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3661)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dbf9d7c0252d5a23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3305)

  **Форма вызова [`km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3305):**

  ```lm2
  seq\klib\km_stat(input__km input_s)
  ```

  **Реализация C:** [kalloc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-197)

  Источник: [kalloc.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-23) · [Адаптер LMX: seq.lm2:3299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3299)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5690b54fd4babcc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2644)

  **Форма вызова [`km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2644):**

  ```lm2
  seq\klib\km_stat_print(input_km)
  ```

  **Реализация C:** [kalloc.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-218)

  Источник: [kalloc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-24) · [Адаптер LMX: seq.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6dd29116e31cbe03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3679)

  **Форма вызова [`kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3679):**

  ```lm2
  seq\klib\kmalloc(input_km input_size)
  ```

  **Реализация C:** [kalloc.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-128)

  Источник: [kalloc.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-14) · [Адаптер LMX: seq.lm2:3672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3672)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8a4ee7ef195d3fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3493)

  Эту function я скопировал где-то несколько лет назад с некоторыми своими модификациями, но забыл исходник.

  **Форма вызова [`kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3493):**

  ```lm2
  seq\klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
  ```

  **Реализация C:** [kmath.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-88)

  Источник: [kmath.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-87) · [kmath.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-22) · [Адаптер LMX: seq.lm2:3478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_457bab0de5be9faa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3514)

  **Форма вызова [`kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3514):**

  ```lm2
  seq\klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
  ```

  **Реализация C:** [kmath.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-46)

  Источник: [kmath.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-21) · [Адаптер LMX: seq.lm2:3498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_733be385083c2ea9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3914)

  **Форма вызова [`kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3914):**

  ```lm2
  seq\klib\kn_format(input_node input_root input_s)
  ```

  **Реализация C:** [knhx.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-145)

  Источник: [knhx.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=ru#line-29) · [Адаптер LMX: seq.lm2:3906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3906)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_60b0e8fef4bd3302).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3207)

  **Форма вызова [`kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3207):**

  ```lm2
  seq\klib\kn_parse(input_nhx input__n input__error)
  ```

  **Реализация C:** [knhx.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-44)

  Источник: [knhx.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=ru#line-28) · [Адаптер LMX: seq.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_69f6d1e03ed29dc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4516)

  **Форма вызова [`knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4516):**

  ```lm2
  seq\klib\knet_close(input_fp)
  ```

  **Реализация C:** [knetfile.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-572)

  Источник: [knetfile.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:4511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebfedf6fb5774ca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3332)

  Это работает только с локальными файлами.

  **Форма вызова [`knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3332):**

  ```lm2
  seq\klib\knet_dopen(input_fd input_mode)
  ```

  **Реализация C:** [knetfile.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-495)

  Источник: [knetfile.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-53) · [Адаптер LMX: seq.lm2:3324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3324) · [knetfile.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:3324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3324)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70284ead63756455).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2582)

  ***************** Общие процедуры * *******************

  **Форма вызова [`knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2582):**

  ```lm2
  seq\klib\knet_open(input_fn input_mode)
  ```

  **Реализация C:** [knetfile.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-451)

  Источник: [knetfile.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-447) · [knetfile.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-51) · [Адаптер LMX: seq.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_9f83cf5ffdc79db7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L4064)

  Если ->is_ready==0, эта процедура обновляет ->fd; в противном случае он просто читает из ->fd.

  **Форма вызова [`knet_read`](../../docs/core_catalog/bindings/seq.lm2#L4064):**

  ```lm2
  seq\klib\knet_read(input_fp input_buf input_len)
  ```

  **Реализация C:** [knetfile.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-503)

  Источник: [knetfile.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4054) · [knetfile.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-62) · [Адаптер LMX: seq.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4054)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1b4b6a2b89a8d2b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L4049)

  Эта процедура устанавливает только ->offset и ->is_ready=0. . Она не взаимодействует с сервером FTP.

  **Форма вызова [`knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L4049):**

  ```lm2
  seq\klib\knet_seek(input_fp input_off input_whence)
  ```

  **Реализация C:** [knetfile.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-531)

  Источник: [knetfile.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-64) · [Адаптер LMX: seq.lm2:4039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4039) · [knetfile.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-68) · [Адаптер LMX: seq.lm2:4039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4039)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ff18aab6c6890b92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8)

  **Форма вызова `knet_win32_destroy`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [knetfile.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-139)

  Источник: [knetfile.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-48) · [Описание LMX: base_klib.lmx:419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=ru#line-419)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d2635788711bcae8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8)

  **Форма вызова `knet_win32_init`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [knetfile.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-134)

  Источник: [knetfile.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-47) · [Описание LMX: base_klib.lmx:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=ru#line-421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_55800a160677fdd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L3194)

  **Форма вызова [`kopen`](../../docs/core_catalog/bindings/seq.lm2#L3194):**

  ```lm2
  seq\klib\kopen(input_filename input_fd)
  ```

  **Реализация C:** [kopen.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-236)

  Источник: [kopen.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=ru#line-7) · [Адаптер LMX: seq.lm2:3187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8b130bd833d3b248).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4543)

  **Форма вызова [`kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4543):**

  ```lm2
  seq\klib\kr_jump_r(input_r)
  ```

  **Реализация в заголовке:** [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-27) · [Адаптер LMX: seq.lm2:4539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4539)

  Источник: [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-27) · [Адаптер LMX: seq.lm2:4539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5227200831c24753).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4620)

  **Форма вызова [`kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4620):**

  ```lm2
  seq\klib\kr_splitmix64(input_x)
  ```

  **Реализация в заголовке:** [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-8) · [Адаптер LMX: seq.lm2:4615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4615)

  Источник: [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-8) · [Адаптер LMX: seq.lm2:4615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_15e106d5859a0bf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3656)

  **Форма вызова [`krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3656):**

  ```lm2
  seq\klib\krealloc(input_km input_ptr input_size)
  ```

  **Реализация C:** [kalloc.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-168)

  Источник: [kalloc.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-15) · [Адаптер LMX: seq.lm2:3648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f79ee37bb30d4da2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3644)

  **Форма вызова [`krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3644):**

  ```lm2
  seq\klib\krelocate(input_km input_ap input_n_bytes)
  ```

  **Реализация C:** [kalloc.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-187)

  Источник: [kalloc.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-16) · [Адаптер LMX: seq.lm2:3636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3636)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70387ab551504eea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4197)

  **Форма вызова [`ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4197):**

  ```lm2
  seq\klib\ksa_bwt(input_text input_n input_k)
  ```

  **Реализация C:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

  Источник: [ksa.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-10) · [Адаптер LMX: seq.lm2:4189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1ef1fe81deae22a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4184)

  **Форма вызова [`ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4184):**

  ```lm2
  seq\klib\ksa_bwt64(input_text input_n input_k)
  ```

  **Реализация C:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

  Источник: [ksa.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-12) · [Адаптер LMX: seq.lm2:4175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6a62bb59ad999d66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3262)

  **Форма вызова [`ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3262):**

  ```lm2
  seq\klib\ksa_sa(input_text input_suffix_array input_n input_k)
  ```

  **Реализация C:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

  Источник: [ksa.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-9) · [Адаптер LMX: seq.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ccdc0bc387d82b22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3247)

  **Форма вызова [`ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3247):**

  ```lm2
  seq\klib\ksa_sa64(input_text input_suffix_array input_n input_k)
  ```

  **Реализация C:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

  Источник: [ksa.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-11) · [Адаптер LMX: seq.lm2:3236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3236)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0a4b483227fbe3ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3376)

  **Форма вызова [`kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3376):**

  ```lm2
  seq\klib\kt_for(input_n_threads input_func input_data input_n)
  ```

  **Реализация C:** [kthread.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-48)

  Источник: [kthread.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=ru#line-8) · [Адаптер LMX: seq.lm2:3365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82b9d4ab2138a4b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3392)

  **Форма вызова [`kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3392):**

  ```lm2
  seq\klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
  ```

  **Реализация C:** [kthread.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-228)

  Источник: [kthread.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=ru#line-9) · [Адаптер LMX: seq.lm2:3381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8efff6fdce9faf4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

<a id="example-capi_1d8797c65cb29796"></a>
#### Пример на LMX · `kf_erfc`

Для стандартного нормального распределения найдём вероятность оказаться выше среднего. В этой точке аргумент дополнительной функции ошибок `erfc` равен 0.

```lm2
UpperHalf:
    return: double
    run:
        double: offset := 0.0, tail := seq\klib\kf_erfc(offset)
        return: tail / 2.0
```

Значение `erfc(0)` равно 1. После деления на два получаем вероятность 0,5.

[`kf_erfc`](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1d8797c65cb29796) · [Исходные данные](../../docs/core_catalog/bindings/base_klib.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/base_klib.help.lm2#L59)

**Практические примеры**

- [Собрать строку с числом и передать буфер](../../docs/core_catalog/bindings/help/base_klib.ru.md#scenario-more_data_klib_string)
